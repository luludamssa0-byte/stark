"""API HTTP local do Jarvis (consumida pelo dashboard, CLI e Telegram)."""
from __future__ import annotations

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from ..agent import get_agent
from ..brain import get_brain
from ..core import queue
from ..core.db import get_conn, init_db
from ..memory import get_memory

app = FastAPI(title="JARVIS", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # API local (127.0.0.1); ajuste se expor na rede
    allow_methods=["*"],
    allow_headers=["*"],
)


class AskBody(BaseModel):
    message: str


class TaskBody(BaseModel):
    title: str
    prompt: str
    priority: int = 5


class MemoryBody(BaseModel):
    content: str
    title: str = ""


@app.on_event("startup")
def _startup() -> None:
    init_db()


@app.get("/health")
def health() -> dict:
    return {"ok": True}


@app.get("/status")
def status() -> dict:
    return {
        "brain": get_brain().status(),
        "memory_chunks": get_memory().count(),
        "tasks": queue.list_tasks(limit=10),
    }


@app.post("/ask")
def ask(body: AskBody) -> dict:
    """Resposta interativa (executa o agente na hora)."""
    result = get_agent().run(body.message)
    return result


@app.get("/tasks")
def tasks() -> dict:
    return {"tasks": queue.list_tasks()}


@app.post("/tasks")
def create_task(body: TaskBody) -> dict:
    task_id = queue.add_task(body.title, body.prompt, body.priority)
    return {"id": task_id}


@app.post("/memory/add")
def memory_add(body: MemoryBody) -> dict:
    n = get_memory().add(body.content, source="api", title=body.title)
    return {"chunks": n}


@app.get("/memory/search")
def memory_search(q: str, k: int = 5) -> dict:
    return {"results": get_memory().search(q, k=k)}


@app.get("/approvals")
def approvals() -> dict:
    rows = get_conn().execute(
        "SELECT * FROM approvals WHERE status='pending' ORDER BY id DESC"
    ).fetchall()
    return {"approvals": [dict(r) for r in rows]}


@app.post("/approvals/{approval_id}/{decision}")
def decide(approval_id: int, decision: str) -> dict:
    if decision not in ("approved", "denied"):
        return {"error": "decisão inválida"}
    conn = get_conn()
    conn.execute("UPDATE approvals SET status=? WHERE id=?", (decision, approval_id))
    conn.commit()
    return {"ok": True}
