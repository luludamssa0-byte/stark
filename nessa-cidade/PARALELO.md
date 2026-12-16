# Vários agentes ao mesmo tempo (Cursor + Claude Code)

A orquestra roda os 4 canais na mesma pasta. Você pode abrir várias sessões do Claude ao mesmo tempo: uma por canal, ou mais de uma no mesmo canal, cada uma em um episódio diferente.

## Como abrir

No Cursor, abra a pasta do projeto (a que tem `CLAUDE.md`). Para cada sessão, abra um terminal novo (Terminal → New Terminal, ou divida com o ícone ⊞) e rode `claude` com um nome:

```bash
claude -n c3-roteiro
```

```bash
claude -n c1-biografias
```

No PowerShell, para a sessão já nascer presa a um canal (os scripts usam isso quando o comando não diz o canal):

```powershell
$env:CANAL = "c1"; $env:SESSAO = "c1-biografias"; claude -n c1-biografias
```

Na extensão do Claude Code no Cursor dá para abrir várias conversas em abas: vale a mesma regra, cada uma diz o canal no comando.

Em cada sessão, todo comando começa pelo canal:

| Sessão | Exemplo |
|---|---|
| Canal 1 | `/novo-episodio c1 Santos Dumont e o 14-bis` |
| Canal 3 | `/montar-episodio c3 EP10` |
| Canal 3, outra aba | `/revisar-roteiro nessa EP06` |
| Qualquer uma | `/canais` (fila e reservas de todos) |

## O que impede uma sessão de atropelar a outra

| Recurso | Como fica seguro |
|---|---|
| Quadro de episódios | um por canal (`canais/<slug>/quadro.json`; Canal 3: `quadro/quadro.json`), travado a cada escrita (`quadro.py`) |
| Episódio | **reserva**: `quadro.py --canal c3 proximo --agente enredo` pega o próximo livre; `pegar EPxx` pega um específico. Outra sessão recebe "reservado por …" e vai para outro. A reserva vence sozinha (2 h; `/montar-episodio` usa 6 h) |
| Sessão que chama vários papéis | `--sessao NOME` (ou `SESSAO`): a reserva é da sessão; todos os subagentes que ela chama com o mesmo nome passam; dura até `soltar` |
| Mural do canal | só por `python scripts/canal.py mural <canal> ...`, com trava |
| Memória de cada papel | uma por canal (`canais/<slug>/memoria/<papel>.md`; Canal 3: `agentes/<papel>/memoria.md`) |
| Bíblia e série | cada canal tem a sua; só o papel dono escreve |
| Rodada automática | uma tarefa por canal (`agendar.ps1 -Canal c1`), trava por canal; ela reserva o que vai mexer e pula o que você reservou |
| Créditos de voz | a conta do ElevenLabs é uma só para os 4 canais: nenhuma sessão gera voz sem o seu "sim" na conversa |

Ver quem está em quê: `/canais`, ou `python scripts/quadro.py --canal c3 reservas`.
Sessão travou ou fechou no meio: a reserva vence sozinha; para liberar na hora, `python scripts/quadro.py --canal c3 soltar EP10 --agente orquestrador`.

## Quando NÃO usar worktree

`claude -w nome` cria uma cópia da pasta (git worktree). Cada cópia tem o próprio `quadro.json`, então as reservas e a fila deixam de ser compartilhadas. Use worktree só para mudar o sistema (prompts, scripts, régua) sem mexer na produção; para produzir episódios, todas as sessões ficam na mesma pasta.

## Limites da máquina

Render no Blender e download com yt-dlp pesam. Rode no máximo um render por vez (a rodada já limita a 1 por canal) e dê horários diferentes às tarefas de cada canal.

## Canal novo ou canal em rascunho

`python scripts/canal.py validar` mostra o que falta (formato, régua, voz, motor de imagem). Enquanto faltar, o canal só faz ideia e roteiro: o roteiro passa pelo checador com as regras que existem, e `/montar-episodio` para e lista o que você precisa decidir.
Para o canal ganhar regras, edite `canais/<slug>/canal.json` (régua, voz, produção), a `biblia.md` e, se quiser, `canais/<slug>/agentes/<papel>.md` (regras de um papel só naquele canal).
