---
tipo: spec
slug: nessa-cidade-proximos-passos
data: 2026-12-15
status: em-processamento   # spec → em-processamento → concluído | bloqueado
neuronio: "[[2026-12-15_nessa-cidade-proximos-passos]]"
projeto: "[[CLAUDE]]"
tags: [token-max, spec]
---

# SPEC: Nessa Cidade, próximos passos (diagnóstico → agentes → projeto → automação → teste)

## Prompt-fonte
> Claude, então você tem que fazer umas coisas aqui, ó. Leia o CLAUDE.md e continue pelos próximos passos, começando pelo diagnóstico dos roteiros. (+ zip `nessa-cidade-claude-code.zip`)

## Objetivo
Ao fim existe: (1) um diagnóstico escrito e medido dos roteiros EP02–EP09, com exemplos linha a linha; (2) os agentes Enredo e Qualidade reescritos, sem contradição, sobre `gestor-de-conteudo` + `content-principles`; (3) a pasta pronta para abrir no Cursor + Claude Code no Windows; (4) uma automação da fila que nunca publica; (5) um roteiro novo escrito pelo sistema e comparado a um antigo.

## Contexto
Canal de teste "Nessa Cidade" (Shorts/Reels/TikTok, pt-BR), orquestra de 15 agentes. EP02–EP09 estão prontos com voz, nada postado. O dono acha os roteiros fracos. Uma sessão anterior já criou a régua v2 (`agentes/regua-roteiro.md`), `scripts/checar_roteiro.py` e o teste `testes/roteiro-v2/EP10_vacuo.json`, mas o relatório de diagnóstico e a pasta `cursor/` citados nela não vieram no zip, e os prompts de Enredo e Qualidade ainda carregam regras antigas que batem de frente com a v2.

## Requisitos
| ID | Regra | Verificação |
|----|-------|-------------|
| R1 | O diagnóstico DEVE usar números medidos em código (voz real do ElevenLabs e `checar_roteiro.py`), nunca de cabeça | script em `scripts/medir_roteiros.py` gera a tabela do relatório |
| R2 | O diagnóstico DEVE cobrir gancho, ritmo, laços de curiosidade, final e especificidade, com exemplos linha a linha de cada EP02–EP09 | 8 seções de episódio, cada uma com fala citada → problema → reescrita |
| R3 | O diagnóstico DEVE usar `content-principles` e `gestor-de-conteudo` como régua e citar a parte de cada uma | referências "(CP §n)" / "(GC etapa n)" no texto |
| R4 | Os prompts de Enredo e Qualidade DEVEM ser reescritos inteiros, sem as regras antigas (2,9 pal/s, 30–40 s, 5 tempos, ~110 palavras, "fidelidade ao EP1 na estrutura") | grep não acha esses termos como regra nos 2 prompts |
| R5 | Nenhum agente NUNCA DEVE inventar views, falas de referência ou números; faltou dado → `[FALTA: ...]` e para | regra presente nos 2 prompts e na skill do canal |
| R6 | A pasta DEVE abrir no Cursor + Claude Code com `CLAUDE.md`, `.claude/agents/` (1 por papel, 15), `.claude/skills/`, `.claude/commands/` (`/novo-episodio`, `/revisar-roteiro`, `/montar-episodio`) e README de Windows (Python 3, ffmpeg, Blender) | `ls` mostra os arquivos; JSON/frontmatter válidos |
| R7 | Os scripts NUNCA DEVEM depender de caminho Linux fixo para rodar no Windows (fonte, `/usr/bin/python3`, `/mnt/...`) | grep por `/usr/` e `/mnt/` só acha fallback/comentário |
| R8 | A automação DEVE levar a fila ideia → roteiro → revisão → cenas → voz → montagem → qualidade → pronto para postar, via `claude -p` agendado no Agendador de Tarefas do Windows | `automacao/` com script de rodada, de agendamento e prompt |
| R9 | A automação NUNCA DEVE publicar, agendar post, nem gastar crédito do ElevenLabs sem pedido | ferramentas de Posty/ElevenLabs em `--disallowedTools` e `deny`/`ask` no settings |
| R10 | O teste DEVE produzir um roteiro novo pelo sistema (v2) e comparar com um antigo em tabela medida | `testes/roteiro-v2/EP11_*.json` + relatório de comparação; `checar_roteiro.py` PASSOU |
| R11 | Toda referência usada DEVE ter fonte real verificável; views e média do perfil só se lidas na fonte | links no `referencias`; campos sem dado marcados `[FALTA]` |

## Critérios de aceite
| ID | Critério (sim/não) | Requisitos |
|----|--------------------|------------|
| A1 | `relatorios/diagnostico-roteiros-2026-12-15.md` existe com tabela medida em código e 8 episódios linha a linha? | R1, R2, R3 |
| A2 | Os prompts de Enredo e Qualidade foram reescritos e o grep pelas regras antigas volta vazio? | R4, R5 |
| A3 | `.claude/agents/` tem 15 subagentes, `.claude/commands/` tem os 3 comandos, `.claude/skills/` tem as 2 skills externas + a do canal, e `.claude/settings.json` é JSON válido? | R6, R9 |
| A4 | `README-WINDOWS.md` explica instalar Python 3, ffmpeg, Blender, Claude Code e rodar cada comando? | R6 |
| A5 | Os scripts não têm caminho Linux obrigatório? | R7 |
| A6 | `automacao/` tem rodada (`claude -p`), agendamento no Windows e prompt, e nenhum caminho publica? | R8, R9 |
| A7 | Existe roteiro novo v2 que PASSA no `checar_roteiro.py` e um relatório comparando com um antigo? | R10, R11 |
| A8 | Nenhum número, view ou fala de referência foi inventado em nenhum arquivo novo? | R5, R11 |

## Fora do escopo
- Gerar voz (gasta crédito do ElevenLabs), renderizar cenas (Blender, ~54 min por episódio) e montar vídeo novo.
- Postar, agendar ou entrar em conta de rede social.
- Reescrever e reproduzir EP02–EP09 (o diagnóstico mostra como; refazer é decisão da Lulu).
- Armar a rotina diária (D11 continua da Lulu).

## Suposições
- Não existe vault do Obsidian nesta sessão: a pasta `nessa-cidade/` faz o papel de vault; `📁 Documentos/Specs/`, `🧠 Rede Neural/` e `🏠 Início.md` foram criados dentro dela.
- O projeto do Cursor é a própria pasta `nessa-cidade/` (abrir a pasta inteira), não uma subpasta `cursor/` como a régua citava; as referências foram ajustadas.
- O repositório desta sessão (`stark`) é outro projeto; `nessa-cidade/` entra numa pasta própria no branch de trabalho, só para guardar a entrega.
- "Sem referência, sem roteiro": daqui da nuvem o YouTube/TikTok/Instagram não abrem. As referências do teste vêm só do que a busca web devolver com fonte; o que faltar fica `[FALTA]` e o teste é marcado como PARCIAL nesse ponto.
- O roteiro de teste usa a ideia "que calor sobe um grau", que já estava no Banco (remix 3 do EP10).

## Riscos
- Diagnóstico virar opinião → cada achado ancorado em número medido ou em parte citada das skills.
- Agentes novos continuarem com cara de molde → a régua manda descartar roteiro que serviria trocando o assunto (CP "formula mode").
- `claude -p` agendado aprovar ou publicar sozinho → Posty e ElevenLabs bloqueados por flag e settings; quadro.py exige OK da Lulu na fase de confiança.
- Flags do Claude Code mudarem → README manda conferir `claude --help` antes de agendar.

## Plano
Medir os 8 roteiros em código (voz real + checador) e escrever o diagnóstico com exemplos. Reescrever Enredo e Qualidade inteiros sobre as duas skills e a régua v2, endurecendo o checador onde o diagnóstico achou coisa mensurável. Montar `.claude/` (subagentes finos que leem `agentes/<papel>/`, comandos, skills, settings) e README de Windows; tirar caminhos Linux dos scripts. Escrever a automação em PowerShell. Rodar o sistema num roteiro novo e comparar com o antigo.

## Tasks
- [x] T1 — Diagnóstico medido dos roteiros EP02–EP09 com exemplos linha a linha (R1, R2, R3)
- [x] T2 — Reescrever Enredo e Qualidade (prompt + memória), alinhar régua, skills.md, Bíblia e checador (R4, R5)
- [ ] T3 — Projeto Cursor + Claude Code: CLAUDE.md, .claude/agents, skills, commands, settings, README Windows, scripts sem caminho Linux (R6, R7, R9)
- [ ] T4 — Automação da fila com `claude -p` + Agendador de Tarefas, sem publicar (R8, R9)
- [ ] T5 — Teste: roteiro novo pelo sistema e comparação com um antigo (R10, R11)
