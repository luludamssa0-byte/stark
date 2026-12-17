---
tipo: neuronio
slug: orquestra-4-canais
data: 2026-12-16
status: concluído   # em-processamento → concluído | bloqueado
spec: "[[2026-12-16_orquestra-4-canais.spec]]"
tags: [token-max, rede-neural]
---

# 🧠 Orquestra adaptável aos 4 canais (vários agentes no Cursor)

Hub: [[🧠 Rede Neural]] · Spec: [[2026-12-16_orquestra-4-canais.spec]] · Projeto: [[CLAUDE]] · Anterior: [[2026-12-15_nessa-cidade-proximos-passos]]

## Sinapses (memória conjunta)
| Nota | O que contribui |
|------|-----------------|
| [[CLAUDE]] | regras duras (voz, postagem, nada inventado) e a estrutura `.claude/` feita ontem, só para o Canal 3 |
| [[🏠 Início]] | entrada da vault; último trabalho = próximos passos do Nessa Cidade |
| [[2026-12-15_nessa-cidade-proximos-passos]] | o que já existe: régua v2, portão, 15 subagentes, 3 comandos, automação `claude -p` |
| [[biblia-do-canal]] | Canal 3 é o primeiro a rodar; o próximo previsto é o Canal 4 (board "Orquestra dos Canais") |
| [[conexoes-que-faltam]] | D3: voz decidida só para o Canal 3 (ElevenLabs) |
| Board Miro "Orquestra dos Canais" (só trechos da busca) | Canal 1 Biografias (fatos com fonte, voz central), Canal 4 RPG de progressão (bíblia da série), Canal 2 tema em aberto; v2: prompt + memória própria + mural por canal, um time por canal |
| Memória do Claude | sem notas salvas (índice vazio; sem app do GitHub ligado) |

## Conflitos memória × prompt
- Ontem tudo foi feito "para o Nessa Cidade" (CLAUDE.md, agentes, comandos). O prompt de hoje pede os 4 canais → o Canal 3 vira um canal entre quatro, sem mudar caminho.
- Board v2 fala em `minha-memoria.md` por área; o projeto usa `agentes/<papel>/memoria.md` → mantido para o Canal 3 (nada é movido); canais novos usam `canais/<slug>/memoria/<papel>.md`.

## Saídas
- `canais/` (4 × `canal.json`, bíblia, mural; `serie.json` no c4) e [[canal.py]] — T1
- [[checar_roteiro.py]] (régua do canal, fatos com fonte, continuidade), [[quadro.py]] (`--canal`, `iniciar`, `proximo`/`pegar`/`soltar`/`reservas`), [[medir_roteiros.py]] (`--canal`) — T2
- `.claude/agents/` (15, com canal e sessão), [[regras-comuns]] (seção Canal), aviso Multicanal nos 15 prompts, skill [[roteiro-por-canal]], comandos com canal + `/canais` — T3
- `automacao/` (`rodada.ps1 -Canal`, `agendar.ps1 -Canal`, prompt com `{{CANAL}}`, [[LEIA]]), [[PARALELO]], [[CLAUDE]], [[README-WINDOWS]], [[COMO-USAR]] — T4
- `testes/multicanal/` (fixtures c1/c4) — T5

## Log de revisão
| Task | Ciclo | Resultado | O que mudou |
|------|-------|-----------|-------------|
| T1 | 1 | ✅ | 4 canais resolvem por id, número, slug e apelido; `validar` lista 8/10/9 faltas em c1/c2/c4 e 0 no c3; nada preenchido além dos trechos do board |
| T2 | 1 | ⚠️ | regressão do checador no c3 diferia em "~38 s" × "~38.1 s"; `medir_roteiros.py --canal c1` quebrava sem episódios |
| T2 | 2 | ✅ | arredondamento igual ao antigo (18 roteiros idênticos); canal sem episódios avisa e sai; `quadro.py listar/fila` iguais com e sem `--canal c3` |
| T3 | 1 | ⚠️ | `/montar-episodio` reservava como orquestrador e travaria os subagentes (visual, áudio…) do próprio fluxo |
| T3 | 2 | ✅ | reserva por sessão (`--sessao`/`SESSAO`): papéis da mesma sessão passam, dura até `soltar`; subagentes recebem `sessao:` |
| T4 | 1 | ⚠️ | linha inútil de `reservas` no fim do `rodada.ps1`; prompt ainda falava em "3 arquivos finais" (número do c3) |
| T4 | 2 | ✅ | linha tirada; "um por plataforma do canal"; `.ps1` com BOM e `param` no topo |
| T5 | 1 | ✅ | sessões A/B pegam EPs diferentes, B é recusada no EP de A, C recebe "nada"; reserva de papel some ao mudar status; 40 escritas paralelas (10+10 ideias, 20 linhas de mural) sem perda |

## Revisão final
| Critério | Status | Evidência |
|----------|--------|-----------|
| A1 registro dos 4 canais, faltas sem inventar | ✅ | `canal.py listar` / `validar`; c1, c2, c4 em `rascunho` com `[FALTA]` |
| A2 Canal 3 intacto | ✅ | checador: 18 roteiros com saída idêntica à de antes (EP11 PASSOU, EP08 REPROVOU); `quadro.py listar/fila` idênticos |
| A3 checador por canal | ✅ | `testes/multicanal/c1_sem_fonte.json` reprova (fato 2 sem fonte); c4 reprova personagem fora da série, nível que volta e poder não declarado |
| A4 reserva de episódio | ✅ | teste em cópia: "EP01 está reservado por enredo@A" para a sessão B |
| A5 escrita paralela | ✅ | 10/10 ideias no c1, 10/10 no c4, 20/20 linhas no mural |
| A6 comandos e subagentes com canal | ✅ | 4 comandos pedem o canal na 1ª palavra e param se não resolver; 15 subagentes leem `canal.py caminhos` |
| A7 automação por canal sem publicar | ✅ | `-Canal`, trava/log/relatório por canal; Posty, ElevenLabs, push e curl continuam em `--disallowedTools` (não executado no Windows) |
| A8 guia de paralelo | ✅ | `PARALELO.md` (sessões, reservas, quando não usar worktree), `CLAUDE.md`, README |

## Bloqueios
- Board "Orquestra dos Canais" no Miro: a leitura completa foi recusada; só os trechos da busca entraram. Canais 1, 2 e 4 seguem com `[FALTA]` (formato, régua, voz, motor de imagem; tema do c2; personagens do c4).
- Não executado aqui: `rodada.ps1`/`agendar.ps1` no PowerShell e duas sessões reais dentro do Cursor (a concorrência foi testada com processos em paralelo).
