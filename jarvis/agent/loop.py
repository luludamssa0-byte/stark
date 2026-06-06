"""Loop ReAct do agente: pensar -> usar ferramenta -> observar -> repetir."""
from __future__ import annotations

import json
import logging

from ..brain import get_brain
from ..config import CONFIG
from ..core.db import get_conn
from ..tools import build_registry
from . import prompts

log = logging.getLogger("jarvis.agent")

MAX_STEPS = 12


def _audit(task_id: int | None, kind: str, payload) -> None:
    try:
        conn = get_conn()
        conn.execute(
            "INSERT INTO audit (task_id, kind, payload) VALUES (?,?,?)",
            (task_id, kind, json.dumps(payload, ensure_ascii=False)[:8000]),
        )
        conn.commit()
    except Exception:  # auditoria nunca derruba a execução
        pass


class Agent:
    def __init__(self) -> None:
        self.registry = build_registry()
        self.brain = get_brain()

    def run(self, task: str, task_id: int | None = None, allow_sensitive: bool | None = None) -> dict:
        if allow_sensitive is None:
            allow_sensitive = CONFIG.autonomy in ("trusted", "yolo")

        messages = [
            {"role": "system", "content": prompts.SYSTEM},
            {"role": "user", "content": task},
        ]
        tools = self.registry.schemas()
        pending_approvals = []

        for step in range(MAX_STEPS):
            try:
                resp = self.brain.chat(messages, tools=tools)
            except Exception as e:
                _audit(task_id, "error", str(e))
                return {"status": "error", "result": "", "error": str(e)}

            content = resp.get("content", "")
            tool_calls = resp.get("tool_calls", [])
            _audit(task_id, "think", {"step": step, "content": content, "provider": resp.get("provider")})

            if not tool_calls:
                return {"status": "done", "result": content, "error": None}

            # adiciona a fala do assistente ao histórico
            messages.append({"role": "assistant", "content": content or ""})

            for call in tool_calls:
                name = call.get("name")
                args = call.get("arguments") or {}
                if isinstance(args, str):
                    try:
                        args = json.loads(args)
                    except Exception:
                        args = {}

                tool = self.registry.get(name)
                if tool and tool.sensitive and not allow_sensitive:
                    # registra pedido de aprovação e não executa
                    conn = get_conn()
                    conn.execute(
                        "INSERT INTO approvals (task_id, tool, arguments) VALUES (?,?,?)",
                        (task_id, name, json.dumps(args, ensure_ascii=False)),
                    )
                    conn.commit()
                    pending_approvals.append({"tool": name, "arguments": args})
                    _audit(task_id, "approval", {"tool": name, "arguments": args})
                    observation = (
                        f"AÇÃO PENDENTE DE APROVAÇÃO: '{name}'. "
                        "Aguardando o usuário liberar antes de executar."
                    )
                else:
                    _audit(task_id, "tool_call", {"name": name, "arguments": args})
                    observation = self.registry.call(name, args)
                    _audit(task_id, "tool_result", {"name": name, "result": observation[:2000]})

                messages.append({
                    "role": "tool",
                    "content": f"[{name}] {observation}",
                })

            if pending_approvals:
                return {
                    "status": "needs_approval",
                    "result": "Tarefa pausada: ações sensíveis aguardando aprovação.",
                    "error": None,
                    "approvals": pending_approvals,
                }

        return {"status": "done", "result": "Limite de passos atingido.", "error": None}


_AGENT: Agent | None = None


def get_agent() -> Agent:
    global _AGENT
    if _AGENT is None:
        _AGENT = Agent()
    return _AGENT
