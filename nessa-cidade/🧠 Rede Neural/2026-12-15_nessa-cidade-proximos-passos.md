---
tipo: neuronio
slug: nessa-cidade-proximos-passos
data: 2026-12-15
status: em-processamento   # em-processamento → concluído | bloqueado
spec: "[[2026-12-15_nessa-cidade-proximos-passos.spec]]"
tags: [token-max, rede-neural]
---

# 🧠 Nessa Cidade: próximos passos

Hub: [[🧠 Rede Neural]] · Spec: [[2026-12-15_nessa-cidade-proximos-passos.spec]] · Projeto: [[CLAUDE]]

## Sinapses (memória conjunta)
| Nota | O que contribui |
|------|-----------------|
| [[CLAUDE]] | estado em 15/12, os 5 próximos passos e as 2 regras duras (ElevenLabs, postagem) |
| [[biblia-do-canal]] | fórmula de 5 tempos, roteiro e ritmo do EP1, tiques já catalogados, pesquisa de público e CTA (Meta) |
| [[regua-roteiro]] | régua v2 já escrita na sessão anterior: números, estrutura, gancho com 5 candidatos, formato json v2 |
| [[SKILL]] (content-principles) | psicologia: linha vende linha, laços, especificidade, valor em 5–10 s, cortar fluff, frases < 9 palavras |
| [[SKILL]] (gestor-de-conteudo) | método: público → referências reais → desmontar → remix tópico × formato → FALA \| NA TELA; nunca inventar dado |
| [[revisao-antecipada-qualidade-2026-12-13]] | notas 6–9 e tiques entre episódios; correções que viraram os textos atuais |
| [[passe-antecipado-youtuber-2026-12-13]] | olhar de espectador: "Até que um dia" e "Comenta aí" tratados como assinatura (conflito com a v2) |
| [[EP10_vacuo]] | primeiro roteiro v2; referências PARCIAIS por bloqueio de rede |
| Memória do Claude | sem notas salvas (índice vazio) |

## Conflitos memória × prompt
- O passe do YouTuber (13/12) chamava "Até que um dia" e "Comenta aí" de assinatura do formato; a régua v2 (15/12) proíbe os dois. Segue a v2, que é a mais nova e vem do pedido da Lulu.
- A régua e `skills.md` citam uma pasta `cursor/` e um `relatorios/diagnostico-roteiros-2026-12-15.md` que não vieram no zip → recriados; o projeto do Cursor passa a ser a própria pasta `nessa-cidade/`.
- O prompt do Enredo ainda manda 2,9 pal/s, 30–40 s, 5 tempos e ~110 palavras, e o da Qualidade cobra "fidelidade ao EP1 (estrutura de 5 tempos)", ao mesmo tempo que um anexo manda seguir a v2 → reescritos inteiros.

## Saídas
- [[diagnostico-roteiros-2026-12-15]] — T1 (relatório)
- [[medir_roteiros.py]] — T1 (tempos reais da voz por episódio)
- [[prompt|agentes/enredo/prompt.md]] e [[memoria|agentes/enredo/memoria.md]] — T2
- [[prompt|agentes/qualidade/prompt.md]] e [[memoria|agentes/qualidade/memoria.md]] — T2
- [[regua-roteiro]], [[skills]], [[COMO-USAR]], [[biblia-do-canal]] §2 — T2 (alinhados)
- [[checar_roteiro.py]] (avisos novos), [[quadro.py]] (portão `Roteiro aprovado`, trava no Windows), [[referencias.py]] (views/média/legenda via yt-dlp) — T2
- [[CLAUDE]] (reescrito), `.claude/agents/` (15), `.claude/commands/` (3), `.claude/skills/` (3), `.claude/settings.json`, [[README-WINDOWS]] — T3
- scripts sem caminho Linux: `quadro.py` (trava msvcrt + fuso fixo), `motor_ep.py`/`bloco3d.py` (fonte), `blender_cena.py`/`motor_ep.py` (aceita `blender -b --python ... --`), `montar_com_voz.py`/`previa.py` (barra no filtro ass + fontsdir), `juntar_voz.py` — T3
- `automacao/`: [[prompt-rodada]], `rodada.ps1`, `agendar.ps1`, [[LEIA]] — T4

## Log de revisão
| Task | Ciclo | Resultado | O que mudou |
|------|-------|-----------|-------------|
| T1 | 1 | ⚠️ | 2 afirmações não batiam com a medida ("Agora/Aí" 6/8 era 5/8; "mesmo número de palavras" era 110–121 × 109) |
| T1 | 2 | ✅ | corrigidas; tabela medida, 8 EPs linha a linha, princípios citados (CP §, GC etapa) |
| T3 | 1 | ⚠️ | `blender_cena.py` chamaria `blender.exe` como Python ao rodar dentro do Blender; e `motor_ep.py` não aceitava `--` |
| T3 | 2 | ✅ | python do PATH quando o executável é o Blender; `parse_args` após `--`; 15 agentes, 3 comandos, settings JSON válido; scripts compilam |
| T4 | 1 | ⚠️ | `--max-turns` não aparece no `claude --help` desta versão; prompt como argumento quebraria aspas no PowerShell 5.1 |
| T4 | 2 | ✅ | flag tirada (limite de 4 h fica no Agendador); prompt via stdin em UTF-8; `.ps1` com BOM; ElevenLabs e Posty em `--disallowedTools` |
| T2 | 1 | ✅ | prompts reescritos; grep das regras antigas vazio; portão testado em cópia do quadro (recusa EP02, aceita EP10) |

## Revisão final
| Critério | Status | Evidência |
|----------|--------|-----------|

## Bloqueios
- (nenhum ainda)
