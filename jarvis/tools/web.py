"""Ferramentas de web: busca (DuckDuckGo, sem chave) e download de página."""
from __future__ import annotations

import html
import re

import httpx

UA = {"User-Agent": "Mozilla/5.0 (compatible; JarvisBot/0.1)"}


def web_search(query: str) -> str:
    """Busca via endpoint HTML do DuckDuckGo (gratuito, sem API key)."""
    try:
        r = httpx.get(
            "https://html.duckduckgo.com/html/",
            params={"q": query},
            headers=UA,
            timeout=20.0,
            follow_redirects=True,
        )
        r.raise_for_status()
    except Exception as e:
        return f"ERRO na busca: {e}"
    results = re.findall(r'result__a"[^>]*href="([^"]+)"[^>]*>(.*?)</a>', r.text, re.S)
    if not results:
        return "(nenhum resultado)"
    lines = []
    for url, title in results[:8]:
        clean = html.unescape(re.sub(r"<[^>]+>", "", title)).strip()
        lines.append(f"- {clean}\n  {html.unescape(url)}")
    return "\n".join(lines)


def fetch_url(url: str) -> str:
    try:
        r = httpx.get(url, headers=UA, timeout=30.0, follow_redirects=True)
        r.raise_for_status()
    except Exception as e:
        return f"ERRO ao baixar: {e}"
    text = re.sub(r"<script.*?</script>", " ", r.text, flags=re.S | re.I)
    text = re.sub(r"<style.*?</style>", " ", text, flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(re.sub(r"\s+", " ", text)).strip()
    return text[:15_000]
