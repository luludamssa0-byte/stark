"""Segundo cérebro: armazenamento + busca semântica (RAG) local.

Usa embeddings locais (Ollama) e busca por similaridade de cosseno em puro
Python — sem depender de extensão nativa, então funciona em qualquer máquina.
"""
from __future__ import annotations

import json
import math
import struct

from ..brain import get_brain
from ..core.db import get_conn, init_db


def _pack(vec: list[float]) -> bytes:
    return struct.pack(f"{len(vec)}f", *vec)


def _unpack(blob: bytes) -> list[float]:
    n = len(blob) // 4
    return list(struct.unpack(f"{n}f", blob))


def _cosine(a: list[float], b: list[float]) -> float:
    if not a or not b or len(a) != len(b):
        return 0.0
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    if na == 0 or nb == 0:
        return 0.0
    return dot / (na * nb)


def _chunk(text: str, size: int = 1200, overlap: int = 150) -> list[str]:
    text = text.strip()
    if len(text) <= size:
        return [text] if text else []
    chunks = []
    start = 0
    while start < len(text):
        end = start + size
        chunks.append(text[start:end])
        start = end - overlap
    return chunks


class MemoryStore:
    def __init__(self) -> None:
        init_db()

    def add(self, content: str, source: str = "manual", title: str = "") -> int:
        brain = get_brain()
        conn = get_conn()
        count = 0
        for chunk in _chunk(content):
            try:
                emb = brain.embed([chunk])[0]
            except Exception:
                emb = []
            conn.execute(
                "INSERT INTO memory (source, title, content, embedding) VALUES (?,?,?,?)",
                (source, title, chunk, _pack(emb) if emb else None),
            )
            count += 1
        conn.commit()
        return count

    def search(self, query: str, k: int = 5) -> list[dict]:
        brain = get_brain()
        conn = get_conn()
        rows = conn.execute(
            "SELECT id, source, title, content, embedding FROM memory"
        ).fetchall()
        if not rows:
            return []
        try:
            qvec = brain.embed([query])[0]
        except Exception:
            qvec = []
        scored = []
        for r in rows:
            emb = _unpack(r["embedding"]) if r["embedding"] else []
            score = _cosine(qvec, emb) if qvec and emb else 0.0
            # fallback simples por palavra-chave se não houver embeddings
            if not qvec:
                score = 1.0 if query.lower() in (r["content"] or "").lower() else 0.0
            scored.append(
                {
                    "id": r["id"],
                    "source": r["source"],
                    "title": r["title"],
                    "content": r["content"],
                    "score": round(score, 4),
                }
            )
        scored.sort(key=lambda x: x["score"], reverse=True)
        return scored[:k]

    def count(self) -> int:
        return get_conn().execute("SELECT COUNT(*) AS c FROM memory").fetchone()["c"]

    def export(self) -> str:
        rows = get_conn().execute(
            "SELECT id, source, title, content, created_at FROM memory"
        ).fetchall()
        return json.dumps([dict(r) for r in rows], ensure_ascii=False, indent=2)


_MEM: MemoryStore | None = None


def get_memory() -> MemoryStore:
    global _MEM
    if _MEM is None:
        _MEM = MemoryStore()
    return _MEM
