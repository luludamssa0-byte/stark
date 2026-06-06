"""Roteador do cérebro híbrido: local (Ollama) por padrão, Gemini como fallback."""
from __future__ import annotations

import logging
from typing import Any

from ..config import CONFIG
from .gemini_provider import GeminiProvider
from .ollama_provider import OllamaProvider

log = logging.getLogger("jarvis.brain")


class Brain:
    """Escolhe o melhor provedor disponível conforme o modo e a carga da tarefa."""

    def __init__(self) -> None:
        self.ollama = OllamaProvider()
        self.gemini = GeminiProvider()
        self.mode = CONFIG.brain_mode

    def _chain(self, heavy: bool) -> list[Any]:
        """Ordem de preferência dos provedores."""
        if self.mode == "local":
            return [self.ollama]
        if self.mode == "gemini":
            return [self.gemini]
        # híbrido: tarefas pesadas tentam Gemini primeiro; senão local primeiro.
        return [self.gemini, self.ollama] if heavy else [self.ollama, self.gemini]

    def chat(
        self,
        messages: list[dict[str, str]],
        tools: list[dict[str, Any]] | None = None,
        heavy: bool = False,
    ) -> dict[str, Any]:
        errors = []
        for provider in self._chain(heavy):
            if not provider.available():
                continue
            try:
                result = provider.chat(messages, tools=tools)
                result["provider"] = provider.name
                return result
            except Exception as e:  # tenta o próximo provedor
                log.warning("Provedor %s falhou: %s", provider.name, e)
                errors.append(f"{provider.name}: {e}")
        raise RuntimeError(
            "Nenhum cérebro disponível. Verifique Ollama/Gemini. Erros: " + "; ".join(errors)
        )

    def embed(self, texts: list[str]) -> list[list[float]]:
        for provider in (self.ollama, self.gemini):
            if provider.available():
                try:
                    return provider.embed(texts)
                except Exception as e:
                    log.warning("Embeddings via %s falharam: %s", provider.name, e)
        raise RuntimeError("Nenhum provedor de embeddings disponível.")

    def status(self) -> dict[str, Any]:
        return {
            "mode": self.mode,
            "ollama": self.ollama.available(),
            "gemini": self.gemini.available(),
            "ollama_model": self.ollama.model,
            "gemini_model": self.gemini.model,
        }


_BRAIN: Brain | None = None


def get_brain() -> Brain:
    global _BRAIN
    if _BRAIN is None:
        _BRAIN = Brain()
    return _BRAIN
