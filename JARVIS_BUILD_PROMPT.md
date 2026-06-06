# 🧠 PROMPT-MESTRE DO JARVIS — cole isto no Claude Code do seu terminal

> Como usar: no seu computador (Windows), abra o terminal na pasta do projeto
> `stark`, rode `claude`, e cole **todo o bloco abaixo** (entre as linhas `=====`).
> O Claude Code tem acesso ao seu computador e vai instalar, configurar, testar e
> deixar o Jarvis rodando sozinho. Já existe um scaffold pronto neste repositório
> (pasta `jarvis/`) — o prompt manda usá-lo e finalizá-lo, não recomeçar do zero.

---

```
=================================== INÍCIO ===================================
Você é o engenheiro que vai colocar meu assistente pessoal autônomo "JARVIS" para
funcionar de verdade neste computador Windows. Já existe um scaffold funcional na
pasta `jarvis/` deste repositório (cérebro híbrido Ollama+Gemini, agente ReAct,
ferramentas, memória/segundo cérebro, fila de tarefas, scheduler, API FastAPI,
CLI, watchdog e install.ps1). Sua missão é INSTALAR, VERIFICAR, CORRIGIR e
DEIXAR RODANDO 24/7 — e só depois melhorar. Trabalhe de forma autônoma; só me
pergunte se algo for genuinamente ambíguo ou exigir uma senha/chave minha.

REGRAS DE OURO
- Local-first e gratuito. Nada de serviços pagos. Cérebro local via Ollama;
  Gemini só na cota gratuita como reserva.
- Nunca rode comandos destrutivos. Respeite a sandbox de escrita do projeto.
- A cada etapa: faça → teste → mostre o resultado real (não diga "deve funcionar",
  prove rodando). Se um teste falhar, conserte antes de seguir.
- Commits pequenos e descritivos conforme avança.

ETAPA 0 — Diagnóstico
- Confirme: versão do Python (>=3.10), se `git` está ok, e se há GPU/RAM
  suficiente. Liste o que falta.

ETAPA 1 — Instalação base
- Rode `./install.ps1`. Se algo falhar (winget, permissão, etc.), conserte
  manualmente: crie `.venv`, instale `requirements.txt`, instale o Ollama
  (https://ollama.com/download) e baixe os modelos `qwen2.5:7b` e
  `nomic-embed-text`. Se o PC for fraco, troque para um modelo menor
  (`qwen2.5:3b` ou `llama3.2:3b`) ajustando `OLLAMA_MODEL` no `.env`.
- Crie o `.env` a partir do `.env.example`. Pergunte-me a `GEMINI_API_KEY`
  (https://aistudio.google.com/apikey) e, se eu quiser, o token do Telegram.
- Configure `JARVIS_WATCH_DIRS` (pastas que viram meu segundo cérebro) e
  `JARVIS_ALLOWED_WRITE_DIRS` (onde o Jarvis pode escrever).

ETAPA 2 — Verificação ponta a ponta (prove que funciona)
- `python -m jarvis.cli status` deve mostrar ollama=on.
- Teste o agente: `python -m jarvis.cli ask "crie um arquivo teste.txt na pasta
  permitida com a data de hoje e depois leia de volta"`. Confirme o resultado.
- Teste a memória: rode `ingest` numa pasta minha e depois `search`.
- Suba o serviço (`python -m jarvis.core.service`), e em outro terminal cheque
  `http://127.0.0.1:8765/status` e `/health`.
- Adicione uma tarefa pela API e confirme que o worker a executou.

ETAPA 3 — Sempre-ligado (o ponto central: funcionar quando eu não estou)
- Garanta que a Tarefa Agendada "JARVIS" existe e inicia o watchdog no logon,
  sem janela (pythonw). Teste reiniciando o computador OU encerrando o processo
  e confirmando que o watchdog o relança.
- Confirme que os logs vão para `~/.jarvis/jarvis.log` e que a fila sobrevive a
  reinício (SQLite em `~/.jarvis/jarvis.db`).

ETAPA 4 — Painel e notificações
- Rode o dashboard (`npm install && npm run dev`) e abra a página "Jarvis".
  Confirme que conversa com a API local.
- Se eu der o token do Telegram, faça o Jarvis me mandar uma mensagem de teste
  e, idealmente, aceitar comandos/aprovações por lá.

ETAPA 5 — Deixar inteligente e útil (melhorias, nesta ordem de prioridade)
1. Robustez do tool-calling local: se `qwen2.5` não chamar ferramentas de forma
   confiável, adicione um parser de fallback (interpretar JSON/ações do texto).
2. Memória melhor: ingestão incremental (não reindexar o que não mudou),
   deduplicação, e RAG citando a fonte nas respostas.
3. Rotinas úteis no scheduler: briefing matinal real, varredura de pastas,
   resumo de novidades dos meus projetos (git log), backup do `jarvis.db`.
4. Mais ferramentas: controle de apps/janelas, screenshot+visão, e-mail/agenda
   (se eu autorizar), e um conector de projetos (abrir/branch/commit/PR).
5. Conectar Notion e Google Drive como fontes do segundo cérebro.
6. Aprovações pelo Telegram (aprovar/negar ações sensíveis pelo celular).

ETAPA 6 — Qualidade
- Escreva alguns testes (pytest) para: agente (com cérebro fake), memória
  (cosseno/ingestão), fila (CRUD) e ferramentas (sandbox/bloqueios).
- Rode os testes e garanta que passam. Faça o commit final.

ENTREGA FINAL
- Me mostre: serviço rodando, dashboard aberto na página Jarvis, um exemplo real
  de tarefa executada de ponta a ponta, e o status (ollama/gemini/memória).
- Resuma o que ficou pronto, o que pode evoluir, e como eu uso no dia a dia.
==================================== FIM ====================================
```

---

## Dica de uso contínuo
Depois de instalado, para evoluir o Jarvis é só abrir o `claude` na pasta do
projeto e pedir em linguagem natural, por exemplo:

- "Jarvis, adicione uma ferramenta para ler meus e-mails do Gmail."
- "Crie uma rotina que todo domingo faz backup da minha pasta de projetos."
- "Conecte minha conta do Notion como fonte do segundo cérebro."

O Claude Code vai editar a pasta `jarvis/`, testar e reiniciar o serviço.
