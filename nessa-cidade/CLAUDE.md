# Nessa Cidade — continuação no Claude Code

Canal de vídeos curtos verticais (YouTube Shorts, Reels, TikTok) feito por uma orquestra de agentes. Projeto de teste, não monetiza. Responda em português do Brasil, direto e com entregas prontas.

## O que tem nesta pasta
- `biblia/biblia-do-canal.md` — regras do canal (tom, personagens, formato). Leia primeiro.
- `agentes/` — prompt e memória de cada agente: orquestrador, enredo, cenas, visual, audio, edicao, qualidade*, youtuber*, postagem, despachante; regras em `regras-comuns.md`.
- `scripts/` — Python/shell: `motor_ep.py`, `blender_cena.py`, `montar_com_voz.py`, `juntar_voz.py`, `legenda_quadro.py`, etc.
- `episodios/EP02..EP09/` — `roteiro.json`, `cenas/cena_EPxx.py` (cena no Blender), `audio/voz_elevenlabs.json` (falas com tempo por palavra), legendas `.ass`.
- `skills-externas/` — skills `gestor-de-conteudo` e `content-principles`. Copie as duas pastas para `%USERPROFILE%\.claude\skills\`.

Vídeos, áudios e o Blender ficaram fora do zip (2,3 GB). Os 8 finais com voz já foram entregues no app.

## Estado (15/12/2026)
- EP02 a EP09 prontos com voz, em versões YouTube/Instagram/TikTok. Nada postado.
- Voz: ElevenLabs, "Fabio Oliveira - Deep Portuguese", voice_id `Dps47AVoFamqqkDShRDS`, modelo `eleven_v3`. Restam ~1.056 créditos (conta grátis: título do post precisa citar elevenlabs.io).
- O dono acha os ROTEIROS fracos. Esse é o problema principal.

## Próximos passos (o que estava em andamento)
1. Diagnosticar por que os roteiros de EP02–EP09 estão fracos (gancho, ritmo, laços de curiosidade, final, especificidade), usando as skills `content-principles` e `gestor-de-conteudo` como régua. Dar exemplos linha a linha.
2. Reescrever o agente de enredo/roteiro e o de qualidade com base nessas duas skills (método do gestor: referências virais reais primeiro, remix tópico × formato, roteiro FALA | NA TELA; psicologia do content-principles aplicada em silêncio). Nunca inventar views, falas de referência ou números.
3. Montar o projeto para Cursor + Claude Code: `CLAUDE.md`, `.claude/agents/` (um subagente por papel), `.claude/skills/`, `.claude/commands/` (`/novo-episodio`, `/revisar-roteiro`, `/montar-episodio`), README de como rodar no Windows (instalar Python 3, ffmpeg, Blender).
4. Automação que gerencia a fila (ideia → roteiro → revisão → cenas → voz → montagem → qualidade → pronto para postar): Claude Code em modo headless (`claude -p`) agendado no Agendador de Tarefas do Windows, ou fluxo para o n8n local. Não publicar nada sem aprovação.
5. Teste: escrever um roteiro novo com o sistema e comparar com um antigo.

## Regras
- Não gastar créditos do ElevenLabs sem pedir.
- Não postar nem agendar em rede social sem aprovação.
- Plugins opcionais úteis: Social Media Skills (short-form-video-script, hook-writer, youtube-shorts), Posty (agendar posts).
