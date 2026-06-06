# Projeto JARVIS — Plano Mestre

> Transformar o computador (Windows) em um assistente autônomo estilo Tony Stark:
> executa tarefas no PC, ajuda em projetos, roda automações 24/7 e mantém um
> "segundo cérebro" (memória pesquisável). Tudo de graça, local-first, com
> Gemini grátis como reserva.

## 1. Decisões já tomadas
- **SO do servidor:** Windows (daemon via Task Scheduler + watchdog; opção NSSM).
- **Cérebro de IA:** Híbrido — **Ollama** local (grátis/privado/offline) como padrão,
  **Gemini** (cota gratuita) como fallback para tarefas pesadas.
- **Missão:** (1) executar tarefas no computador, (2) ajudar em projetos,
  (3) automações/rotinas agendadas, (4) painel de controle, (5) segundo cérebro.

## 2. Arquitetura (visão geral)

```
                       ┌──────────────────────────────────────────┐
                       │         JARVIS CORE (Python service)       │
   Você ──chat/CLI──▶  │                                            │
   Dashboard (React) ─▶│  ┌────────────┐   ┌────────────────────┐  │
   Telegram (celular)─▶│  │ Orquestrador│──▶│  Loop do Agente     │  │
                       │  │ + Fila SQLite│   │ (pensa→usa ferramenta│ │
   Agendador (cron) ─▶ │  │ + Scheduler  │   │  →observa→repete)   │  │
                       │  └────────────┘   └─────────┬──────────┘  │
                       │        ▲                      │             │
                       │        │             ┌────────▼─────────┐   │
                       │   ┌────┴─────┐        │   FERRAMENTAS     │   │
                       │   │  CÉREBRO  │        │ arquivos, shell, │   │
                       │   │ Ollama ⇄  │        │ web, git, apps,  │   │
                       │   │ Gemini    │        │ notificações...  │   │
                       │   └───────────┘        └──────────────────┘   │
                       │        ▲                                      │
                       │   ┌────┴───────────────────────────────┐     │
                       │   │  MEMÓRIA / SEGUNDO CÉREBRO          │     │
                       │   │  SQLite + sqlite-vec (embeddings    │     │
                       │   │  locais via Ollama nomic-embed)     │     │
                       │   │  + ingestão de pastas/PDF/Notion/   │     │
                       │   │  Google Drive                       │     │
                       │   └─────────────────────────────────────┘     │
                       └──────────────────────────────────────────────┘
                            ▲                                   │
                       Watchdog (reinicia se cair)         Logs + Auditoria
```

## 3. Componentes e o que cada um faz

### 3.1 Cérebro (`jarvis/brain/`)
- Camada de abstração `Brain` com `chat()` e `embed()`.
- **Provider Ollama** (padrão): modelo com tool-calling (ex.: `qwen2.5:7b` ou
  `llama3.1:8b`); embeddings com `nomic-embed-text`.
- **Provider Gemini** (fallback): usa a `GEMINI_API_KEY` gratuita já existente no app.
- Roteamento automático: local por padrão; sobe para Gemini se a tarefa for
  marcada "pesada", se o modelo local falhar, ou se Ollama estiver offline.

### 3.2 Loop do Agente (`jarvis/agent/`)
- Ciclo ReAct: **pensar → escolher ferramenta → executar → observar → repetir**
  até concluir a tarefa ou atingir limite de passos.
- Cada passo é registrado (auditoria). Suporta cancelamento e timeout.

### 3.3 Ferramentas (`jarvis/tools/`) — "as mãos" do Jarvis
- `files`: ler/escrever/mover/buscar arquivos (com sandbox de pastas permitidas).
- `shell`: rodar PowerShell/cmd (allowlist + bloqueio de comandos perigosos).
- `web`: buscar na web e baixar páginas (fetch).
- `git/projects`: clonar, criar branch, commitar, abrir PR (helpers de projeto).
- `apps`: abrir programas, screenshot, notificação Windows (toast).
- `memory`: salvar/buscar no segundo cérebro (RAG).
- `notify`: Telegram (para te avisar no celular quando você não está no PC).
- **Segurança em camadas:** ações seguras rodam sozinhas; ações sensíveis
  (deletar em massa, comandos fora da allowlist, gastar dinheiro) vão para uma
  **fila de aprovação** que você libera pelo dashboard ou respondendo no Telegram.

### 3.4 Orquestrador + Fila + Scheduler (`jarvis/core/`)
- Fila durável em SQLite (sobrevive a reinício/queda).
- Tarefas recorrentes tipo cron (APScheduler): ex. "todo dia 02:00, ingerir novos
  arquivos e gerar um briefing matinal".
- Watchdog reinicia o serviço se ele cair.

### 3.5 Memória / Segundo Cérebro (`jarvis/memory/`)
- SQLite + `sqlite-vec` para busca vetorial (RAG) — tudo local, sem nuvem paga.
- Ingestão: monitora pastas (watchdog), faz parse de PDF/DOCX/TXT/MD, gera
  embeddings locais e indexa.
- Conectores: **Notion** e **Google Drive** (já disponíveis via MCP) para puxar
  suas notas e documentos.

### 3.6 Interfaces
- **Backend local** FastAPI (`http://127.0.0.1:8765`): chat, tarefas, memória, status.
- **Dashboard**: reaproveitar o app React `stark` como "JARVIS Command Center"
  (status do robô, conversa, lista de tarefas, busca na memória, logs).
- **CLI** `jarvis`: `jarvis ask "..."`, `jarvis task add "..."`, `jarvis status`.
- **Telegram bot** (grátis): conversar e aprovar ações de qualquer lugar.

### 3.7 Confiabilidade ("funcionar sem bug, sem você ver")
- Roda como serviço no logon do Windows (pythonw, sem janela) + watchdog.
- Logs estruturados + log de auditoria de toda ação.
- Tratamento de erro com retry/backoff; nunca derruba o serviço por uma tarefa.
- Modo "respeitar o usuário": não roda jobs pesados se detectar uso intenso/jogo.

## 4. Entregáveis desta sessão (no repositório `stark`)
1. `docs/JARVIS_PLAN.md` — este plano.
2. `docs/JARVIS_ARCHITECTURE.md` — arquitetura detalhada + decisões.
3. **`JARVIS_BUILD_PROMPT.md`** — o **prompt-mestre** para colar no Claude Code do
   seu terminal (com acesso total ao PC), que instala e finaliza tudo no Windows.
4. **Scaffold Python funcional** em `jarvis/`:
   - `brain/` (Ollama + Gemini), `agent/` (loop ReAct), `tools/`, `core/`
     (fila+scheduler+watchdog), `memory/` (sqlite-vec + ingestão), `api/` (FastAPI),
     `cli.py`.
5. `requirements.txt`, `.env.example`, `install.ps1` (instalador Windows:
   Python deps, Ollama, modelos, Task Scheduler), `jarvis/README.md`.
6. Ponte no dashboard `stark` para falar com o backend do Jarvis (pág. "Jarvis").
7. Commit na branch `claude/gracious-thompson-cwVcm` + Pull Request em rascunho.

## 5. Como você vai usar depois (no seu Windows)
1. `git pull` do repositório.
2. Rodar `install.ps1` (instala tudo e registra o serviço que inicia no boot).
3. Abrir o dashboard / falar pelo Telegram. Pronto: o Jarvis roda sozinho à noite.
4. Para evoluir, colar `JARVIS_BUILD_PROMPT.md` no Claude Code do terminal.

## 6. O que é honesto esperar
- "Sem nenhum bug" não existe em software — mas a arquitetura é robusta:
  fila durável, watchdog, auditoria, fila de aprovação para ações perigosas.
- Qualidade do "cérebro" local depende do hardware. Por isso o **híbrido**:
  cai para Gemini grátis quando precisar de mais inteligência.
- Tudo gratuito: Ollama (local), Gemini (cota grátis), Telegram (grátis),
  SQLite/sqlite-vec (open source). Sem custo recorrente.
