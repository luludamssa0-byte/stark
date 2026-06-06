"""Interface comum dos provedores de IA."""
from __future__ import annotations

from typing import Any, Protocol


class Provider(Protocol):
    name: str

    def available(self) -> bool:
        """Retorna True se o provedor está pronto para uso."""

    def chat(
        self,
        messages: list[dict[str, str]],
        tools: list[dict[str, Any]] | None = None,
    ) -> dict[str, Any]:
        """Retorna {'content': str, 'tool_calls': [{'name','arguments'}], 'raw': ...}."""

    def embed(self, texts: list[str]) -> list[list[float]]:
        """Retorna um vetor por texto."""
