# Orquestra dos Canais — projeto no Cursor + Claude Code

Uma orquestra de agentes produz os **4 canais** de vídeo da Lulu. Cada comando diz o canal; o que muda de canal para canal está em `canais/<slug>/canal.json`. Várias sessões do Claude podem rodar ao mesmo tempo nesta pasta (`PARALELO.md`). Projeto de teste, não monetiza. Responda em português do Brasil, direto e com entregas prontas.

## Os canais
| id | Canal | Situação | Onde |
|---|---|---|---|
| c1 | Biografias (YouTube; fatos com fonte, voz central) | rascunho: formato, régua e voz `[FALTA]`; imagem 3D low poly como todos | `canais/canal-1-biografias/` |
| c2 | Terra Roxa: casa, governança do Luigi; Ribeirão nunca pelo nome, só de modo indireto (vertical até 60 s, 3D low poly como os outros; voz a Lulu grava no ElevenLabs e manda o MP3; a Michele revisa o roteiro) | ativo (YouTube, Instagram e TikTok) | `canais/canal-2-a-definir/` (a pasta manteve o nome antigo) |
| c3 | Nessa Cidade (Shorts/Reels/TikTok, "Nessa cidade, [regra absurda]") | ativo | `canais/canal-3-nessa-cidade/canal.json` → pastas de sempre (`biblia/`, `episodios/`, `quadro/`, `agentes/<papel>/memoria.md`) |
| c4 | RPG de progressão (YouTube; bíblia da série) | rascunho | `canais/canal-4-rpg-progressao/` |

`python scripts/canal.py listar` · `validar` (o que falta) · `caminhos <canal> --papel <papel>` (o que cada agente lê e escreve).
Apelidos aceitos: `c1`/`1`/`biografias`, `c2`/`2`/`casa`/`terra-roxa`/`governanca`/`ribeirao`, `c3`/`3`/`nessa`, `c4`/`4`/`rpg`.

## Regras duras
- Todo canal é feito no mesmo 3D low poly (motor Blender do projeto). O que muda de canal para canal é o roteiro, não o jeito de fazer o conteúdo (Lulu, 16/12/2026).
- Vídeo fluido e revisado inteiro: render sempre a 30 quadros por segundo de verdade (nunca 15 dobrado), `scripts/qa_cenas.py` PASSA antes do render, `scripts/qa_video.py` PASSA depois, e a Qualidade olha TODAS as folhas de `EPxx/qa/` (régua alta, extrema; Lulu, 16/12/2026).
- Não gastar crédito de voz (ElevenLabs) sem a Lulu pedir na conversa. A conta é uma só para os 4 canais (≈ 1 crédito por caractere, medido no Canal 3).
- Não postar nem agendar em rede social. O pacote pronto fica em `<episodios do canal>/EPxx/final/` e a Lulu posta.
- Nunca inventar views, média de perfil, falas de referência, transcrição, fato, data, nível, poder ou número. Faltou: `[FALTA: ...]`. Isso vale também para dado de canal: o que não está no `canal.json` nem na bíblia, pergunte.
- Número e contagem sempre em código. O Quadro só muda por `python scripts/quadro.py --canal <canal> ...`.
- Sem canal no pedido: os comandos e os subagentes perguntam; não adivinham.

## Comandos (1º argumento = canal)
- `/novo-episodio <canal> [ideia]` — referências reais → 3 remixes → 5 ganchos → roteiro FALA | NA TELA → portão da Qualidade. Não gasta crédito.
- `/revisar-roteiro <canal> EPxx|arquivo` — em que fala o espectador rolaria e os 3 problemas mais graves.
- `/montar-episodio <canal> EPxx` — reserva o episódio, Visual → Áudio → (pergunta antes da voz) → Cenas → Edição → revisão. Para antes de Aprovado. Canal sem motor/voz definidos: para e lista o que falta.
- `/canais` — os 4 canais, faltas, fila e reservas (quem está em qual episódio agora).

## Onde está cada coisa
- `canais/<slug>/` — `canal.json` (caminhos, régua do roteiro, voz, produção, buscas de referência), `biblia.md`, `mural.md` (fatos compartilhados do canal), `memoria/<papel>.md`, `agentes/<papel>.md` (regra de um papel só naquele canal), `episodios/`, `quadro.json`; no c4 também `serie.json`.
- `biblia/biblia-do-canal.md` — bíblia do Canal 3.
- `agentes/<papel>/prompt.md` — os 15 papéis (escritos no Canal 3; o aviso "Multicanal" no topo diz como valem nos outros); `agentes/regras-comuns.md` (seção "Canal"), `agentes/regua-roteiro.md` (régua v2 do Canal 3), `agentes/skills.md`.
- `.claude/agents/` — um subagente por papel; recebe `canal:` (e `sessao:`) no pedido e lê os caminhos do canal. Subagente não chama subagente: quem dispara é a sessão principal.
- `.claude/skills/` — `gestor-de-conteudo` (método), `content-principles` (psicologia, em silêncio), `roteiro-por-canal` (qualquer canal), `roteiro-nessa-cidade` (só c3).
- `.claude/commands/` — os 4 comandos acima. `.claude/settings.json` — permissões (Posty bloqueado, ElevenLabs pede confirmação).
- `scripts/` — `canal.py` (registro dos canais, mural), `quadro.py` (estado, travas, reservas), `checar_roteiro.py` (régua do canal em código, fatos com fonte, continuidade), `medir_roteiros.py`, `referencias.py` (views, média do perfil e legenda via yt-dlp); motor 3D low poly de **todos os canais**: `motor_ep.py --canal <canal>` + `blender_cena.py`; qualidade `qa_cenas.py` (todos os quadros em geometria, antes do render) e `qa_video.py` (vídeo quadro a quadro + folhas, depois); montagem `montar_com_voz.py` (Canal 3, voz ElevenLabs) e `montar_sem_voz.py --canal <canal> [--voz]` (texto na tela, legenda, trilha por código; com `--voz`, a voz que a Lulu mandou, medida antes por `tempos_voz.py`).
- `automacao/` — rodada diária por canal com `claude -p` no Agendador do Windows (`LEIA.md`). Não publica.
- `PARALELO.md` — várias sessões ao mesmo tempo no Cursor.
- `relatorios/`, `testes/roteiro-v2/` (método v2 no c3), `testes/multicanal/` (fixtures do checador por canal).
- `README-WINDOWS.md` — instalar Python 3, ffmpeg, Blender, Claude Code; rodar no Windows.

## Fluxo do Quadro (igual nos 4 canais)
Ideia → Enredo pronto → **Roteiro aprovado** (portão da Qualidade, roda o checador do canal) → Visual pronto → Áudio pronto → Cenas prontas → Edição pronta → Para revisão → Aprovado (Qualidade + YouTuber + Lulu nos 5 primeiros) → Agendado → Postado.
Antes de mexer num episódio, o agente reserva (`proximo`/`pegar`); outra sessão recebe "reservado por".

## Estado (16/12/2026)
- c3: EP02 a EP09 prontos com voz em "Para revisão", nada postado; os 8 reprovam na régua v2 (refazer primeiro EP06, EP08, EP02). EP11 "que calor" escrito como teste do método (referências PARCIAIS). Voz: ElevenLabs "Fabio Oliveira - Deep Portuguese" (`Dps47AVoFamqqkDShRDS`, `eleven_v3`); ~1.056 créditos em 15/12.
- c2 (Terra Roxa): EP01–EP05 com os roteiros do doc do Canal 2, em "Enredo pronto" e bloqueados: aguardando revisão da Michele. Formato: **3D low poly como todos os canais (só o roteiro muda)**. Ribeirão nunca pelo nome, só indireto (Lulu, 16/12). EP01 tem voz gravada pela Lulu no ElevenLabs (`episodios/EP01/audio/voz.mp3`, medida em `tempos_voz.json`), cenas 3D encaixadas na fala (`cenas/cena_EP01.py`, MARCAS) e o vídeo TESTE `teste/EP01_3d_com_voz.mp4` (`montar_sem_voz.py --canal c2 EP01 --voz`).
- c1, c4: só o registro. Do board "Orquestra dos Canais" (Miro) foram lidos só trechos; o resto está `[FALTA]` em cada `canal.json`.

## Próximos passos
1. Lulu: preencher o que falta dos canais 1 e 4 (`python scripts/canal.py validar`): formato e duração, régua, voz, motor de imagem; personagens iniciais da série do Canal 4.
2. Michele: revisar EP01–EP05 do c2 (registrar em `revisao` do `roteiro.json`); depois `quadro.py --canal c2 desbloquear`.
3. Lulu: assistir ao teste do c3, decidir se refaz EP06/EP08/EP02 pelo método novo (gasta voz) e quais rodadas agendar.
4. Testar no PC: `motor_ep.py` via `blender -b --python ... --`, `referencias.py` com TikTok/Instagram, `rodada.ps1 -Canal c3`, duas sessões em paralelo seguindo `PARALELO.md`.
