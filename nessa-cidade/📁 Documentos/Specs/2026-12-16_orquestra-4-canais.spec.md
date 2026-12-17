---
tipo: spec
slug: orquestra-4-canais
data: 2026-12-16
status: concluído   # spec → em-processamento → concluído | bloqueado
neuronio: "[[2026-12-16_orquestra-4-canais]]"
projeto: "[[CLAUDE]]"
tags: [token-max, spec]
---

# SPEC — Orquestra adaptável aos 4 canais, com vários agentes ao mesmo tempo no Cursor

## Prompt-fonte
> olha isso não é apenas para essa cidade e para diversos tipos de videos dos canais que voce sabe então faça de um modo que seja adaptavel ainda para qualque tipo dos nossos 4 canais dependo do comando okk sendo para utilizavel no cursor com diversos agentes do claude funcionando ao mesmo tempo ok alguma perguta se tiver apenas

## Objetivo
O projeto deixa de ser só do Nessa Cidade: cada comando recebe o canal (c1 a c4), e scripts, agentes e automação leem as regras daquele canal num arquivo `canal.json`. Duas ou mais sessões do Claude no Cursor podem trabalhar ao mesmo tempo (canais diferentes ou episódios diferentes do mesmo canal) sem se atropelar.

## Contexto
Board do Miro "Orquestra dos Canais" (lido só pela busca, 16/12): 4 canais numa orquestra só. Trechos lidos: "Canal 1 · Biografias · YouTube · Histórias de pessoas importantes, imagens com áudio … pesquisador trava datas e fatos com fonte, nada inventado. A voz é a peça central." / "Canal 4 · RPG de progressão · YouTube · História de progressão estilo anime, em stic… bíblia da série (níveis, poderes, personagens) para nenhum episódio contradizer o anterior." / "Tema do Canal 2? (Pesquisador sugere 3)" / v2: "cada área tem prompt próprio, memória própria (minha-memoria.md) e memória compartilhada do canal (mural.md)", "um time por canal". Canal 3 = Nessa Cidade, o único que já roda.

## Requisitos
| ID | Regra | Verificação |
|----|-------|-------------|
| R1 | Cada canal DEVE ter um `canal.json` com id, apelidos, formato, caminhos (bíblia, episódios, quadro, mural, memória do papel), régua e voz | `python scripts/canal.py listar` mostra os 4 |
| R2 | Dado de canal que não foi lido em fonte NUNCA é inventado: fica `null` ou `"[FALTA: ...]"` | `python scripts/canal.py validar` lista as faltas |
| R3 | O Canal 3 DEVE continuar funcionando sem mudar caminho nenhum (bíblia, episódios, quadro, memórias atuais) | EP11 continua PASSOU, EP08 REPROVOU; `quadro.py --canal c3 listar` igual a sem `--canal` |
| R4 | `checar_roteiro.py` DEVE tirar a régua do `canal.json` do canal (campo `canal` do roteiro ou `--canal`) e só aplicar o que o canal define | roteiro de teste c1 com fato sem fonte reprova; c4 com personagem fora da série reprova |
| R5 | `quadro.py` DEVE aceitar `--canal`, usar o quadro e os episódios daquele canal e ter `pegar`/`soltar` para um agente reservar um episódio | dois agentes no mesmo EP: o segundo é recusado |
| R6 | Escrita compartilhada (quadro, mural) DEVE passar por trava de arquivo; memória de papel DEVE ser por canal | teste com processos em paralelo sem perda de escrita |
| R7 | Os 3 comandos DEVEM receber o canal como 1º argumento e parar se ele não for reconhecido; DEVE existir `/canais` | leitura dos arquivos em `.claude/commands/` |
| R8 | Os 15 subagentes DEVEM receber o canal no pedido e ler `canal.json` + bíblia + mural + regras do papel naquele canal antes de agir | leitura de `.claude/agents/*.md` |
| R9 | A automação DEVE rodar por canal (`-Canal`), com trava e log por canal, e NUNCA publicar nem gastar voz | `rodada.ps1`/`agendar.ps1` |
| R10 | DEVE existir guia de uso em paralelo no Cursor (uma sessão por canal, reserva de episódio, worktree opcional) | `PARALELO.md` |
| R11 | Regras duras continuam: NUNCA postar, NUNCA gastar ElevenLabs sem pedido, NUNCA mover/apagar nota existente | `settings.json` inalterado nas negações; `git diff --stat` sem remoção |

## Critérios de aceite
| ID | Critério (sim/não) | Requisitos |
|----|--------------------|------------|
| A1 | `canal.py listar` mostra c1–c4 e `validar` aponta as faltas dos canais 1, 2 e 4 sem inventar nada? | R1, R2 |
| A2 | Canal 3 intacto: EP11 PASSOU, EP08 REPROVOU, `quadro.py` sem `--canal` = `--canal c3`? | R3 |
| A3 | Checador por canal reprova fato sem fonte (c1) e personagem fora da série (c4)? | R4 |
| A4 | `pegar`/`soltar` funcionam e um segundo agente é recusado no episódio reservado? | R5 |
| A5 | 20 escritas em paralelo no quadro/mural não perdem nenhuma? | R6 |
| A6 | Comandos e subagentes pedem/recebem o canal e leem o `canal.json`? | R7, R8 |
| A7 | Automação por canal, sem publicar nem gastar voz? | R9, R11 |
| A8 | `PARALELO.md`, `CLAUDE.md` e README explicam o uso com vários agentes no Cursor? | R10 |

## Fora do escopo
- Produção de vídeo dos canais 1, 2 e 4 (motor de imagem, voz, edição): não existe definição; fica `[FALTA]` em `canal.json → producao`.
- Escolher o tema do Canal 2.
- Ligar o agendamento.

## Suposições
- A Lulu recusou a leitura completa do board no Miro; uso só os trechos que a busca já trouxe. O resto fica `[FALTA]` e entra nas perguntas finais.
- "dependendo do comando" = o canal é o 1º argumento de cada comando (`/novo-episodio c1 ...`), com apelidos (c1, 1, biografias…).
- Sem canal no comando: os scripts assumem `c3` para não quebrar o que já existe; comandos e subagentes NÃO assumem, pedem o canal.
- A pasta `nessa-cidade/` fica com esse nome (renomear quebraria caminhos e o PR); vira a raiz da orquestra. Renomear é decisão da Lulu.
- Canais novos moram em `canais/<slug>/` (bíblia, mural, quadro, episódios, memória por papel). O Canal 3 aponta para as pastas que já existem.
- "Vários agentes ao mesmo tempo" = várias sessões do Claude Code (abas do terminal ou chats do Cursor) na mesma pasta.

## Riscos
- Duas sessões editando o mesmo arquivo de texto (memória, bíblia) → memória por canal e papel; mural só por script com trava; reserva de episódio no quadro.
- Prompts dos papéis são do Canal 3 → camada de canal (`canais/<slug>/agentes/<papel>.md`) e aviso no topo de cada prompt.
- Régua de vídeo longo (Canal 1/4 podem ser longos) não existe → campos `null` desligam a checagem e o validador mostra a falta.

## Plano
Registro de canais (`canais/` + `scripts/canal.py`) → scripts lendo o canal (checador, quadro com reserva, medidor) → agentes, skill e comandos recebendo o canal → automação por canal → guia de paralelo e CLAUDE.md → testes de concorrência e de regressão do Canal 3.

## Tasks
- [x] T1 — Registro: `canais/` com 4 `canal.json`, bíblias/murais/série-modelo dos canais 1, 2, 4 e `scripts/canal.py` (listar, mostrar, resolver, validar, mural) (R1, R2, R6)
- [x] T2 — Scripts por canal: `checar_roteiro.py` (régua do canal, fatos com fonte, continuidade), `quadro.py` (`--canal`, `pegar`/`soltar`), `medir_roteiros.py` (R3, R4, R5, R6)
- [x] T3 — Agentes, skill e comandos multicanal: 15 subagentes, `regras-comuns.md`, aviso nos prompts, skill `roteiro-por-canal`, comandos com canal + `/canais` (R7, R8, R11)
- [x] T4 — Automação por canal + `PARALELO.md` + `CLAUDE.md` + README (R9, R10, R11)
- [x] T5 — Testes: regressão do Canal 3, checador c1/c4, reserva, 20 escritas paralelas (todos os A#)
