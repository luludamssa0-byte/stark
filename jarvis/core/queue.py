"""Fila de tarefas durável (SQLite) + worker que executa em segundo plano."""
from __future__ import annotations

import logging
import threading
import time

from ..agent import get_agent
from .db import get_conn, init_db

log = logging.getLogger("jarvis.queue")


def add_task(title: str, prompt: str, priority: int = 5) -> int:
    conn = get_conn()
    cur = conn.execute(
        "INSERT INTO tasks (title, prompt, priority) VALUES (?,?,?)",
        (title, prompt, priority),
    )
    conn.commit()
    return cur.lastrowid


def list_tasks(limit: int = 50) -> list[dict]:
    rows = get_conn().execute(
        "SELECT * FROM tasks ORDER BY id DESC LIMIT ?", (limit,)
    ).fetchall()
    return [dict(r) for r in rows]


def get_task(task_id: int) -> dict | None:
    row = get_conn().execute("SELECT * FROM tasks WHERE id=?", (task_id,)).fetchone()
    return dict(row) if row else None


def _next_pending() -> dict | None:
    row = get_conn().execute(
        "SELECT * FROM tasks WHERE status='pending' ORDER BY priority ASC, id ASC LIMIT 1"
    ).fetchone()
    return dict(row) if row else None


def _update(task_id: int, **fields) -> None:
    if not fields:
        return
    sets = ", ".join(f"{k}=?" for k in fields)
    values = list(fields.values()) + [task_id]
    conn = get_conn()
    conn.execute(
        f"UPDATE tasks SET {sets}, updated_at=datetime('now') WHERE id=?", values
    )
    conn.commit()


def run_task_now(task_id: int) -> dict:
    task = get_task(task_id)
    if not task:
        return {"error": "tarefa não encontrada"}
    _update(task_id, status="running")
    result = get_agent().run(task["prompt"], task_id=task_id)
    _update(
        task_id,
        status=result["status"],
        result=result.get("result", ""),
        error=result.get("error"),
    )
    return result


class Worker(threading.Thread):
    """Thread que consome a fila continuamente."""

    def __init__(self, poll_interval: float = 3.0) -> None:
        super().__init__(daemon=True, name="jarvis-worker")
        self.poll_interval = poll_interval
        self._stop = threading.Event()

    def stop(self) -> None:
        self._stop.set()

    def run(self) -> None:
        init_db()
        log.info("Worker iniciado.")
        while not self._stop.is_set():
            try:
                task = _next_pending()
                if task:
                    log.info("Executando tarefa #%s: %s", task["id"], task["title"])
                    run_task_now(task["id"])
                else:
                    time.sleep(self.poll_interval)
            except Exception as e:  # nunca derruba o worker
                log.exception("Erro no worker: %s", e)
                time.sleep(self.poll_interval)
