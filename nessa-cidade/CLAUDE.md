# Nessa Cidade — projeto no Cursor + Claude Code

Canal de vídeos curtos verticais (YouTube Shorts, Reels, TikTok) feito por uma orquestra de agentes. Projeto de teste, não monetiza. Responda em português do Brasil, direto e com entregas prontas.

## Regras duras
- Não gastar créditos do ElevenLabs sem a Lulu pedir na conversa (≈ 1 crédito por caractere do texto com tags; medido em EP02–EP09).
- Não postar nem agendar em rede social. O pacote pronto fica em `episodios/EPxx/final/` e a Lulu posta.
- Nunca inventar views, média de perfil, falas de referência, transcrição ou número. Faltou: `[FALTA: ...]`.
- Número e contagem sempre em código. O Quadro só muda por `python scripts/quadro.py`.

## Comandos
- `/novo-episodio [ideia]` — referências reais → 3 remixes → 5 ganchos → roteiro FALA | NA TELA → portão da Qualidade. Não gasta crédito.
- `/revisar-roteiro EPxx|arquivo` — em que fala o espectador rolaria e os 3 problemas mais graves.
- `/montar-episodio EPxx` — Visual → Áudio → (pergunta antes da voz) → Cenas → Edição → revisão. Para antes de Aprovado.

## Onde está cada coisa
- `biblia/biblia-do-canal.md` — fatos do canal (fórmula, EP1, público, pesquisa). Leia primeiro.
- `agentes/<papel>/prompt.md` e `memoria.md` — os 15 agentes; `agentes/regua-roteiro.md` (régua v2), `agentes/regras-comuns.md`, `agentes/skills.md`.
- `.claude/agents/` — um subagente por papel; cada um lê o próprio `prompt.md` e `memoria.md`. Subagente não chama subagente: quem dispara é a sessão principal (Orquestrador).
- `.claude/skills/` — `gestor-de-conteudo` (método), `content-principles` (psicologia, aplicada em silêncio), `roteiro-nessa-cidade` (o que é do canal). Cópias com crédito também em `skills-externas/`.
- `.claude/commands/` — os 3 comandos acima. `.claude/settings.json` — permissões (Posty bloqueado, ElevenLabs pede confirmação).
- `scripts/` — `quadro.py` (estado e travas), `checar_roteiro.py` (régua em código), `medir_roteiros.py` (tempos reais da voz), `referencias.py` (views, média do perfil e legenda via yt-dlp), `motor_ep.py` + `blender_cena.py` (cenas no Blender), `montar_com_voz.py` (montagem e 3 versões).
- `episodios/EP02..EP09/` — roteiros, cenas (`cena_EPxx.py`), tempos da voz, legendas. Vídeos, áudios e Blender ficaram fora do zip.
- `automacao/` — rodada diária com `claude -p` no Agendador de Tarefas do Windows (`LEIA.md`). Não publica.
- `relatorios/diagnostico-roteiros-2026-12-15.md` — por que EP02–EP09 estão fracos, linha a linha.
- `testes/roteiro-v2/` — roteiros escritos pelo sistema novo e a comparação com os antigos.
- `README-WINDOWS.md` — instalar Python 3, ffmpeg, Blender, Claude Code; rodar no Windows.

## Fluxo do Quadro
Ideia → Enredo pronto → **Roteiro aprovado** (portão da Qualidade, roda o checador) → Visual pronto → Áudio pronto → Cenas prontas → Edição pronta → Para revisão → Aprovado (Qualidade + YouTuber + Lulu nos 5 primeiros) → Agendado → Postado.

## Estado (16/12/2026)
- EP02 a EP09 prontos com voz, em versões YouTube/Instagram/TikTok, no status "Para revisão". Nada postado. Os 8 reprovam na régua v2; o diagnóstico recomenda não postar EP04, EP05 e EP09 como estão e refazer primeiro EP06, EP08 e EP02.
- Voz: ElevenLabs, "Fabio Oliveira - Deep Portuguese", voice_id `Dps47AVoFamqqkDShRDS`, modelo `eleven_v3`. Restavam ~1.056 créditos em 15/12 (conta grátis: título do post cita elevenlabs.io).
- Enredo e Qualidade reescritos (v2) sobre `gestor-de-conteudo` + `content-principles`.

## Próximos passos
1. ~~Diagnóstico dos roteiros~~ — feito (`relatorios/diagnostico-roteiros-2026-12-15.md`).
2. ~~Reescrever Enredo e Qualidade~~ — feito.
3. ~~Projeto para Cursor + Claude Code~~ — feito (`.claude/`, `README-WINDOWS.md`).
4. ~~Automação da fila~~ — feita (`automacao/`); armar o agendamento só com o ok da Lulu (decisão D11).
5. ~~Teste: roteiro novo × antigo~~ — feito (`testes/roteiro-v2/`).
6. Lulu: assistir ao teste, decidir se refaz EP06/EP08/EP02 pelo método novo (gasta voz) e se arma a rotina.
7. Testar no PC: `motor_ep.py` via `blender -b --python ... --` (não deu para testar na nuvem) e `referencias.py` com links do TikTok/Instagram.
