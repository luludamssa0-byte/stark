"""Execução de comandos de terminal com bloqueio de comandos perigosos."""
from __future__ import annotations

import platform
import subprocess

from ..config import CONFIG

# Padrões considerados destrutivos — sempre bloqueados (mesmo no modo yolo confirmar).
DANGEROUS = [
    "rm -rf /", "rmdir /s", "format ", "del /f /s /q c:\\", "mkfs",
    ":(){", "shutdown", "reg delete", "diskpart",
]


def is_dangerous(command: str) -> bool:
    low = command.lower()
    return any(d in low for d in DANGEROUS)


def run_shell(command: str) -> str:
    if is_dangerous(command):
        return f"BLOQUEADO: comando potencialmente destrutivo recusado: {command!r}"
    is_windows = platform.system() == "Windows"
    try:
        if is_windows:
            proc = subprocess.run(
                ["powershell", "-NoProfile", "-Command", command],
                capture_output=True, text=True, timeout=180,
            )
        else:
            proc = subprocess.run(
                command, shell=True, capture_output=True, text=True, timeout=180,
            )
    except subprocess.TimeoutExpired:
        return "ERRO: comando excedeu o tempo limite (180s)."
    except Exception as e:
        return f"ERRO executando comando: {e}"
    out = (proc.stdout or "")[:20_000]
    err = (proc.stderr or "")[:5_000]
    parts = [f"exit_code={proc.returncode}"]
    if out:
        parts.append("STDOUT:\n" + out)
    if err:
        parts.append("STDERR:\n" + err)
    return "\n".join(parts)


def in_allowlist(command: str) -> bool:
    cmd = command.strip().lower()
    return any(cmd.startswith(a.lower()) for a in CONFIG.shell_allowlist)
