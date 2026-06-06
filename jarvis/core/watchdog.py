"""Watchdog: mantém o serviço do Jarvis sempre vivo (reinicia se cair).

Use este como o processo registrado no boot do Windows. Ele relança o serviço
caso ele termine por qualquer motivo.
"""
from __future__ import annotations

import logging
import subprocess
import sys
import time

log = logging.getLogger("jarvis.watchdog")

RESTART_DELAY = 5  # segundos


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s: %(message)s")
    log.info("Watchdog iniciado. Mantendo o serviço JARVIS vivo.")
    while True:
        log.info("Iniciando o serviço JARVIS...")
        proc = subprocess.run([sys.executable, "-m", "jarvis.core.service"])
        log.warning("Serviço terminou (código %s). Reiniciando em %ss...", proc.returncode, RESTART_DELAY)
        time.sleep(RESTART_DELAY)


if __name__ == "__main__":
    main()
