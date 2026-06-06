"""Conexão e schema do SQLite (fila de tarefas, auditoria, memória)."""
from __future__ import annotations

import sqlite3
import threading
from pathlib import Path

from ..config import CONFIG

_LOCAL = threading.local()


def get_conn() -> sqlite3.Connection:
    """Conexão por thread (SQLite não é thread-safe entre threads)."""
    conn = getattr(_LOCAL, "conn", None)
    if conn is None:
        Path(CONFIG.db_path).parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(CONFIG.db_path, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA journal_mode=WAL;")
        _LOCAL.conn = conn
    return conn


SCHEMA = """
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    prompt TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'pending',   -- pending|running|done|error|needs_approval|cancelled
    priority INTEGER NOT NULL DEFAULT 5,
    result TEXT,
    error TEXT,
    created_at TEXT NOT NULL DEFAULT (datetime('now')),
    updated_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS audit (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task_id INTEGER,
    kind TEXT NOT NULL,        -- think|tool_call|tool_result|approval|error
    payload TEXT,
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS approvals (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task_id INTEGER,
    tool TEXT NOT NULL,
    arguments TEXT,
    status TEXT NOT NULL DEFAULT 'pending',   -- pending|approved|denied
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS memory (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source TEXT,
    title TEXT,
    content TEXT NOT NULL,
    embedding BLOB,
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
"""


def init_db() -> None:
    conn = get_conn()
    conn.executescript(SCHEMA)
    conn.commit()
