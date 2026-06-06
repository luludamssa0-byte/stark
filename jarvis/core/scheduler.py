"""Tarefas recorrentes (cron) — automações/rotinas do Jarvis."""
from __future__ import annotations

import logging

from ..config import CONFIG
from . import queue

log = logging.getLogger("jarvis.scheduler")


def _morning_briefing() -> None:
    queue.add_task(
        "Briefing matinal",
        "Gere um resumo do dia: revise a memória recente, liste pendências e "
        "sugira 3 prioridades. Ao final, notifique o usuário com notify_user.",
        priority=3,
    )


def _ingest_watch_dirs() -> None:
    from ..memory.ingest import ingest_dir

    for d in CONFIG.watch_dirs:
        try:
            result = ingest_dir(d)
            log.info("Ingestão de %s: %s", d, result)
        except Exception as e:
            log.warning("Falha na ingestão de %s: %s", d, e)


def start_scheduler():
    """Inicia o APScheduler com as rotinas padrão. Retorna o scheduler."""
    try:
        from apscheduler.schedulers.background import BackgroundScheduler
        from apscheduler.triggers.cron import CronTrigger
    except Exception as e:  # APScheduler é opcional
        log.warning("APScheduler indisponível (%s); rotinas desativadas.", e)
        return None

    sched = BackgroundScheduler()
    # Todo dia 07:00: briefing matinal.
    sched.add_job(_morning_briefing, CronTrigger(hour=7, minute=0), id="briefing")
    # Todo dia 02:00: indexar novos arquivos no segundo cérebro.
    if CONFIG.watch_dirs:
        sched.add_job(_ingest_watch_dirs, CronTrigger(hour=2, minute=0), id="ingest")
    sched.start()
    log.info("Scheduler iniciado (jobs: %s).", [j.id for j in sched.get_jobs()])
    return sched
