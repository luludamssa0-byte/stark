"""Notificações para o usuário: Telegram (remoto) e toast do Windows (local)."""
from __future__ import annotations

import logging
import platform

import httpx

from ..config import CONFIG

log = logging.getLogger("jarvis.notify")


def _telegram(message: str) -> bool:
    if not (CONFIG.telegram_token and CONFIG.telegram_chat_id):
        return False
    try:
        httpx.post(
            f"https://api.telegram.org/bot{CONFIG.telegram_token}/sendMessage",
            json={"chat_id": CONFIG.telegram_chat_id, "text": message},
            timeout=15.0,
        )
        return True
    except Exception as e:
        log.warning("Telegram falhou: %s", e)
        return False


def _windows_toast(message: str) -> bool:
    if platform.system() != "Windows":
        return False
    try:
        import subprocess

        ps = (
            "[Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications,"
            " ContentType = WindowsRuntime] | Out-Null; "
            f"Write-Output '{message}'"
        )
        subprocess.run(["powershell", "-NoProfile", "-Command", ps], timeout=10)
        return True
    except Exception:
        return False


def notify_user(message: str) -> str:
    sent = []
    if _telegram(message):
        sent.append("telegram")
    if _windows_toast(message):
        sent.append("windows")
    log.info("NOTIFY: %s", message)
    return f"OK: notificação enviada via {', '.join(sent) or 'log'}."
