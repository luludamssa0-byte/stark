"""Configuração central do JARVIS, carregada de variáveis de ambiente / .env."""
from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

try:  # carregar .env se python-dotenv estiver disponível
    from dotenv import load_dotenv

    load_dotenv()
except Exception:  # pragma: no cover - dotenv é opcional
    pass


def _split(value: str | None) -> list[str]:
    if not value:
        return []
    return [p.strip() for p in value.replace("\n", ";").split(";") if p.strip()]


def _data_dir() -> Path:
    # Pasta de dados persistente do Jarvis (memória, fila, logs).
    base = os.getenv("JARVIS_DATA_DIR")
    if base:
        path = Path(base)
    else:
        path = Path.home() / ".jarvis"
    path.mkdir(parents=True, exist_ok=True)
    return path


@dataclass
class Config:
    # cérebro local
    ollama_host: str = os.getenv("OLLAMA_HOST", "http://127.0.0.1:11434")
    ollama_model: str = os.getenv("OLLAMA_MODEL", "qwen2.5:7b")
    ollama_embed_model: str = os.getenv("OLLAMA_EMBED_MODEL", "nomic-embed-text")

    # fallback Gemini
    gemini_api_key: str = os.getenv("GEMINI_API_KEY", "")
    gemini_model: str = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")

    brain_mode: str = os.getenv("BRAIN_MODE", "hybrid")  # local | gemini | hybrid

    # API local
    host: str = os.getenv("JARVIS_HOST", "127.0.0.1")
    port: int = int(os.getenv("JARVIS_PORT", "8765"))

    # diretórios
    data_dir: Path = field(default_factory=_data_dir)
    watch_dirs: list[str] = field(default_factory=lambda: _split(os.getenv("JARVIS_WATCH_DIRS")))
    allowed_write_dirs: list[str] = field(
        default_factory=lambda: _split(os.getenv("JARVIS_ALLOWED_WRITE_DIRS"))
    )

    # telegram
    telegram_token: str = os.getenv("TELEGRAM_BOT_TOKEN", "")
    telegram_chat_id: str = os.getenv("TELEGRAM_CHAT_ID", "")

    # segurança
    shell_allowlist: list[str] = field(
        default_factory=lambda: _split(os.getenv("JARVIS_SHELL_ALLOWLIST"))
    )
    autonomy: str = os.getenv("JARVIS_AUTONOMY", "safe")  # safe | trusted | yolo

    @property
    def db_path(self) -> Path:
        return self.data_dir / "jarvis.db"

    @property
    def log_path(self) -> Path:
        return self.data_dir / "jarvis.log"


CONFIG = Config()
