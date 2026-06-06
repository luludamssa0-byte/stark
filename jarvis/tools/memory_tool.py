"""Ferramentas que conectam o agente ao segundo cérebro."""
from __future__ import annotations

from ..memory import get_memory


def memory_search(query: str) -> str:
    results = get_memory().search(query, k=5)
    if not results:
        return "(memória vazia ou nada relevante encontrado)"
    lines = []
    for r in results:
        snippet = (r["content"] or "")[:400]
        lines.append(f"[{r['score']}] {r.get('title') or r.get('source') or ''}\n{snippet}")
    return "\n\n".join(lines)


def memory_add(content: str, title: str = "") -> str:
    n = get_memory().add(content, source="agent", title=title)
    return f"OK: salvo na memória ({n} trecho(s))."
