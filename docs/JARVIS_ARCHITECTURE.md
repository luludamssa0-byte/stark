# JARVIS — Arquitetura detalhada

## Objetivo
Um assistente que funciona **mesmo quando você não está no computador**:
roda como serviço em segundo plano, executa tarefas de uma fila durável,
dispara automações agendadas e mantém uma memória de longo prazo pesquisável.

## Princípios de design
1. **Local-first / gratuito.** Cérebro local (Ollama) e tudo open source.
   Gemini grátis só como reserva para tarefas pesadas.
2. **Durável.** Fila e memória em SQLite (sobrevivem a reinício/queda).
3. **Resiliente.** Watchdog reinicia o serviço; o worker nunca cai por uma tarefa.
4. **Seguro por padrão.** Sandbox de escrita, bloqueio de comandos destrutivos,
   fila de aprovação para ações sensíveis, auditoria de tudo.
5. **Observável.** Logs estruturados + tabela `audit` com cada passo do agente.

## Fluxo de uma tarefa
```
add_task() ──▶ tabela tasks (status=pending)
                     │
            Worker (thread) pega a próxima
                     │  status=running
                     ▼
            Agent.run()  ── loop ReAct ──┐
              │  brain.chat(tools)        │
              │  ↳ tool_calls?            │
              │     sim → executa tool ───┘ (até MAX_STEPS)
              │     não → resposta final
              ▼
          status=done | error | needs_approval
```

## Cérebro híbrido (roteamento)
- `BRAIN_MODE=local` → só Ollama.
- `BRAIN_MODE=gemini` → só Gemini.
- `BRAIN_MODE=hybrid` (padrão):
  - tarefa normal → tenta **Ollama**, cai para **Gemini** se falhar/indisponível;
  - tarefa marcada `heavy=True` → tenta **Gemini** primeiro.
- Embeddings: sempre tenta local (`nomic-embed-text`), cai para Gemini.

## Memória / segundo cérebro
- Texto é dividido em trechos (`chunk`), cada trecho é embeddado e salvo na
  tabela `memory` (embedding como BLOB de floats).
- Busca = similaridade de cosseno em Python puro (sem extensão nativa →
  portável). Para grandes volumes, trocar por `sqlite-vec` é plug-and-play.
- Ingestão: `.txt/.md/.pdf/.docx/...` via `memory/ingest.py`; pastas em
  `JARVIS_WATCH_DIRS` são indexadas pela rotina das 02:00.
- Conectores externos (Notion, Google Drive) entram aqui como novas fontes.

## Autonomia e segurança
| Modo | Comportamento |
|------|---------------|
| `safe` (padrão) | ações sensíveis (escrever arquivo, rodar shell) viram pedido de aprovação |
| `trusted` | executa ações sensíveis, mas mantém bloqueios destrutivos |
| `yolo` | executa tudo, exceto comandos destrutivos (sempre bloqueados) |

Aprovações ficam na tabela `approvals` e podem ser liberadas pelo dashboard
(`POST /approvals/{id}/approved`) ou, no futuro, pelo Telegram.

## Persistência (sempre-ligado no Windows)
- `install.ps1` registra uma **Tarefa Agendada** que roda
  `pythonw -m jarvis.core.watchdog` **no logon**, sem janela.
- O watchdog relança o serviço se ele terminar.
- Alternativa robusta: instalar como Serviço do Windows com NSSM.

## Interfaces
- **API** FastAPI em `127.0.0.1:8765` (`/ask`, `/tasks`, `/memory/*`, `/status`,
  `/approvals`).
- **Dashboard**: página *Jarvis* no app `stark` (React).
- **CLI**: `python -m jarvis.cli ...`.
- **Telegram** (opcional): notificações e aprovações remotas.

## Como estender
- **Nova ferramenta:** crie a função em `tools/` e registre em
  `tools/registry.py` (defina `sensitive=True` se for arriscada).
- **Nova automação:** adicione um job em `core/scheduler.py`.
- **Nova fonte de memória:** alimente `memory.add(...)` a partir do conector.
- **Trocar modelo:** ajuste `OLLAMA_MODEL` / `GEMINI_MODEL` no `.env`.

## Limitações honestas
- A inteligência do modo local depende do hardware; modelos pequenos erram mais.
  O modo híbrido mitiga caindo para Gemini.
- Tool-calling em modelos locais varia; `qwen2.5` e `llama3.1` funcionam bem.
- "Zero bug" não existe; o design prioriza recuperação de falhas e auditoria.
