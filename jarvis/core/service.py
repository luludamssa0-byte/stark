"""Serviço principal do JARVIS: API + worker da fila + scheduler.

É o processo que fica rodando em segundo plano (inclusive quando você não está
no computador). Inicie com:  python -m jarvis.core.service
"""
from __future__ import annotations

import logging

from ..config import CONFIG
from .db import init_db
from .queue import Worker
from .scheduler import start_scheduler


def setup_logging() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
        handlers=[
            logging.FileHandler(CONFIG.log_path, encoding="utf-8"),
            logging.StreamHandler(),
        ],
    )


def main() -> None:
    setup_logging()
    log = logging.getLogger("jarvis.service")
    log.info("Iniciando JARVIS v0.1.0 (modo cérebro: %s)", CONFIG.brain_mode)

    init_db()

    worker = Worker()
    worker.start()

    scheduler = start_scheduler()  # noqa: F841 (mantém referência viva)

    # Sobe a API HTTP (bloqueante).
    import uvicorn

    log.info("API em http://%s:%s", CONFIG.host, CONFIG.port)
    uvicorn.run(
        "jarvis.api.server:app",
        host=CONFIG.host,
        port=CONFIG.port,
        log_level="info",
    )


if __name__ == "__main__":
    main()
