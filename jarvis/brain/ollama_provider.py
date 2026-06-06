"""Provedor de IA local via Ollama (grátis, offline, privado)."""
from __future__ import annotations

from typing import Any

import httpx

from ..config import CONFIG


class OllamaProvider:
    name = "ollama"

    def __init__(self) -> None:
        self.host = CONFIG.ollama_host.rstrip("/")
        self.model = CONFIG.ollama_model
        self.embed_model = CONFIG.ollama_embed_model

    def available(self) -> bool:
        try:
            r = httpx.get(f"{self.host}/api/tags", timeout=2.0)
            return r.status_code == 200
        except Exception:
            return False

    def chat(
        self,
        messages: list[dict[str, str]],
        tools: list[dict[str, Any]] | None = None,
    ) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "model": self.model,
            "messages": messages,
            "stream": False,
        }
        if tools:
            payload["tools"] = tools
        r = httpx.post(f"{self.host}/api/chat", json=payload, timeout=300.0)
        r.raise_for_status()
        data = r.json()
        msg = data.get("message", {})
        tool_calls = []
        for tc in msg.get("tool_calls", []) or []:
            fn = tc.get("function", {})
            tool_calls.append({"name": fn.get("name"), "arguments": fn.get("arguments", {})})
        return {"content": msg.get("content", ""), "tool_calls": tool_calls, "raw": data}

    def embed(self, texts: list[str]) -> list[list[float]]:
        out: list[list[float]] = []
        for t in texts:
            r = httpx.post(
                f"{self.host}/api/embeddings",
                json={"model": self.embed_model, "prompt": t},
                timeout=120.0,
            )
            r.raise_for_status()
            out.append(r.json().get("embedding", []))
        return out
