"""Ferramentas de arquivo com sandbox de escrita."""
from __future__ import annotations

from pathlib import Path

from ..config import CONFIG

MAX_READ = 100_000  # caracteres


def _allowed_write(path: Path) -> bool:
    allowed = [Path(p).resolve() for p in CONFIG.allowed_write_dirs]
    allowed.append(Path(CONFIG.data_dir).resolve())
    target = path.resolve()
    for base in allowed:
        try:
            target.relative_to(base)
            return True
        except ValueError:
            continue
    return False


def read_file(path: str) -> str:
    p = Path(path).expanduser()
    if not p.is_file():
        return f"ERRO: arquivo não encontrado: {path}"
    try:
        text = p.read_text(encoding="utf-8", errors="ignore")
    except Exception as e:
        return f"ERRO lendo arquivo: {e}"
    if len(text) > MAX_READ:
        return text[:MAX_READ] + f"\n... [truncado, {len(text)} caracteres no total]"
    return text


def write_file(path: str, content: str) -> str:
    p = Path(path).expanduser()
    if not _allowed_write(p):
        return (
            f"BLOQUEADO: escrita não permitida em {path}. "
            "Adicione a pasta em JARVIS_ALLOWED_WRITE_DIRS."
        )
    try:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8")
        return f"OK: {len(content)} caracteres escritos em {p}"
    except Exception as e:
        return f"ERRO escrevendo arquivo: {e}"


def list_dir(path: str) -> str:
    p = Path(path).expanduser()
    if not p.is_dir():
        return f"ERRO: diretório não encontrado: {path}"
    entries = []
    for child in sorted(p.iterdir()):
        kind = "DIR " if child.is_dir() else "FILE"
        entries.append(f"{kind}\t{child.name}")
    return "\n".join(entries) or "(vazio)"


def search_files(path: str, pattern: str) -> str:
    p = Path(path).expanduser()
    if not p.is_dir():
        return f"ERRO: diretório não encontrado: {path}"
    matches = [str(m) for m in p.rglob(pattern)][:200]
    return "\n".join(matches) or "(nenhum arquivo encontrado)"
