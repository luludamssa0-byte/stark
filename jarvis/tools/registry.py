"""Registro de ferramentas + exposição no formato de tool-calling do LLM."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable

from . import files as files_tools
from . import memory_tool, notify, shell, web


@dataclass
class Tool:
    name: str
    description: str
    parameters: dict
    func: Callable[..., str]
    sensitive: bool = False  # exige aprovação no modo "safe"


class Registry:
    def __init__(self) -> None:
        self._tools: dict[str, Tool] = {}

    def register(self, tool: Tool) -> None:
        self._tools[tool.name] = tool

    def get(self, name: str) -> Tool | None:
        return self._tools.get(name)

    def all(self) -> list[Tool]:
        return list(self._tools.values())

    def schemas(self) -> list[dict[str, Any]]:
        """Formato de 'tools' aceito por Ollama (compatível com OpenAI)."""
        return [
            {
                "type": "function",
                "function": {
                    "name": t.name,
                    "description": t.description,
                    "parameters": t.parameters,
                },
            }
            for t in self._tools.values()
        ]

    def call(self, name: str, arguments: dict) -> str:
        tool = self.get(name)
        if not tool:
            return f"ERRO: ferramenta '{name}' não existe."
        try:
            return tool.func(**(arguments or {}))
        except TypeError as e:
            return f"ERRO de argumentos para '{name}': {e}"
        except Exception as e:
            return f"ERRO executando '{name}': {e}"


def _obj(props: dict, required: list[str] | None = None) -> dict:
    return {"type": "object", "properties": props, "required": required or []}


def build_registry() -> Registry:
    r = Registry()

    r.register(Tool(
        "read_file", "Lê o conteúdo de um arquivo de texto.",
        _obj({"path": {"type": "string"}}, ["path"]),
        files_tools.read_file,
    ))
    r.register(Tool(
        "write_file", "Cria ou sobrescreve um arquivo (apenas em pastas permitidas).",
        _obj({"path": {"type": "string"}, "content": {"type": "string"}}, ["path", "content"]),
        files_tools.write_file, sensitive=True,
    ))
    r.register(Tool(
        "list_dir", "Lista arquivos e pastas de um diretório.",
        _obj({"path": {"type": "string"}}, ["path"]),
        files_tools.list_dir,
    ))
    r.register(Tool(
        "search_files", "Busca arquivos por nome (glob) a partir de um diretório.",
        _obj({"path": {"type": "string"}, "pattern": {"type": "string"}}, ["path", "pattern"]),
        files_tools.search_files,
    ))
    r.register(Tool(
        "run_shell", "Executa um comando de terminal (PowerShell/cmd no Windows).",
        _obj({"command": {"type": "string"}}, ["command"]),
        shell.run_shell, sensitive=True,
    ))
    r.register(Tool(
        "web_search", "Pesquisa na web e retorna resultados resumidos.",
        _obj({"query": {"type": "string"}}, ["query"]),
        web.web_search,
    ))
    r.register(Tool(
        "fetch_url", "Baixa o conteúdo de texto de uma URL.",
        _obj({"url": {"type": "string"}}, ["url"]),
        web.fetch_url,
    ))
    r.register(Tool(
        "memory_search", "Busca no segundo cérebro (suas notas/arquivos indexados).",
        _obj({"query": {"type": "string"}}, ["query"]),
        memory_tool.memory_search,
    ))
    r.register(Tool(
        "memory_add", "Salva uma informação no segundo cérebro para lembrar depois.",
        _obj({"content": {"type": "string"}, "title": {"type": "string"}}, ["content"]),
        memory_tool.memory_add,
    ))
    r.register(Tool(
        "notify_user", "Envia uma notificação para o usuário (Telegram/Windows).",
        _obj({"message": {"type": "string"}}, ["message"]),
        notify.notify_user,
    ))
    return r
