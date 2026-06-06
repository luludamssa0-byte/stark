"""CLI do JARVIS.

Exemplos:
  python -m jarvis.cli ask "Resuma os PDFs da pasta Downloads"
  python -m jarvis.cli task "Organizar projeto" "Crie um README no projeto X"
  python -m jarvis.cli ingest "C:/Users/voce/Notas"
  python -m jarvis.cli search "o que decidi sobre o projeto X"
  python -m jarvis.cli status
  python -m jarvis.cli serve
"""
from __future__ import annotations

import sys


def _print(obj) -> None:
    import json

    print(json.dumps(obj, ensure_ascii=False, indent=2))


def main(argv: list[str] | None = None) -> int:
    argv = argv if argv is not None else sys.argv[1:]
    if not argv:
        print(__doc__)
        return 0

    cmd, rest = argv[0], argv[1:]

    if cmd == "ask":
        from .agent import get_agent

        result = get_agent().run(" ".join(rest))
        print(result.get("result") or result)
        return 0

    if cmd == "task":
        from .core import queue

        title = rest[0] if rest else "Tarefa"
        prompt = " ".join(rest[1:]) if len(rest) > 1 else title
        task_id = queue.add_task(title, prompt)
        print(f"Tarefa #{task_id} adicionada à fila.")
        return 0

    if cmd == "ingest":
        from .memory.ingest import ingest_dir, ingest_file

        target = rest[0] if rest else "."
        import os

        result = ingest_dir(target) if os.path.isdir(target) else {"chunks": ingest_file(target)}
        _print(result)
        return 0

    if cmd == "search":
        from .memory import get_memory

        _print(get_memory().search(" ".join(rest)))
        return 0

    if cmd == "status":
        from .brain import get_brain
        from .core import queue
        from .memory import get_memory

        _print({
            "brain": get_brain().status(),
            "memory_chunks": get_memory().count(),
            "recent_tasks": queue.list_tasks(limit=5),
        })
        return 0

    if cmd == "serve":
        from .core.service import main as serve_main

        serve_main()
        return 0

    print(f"Comando desconhecido: {cmd}")
    print(__doc__)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
