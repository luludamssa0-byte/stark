---
description: Leva um episódio de Roteiro aprovado até Para revisão (Visual → Áudio → Cenas → Edição), parando antes de gastar crédito do ElevenLabs para pedir confirmação. Nunca posta.
argument-hint: "EPxx"
---

Episódio: $ARGUMENTS

1. `python scripts/quadro.py mostrar $ARGUMENTS`. Se não estiver em `Roteiro aprovado` ou depois, pare e diga o status (roteiro novo passa antes por `/revisar-roteiro`).
2. Confira o ambiente: `python --version`, `ffmpeg -version`, e o Blender (`python -c "import bpy"` com o `PYTHONPATH` do README-WINDOWS, ou `blender --version`). Faltou algo: diga o que instalar (README-WINDOWS.md) e pare.
3. Chame os subagentes, um por vez, cada um só se o episódio estiver no status dele:
   a. **visual** (Roteiro aprovado → Visual pronto);
   b. **audio** (Visual pronto → prepara `audio/prompt_v3.txt`).
4. **Pare e pergunte ao usuário antes da voz.** Mostre: caracteres do `prompt_v3.txt` contados em código (≈ 1 crédito por caractere), créditos restantes (se o conector do ElevenLabs estiver ligado, `account_get_usage`), voz `Fabio Oliveira - Deep Portuguese` (`Dps47AVoFamqqkDShRDS`), modelo `eleven_v3`. Só gere a voz com um "sim" explícito do usuário nesta conversa, e uma vez só (nunca repita a geração para tentar de novo). Salve o MP3 em `episodios/EPxx/audio/` e os tempos por palavra em `audio/voz_elevenlabs.json`.
   Sem "sim": registre no Quadro (`recado`) que o episódio espera a voz e pare.
5. Com a voz: chame **cenas** (render; avise que leva ~1 h) e depois **edicao** (`python scripts/montar_com_voz.py EPxx --mp3 ...`, 3 versões em `episodios/EPxx/final/`).
6. Rode `python scripts/medir_roteiros.py $ARGUMENTS` e mostre gancho real, fim da 2ª fala e duração.
7. Chame **orquestrador** para mover `Edição pronta → Para revisão`, depois **qualidade** (Portão 2) e **youtuber**.
8. Pare aí. Aprovado precisa do OK da Lulu na fase de confiança: diga onde estão os 3 arquivos para ela assistir. Não agende e não poste nada.
