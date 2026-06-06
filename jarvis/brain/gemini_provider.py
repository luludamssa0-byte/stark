"""Fallback na nuvem via Gemini (cota gratuita do Google AI Studio)."""
from __future__ import annotations

from typing import Any

from ..config import CONFIG


class GeminiProvider:
    name = "gemini"

    def __init__(self) -> None:
        self.api_key = CONFIG.gemini_api_key
        self.model = CONFIG.gemini_model
        self._client = None

    def _get_client(self):
        if self._client is None:
            from google import genai  # import tardio: dependência opcional

            self._client = genai.Client(api_key=self.api_key)
        return self._client

    def available(self) -> bool:
        if not self.api_key:
            return False
        try:
            import google.genai  # noqa: F401

            return True
        except Exception:
            return False

    def chat(
        self,
        messages: list[dict[str, str]],
        tools: list[dict[str, Any]] | None = None,
    ) -> dict[str, Any]:
        client = self._get_client()
        # Converte o histórico em um único prompt simples (robusto entre versões do SDK).
        parts = []
        for m in messages:
            role = m.get("role", "user").upper()
            parts.append(f"[{role}]\n{m.get('content', '')}")
        prompt = "\n\n".join(parts)
        resp = client.models.generate_content(model=self.model, contents=prompt)
        text = getattr(resp, "text", "") or ""
        return {"content": text, "tool_calls": [], "raw": resp}

    def embed(self, texts: list[str]) -> list[list[float]]:
        client = self._get_client()
        out: list[list[float]] = []
        for t in texts:
            resp = client.models.embed_content(model="text-embedding-004", contents=t)
            emb = getattr(resp, "embeddings", None)
            if emb and len(emb) > 0:
                out.append(list(emb[0].values))
            else:
                out.append([])
        return out
