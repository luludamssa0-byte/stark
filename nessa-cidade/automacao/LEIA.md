# Automação da fila (Windows)

Uma vez por dia, **para cada canal agendado**, o Agendador de Tarefas roda `rodada.ps1 -Canal <canal>`, que chama o Claude Code em modo headless (`claude -p`) com o prompt `prompt-rodada.md`. A sessão faz o papel do Orquestrador daquele canal e chama os subagentes de `.claude/agents/` na ordem da fila:

```
Ideia → (Enredo) Enredo pronto → (Qualidade, portão do roteiro) Roteiro aprovado → (Visual) Visual pronto
→ (Áudio: prepara o texto e PARA, esperando a Lulu pedir a voz) → Áudio pronto → (Cenas) Cenas prontas
→ (Edição) Edição pronta → Para revisão → (Qualidade + YouTuber + Lulu) Aprovado → (Postagem) pacote em final/ → pronto para postar
```

## Travas (o que ela nunca faz)

| Risco | Trava |
|---|---|
| Publicar | Posty em `--disallowedTools` e em `deny` no `.claude/settings.json`; o Despachante não tem ferramenta de publicação; o prompt proíbe |
| Gastar crédito do ElevenLabs | `mcp__ElevenLabs` em `--disallowedTools`; em `-p` ninguém aprova o `ask` do settings; o Áudio só prepara o texto |
| Aprovar sem a Lulu | `quadro.py` exige o OK dela nos 5 primeiros postados |
| Roteiro fraco virar cena | portão `Enredo pronto → Roteiro aprovado` roda `checar_roteiro.py` no código |
| Duas rodadas do mesmo canal juntas | arquivo-trava `relatorios\log\rodada-<canal>.trava` + `MultipleInstances IgnoreNew`. Canais diferentes podem rodar juntos |
| Rodada e você mexendo no mesmo episódio | a rodada reserva o episódio (`quadro.py pegar`, sessão `rodada-<canal>`); o que você ou outra sessão reservou, ela pula |
| Canal sem régua, voz ou motor definidos | o prompt manda rodar só ideias e roteiro e listar o que falta (`canal.py validar`) |
| Rodada travada | limite de 4 h no Agendador |

## Ligar

1. Abra o PowerShell na pasta do projeto e teste uma rodada na mão (leva de minutos a ~1 h se tiver render):

```bash
powershell -ExecutionPolicy Bypass -File automacao\rodada.ps1 -Canal c3
```

2. Leia `relatorios\rodada-c3-AAAA-MM-DD.md` e o log em `relatorios\log\`. Se estiver tudo certo, agende (uma tarefa por canal, horários diferentes):

```bash
powershell -ExecutionPolicy Bypass -File automacao\agendar.ps1 -Canal c3 -Hora 08:00
```

3. Desligar:

```bash
Unregister-ScheduledTask -TaskName "Orquestra-Rodada-c3" -Confirm:$false
```

O PC precisa estar ligado e com o seu usuário logado no horário (se estiver desligado, a tarefa roda quando ligar, por causa do `StartWhenAvailable`). O Claude Code usa o login que você já fez com `claude` no terminal.

Antes de agendar, confira que as opções ainda existem na sua versão: `claude --help` deve listar `--allowedTools` e `--disallowedTools`.

## Alternativa: n8n local

Se preferir o n8n: um fluxo com **Schedule Trigger** (todo dia 08:00) → **Execute Command** com
`powershell -NoProfile -ExecutionPolicy Bypass -File C:\canais\nessa-cidade\automacao\rodada.ps1 -Canal c3` (um nó por canal)
→ **Read Binary File** do `relatorios\rodada-<canal>-<data>.md` → um aviso para você (e-mail ou Telegram, a escolher). As travas continuam as mesmas, porque quem roda é o mesmo `rodada.ps1`. O nó Execute Command precisa estar liberado no seu n8n (ele vem desligado em algumas versões).
