# JARVIS — assistente autônomo local-first

Robô pessoal que roda no seu computador (Windows), executa tarefas, ajuda em
projetos, roda automações 24/7 e mantém um "segundo cérebro" (memória
pesquisável). Local-first e gratuito: cérebro local via **Ollama**, com
**Gemini** (cota grátis) como reserva.

## Instalação rápida (Windows)

```powershell
git pull
./install.ps1
```

O instalador cria o ambiente, instala dependências, baixa os modelos do Ollama,
cria o `.env` e registra o JARVIS para iniciar junto com o Windows.

## Uso

```powershell
# inicia o serviço (API + worker + agendador) — fica vivo em segundo plano
.\.venv\Scripts\python.exe -m jarvis.core.watchdog

# falar com o Jarvis (executa na hora)
.\.venv\Scripts\python.exe -m jarvis.cli ask "Resuma os PDFs da pasta Downloads"

# enfileirar uma tarefa para rodar em segundo plano
.\.venv\Scripts\python.exe -m jarvis.cli task "Organizar projeto" "Crie um README no projeto X"

# indexar pastas no segundo cérebro
.\.venv\Scripts\python.exe -m jarvis.cli ingest "C:/Users/voce/Notas"

# buscar na memória
.\.venv\Scripts\python.exe -m jarvis.cli search "o que decidi sobre o projeto X"

# status
.\.venv\Scripts\python.exe -m jarvis.cli status
```

Painel web: o app `stark` tem uma página **Jarvis** que conversa com
`http://127.0.0.1:8765`.

## Estrutura

| Pasta | Papel |
|-------|-------|
| `brain/` | Cérebro híbrido (Ollama local + Gemini fallback) |
| `agent/` | Loop ReAct (pensar → ferramenta → observar) |
| `tools/` | Ferramentas: arquivos, shell, web, memória, notificação |
| `core/` | Banco, fila de tarefas, scheduler, serviço, watchdog |
| `memory/` | Segundo cérebro (embeddings locais + busca) e ingestão |
| `api/` | API HTTP (FastAPI) |
| `cli.py` | Linha de comando |

## Segurança

- Escrita de arquivos restrita às pastas em `JARVIS_ALLOWED_WRITE_DIRS`.
- Comandos destrutivos são bloqueados.
- No modo `safe` (padrão), ações sensíveis vão para uma fila de **aprovação**.
- Toda ação é registrada na tabela `audit`.
