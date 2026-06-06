"""Ingestão de arquivos para o segundo cérebro (PDF/DOCX/TXT/MD)."""
from __future__ import annotations

import logging
from pathlib import Path

from .store import get_memory

log = logging.getLogger("jarvis.ingest")

TEXT_EXT = {".txt", ".md", ".markdown", ".py", ".js", ".ts", ".json", ".csv", ".log"}


def _read_pdf(path: Path) -> str:
    try:
        from pypdf import PdfReader

        reader = PdfReader(str(path))
        return "\n".join((page.extract_text() or "") for page in reader.pages)
    except Exception as e:
        log.warning("Falha lendo PDF %s: %s", path, e)
        return ""


def _read_docx(path: Path) -> str:
    try:
        import docx

        doc = docx.Document(str(path))
        return "\n".join(p.text for p in doc.paragraphs)
    except Exception as e:
        log.warning("Falha lendo DOCX %s: %s", path, e)
        return ""


def extract_text(path: Path) -> str:
    ext = path.suffix.lower()
    if ext in TEXT_EXT:
        try:
            return path.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            return ""
    if ext == ".pdf":
        return _read_pdf(path)
    if ext in {".docx"}:
        return _read_docx(path)
    return ""


def ingest_file(path: str | Path) -> int:
    p = Path(path)
    if not p.is_file():
        return 0
    text = extract_text(p)
    if not text.strip():
        return 0
    return get_memory().add(text, source=str(p), title=p.name)


def ingest_dir(directory: str | Path) -> dict:
    d = Path(directory)
    files = 0
    chunks = 0
    if not d.is_dir():
        return {"files": 0, "chunks": 0, "error": "diretório inexistente"}
    for path in d.rglob("*"):
        if path.is_file():
            c = ingest_file(path)
            if c:
                files += 1
                chunks += c
    return {"files": files, "chunks": chunks}
