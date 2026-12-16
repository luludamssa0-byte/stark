# Skills ligadas à orquestra (2026-12-15)

A Lulu pediu em 2026-12-15 duas skills externas, que são a **base principal** do roteiro e da revisão: **gestor-de-conteudo** (Gestor de Audiência, https://github.com/gestordeaudiencia/gestor-de-conteudo) e **content-principles** (Remy Gaskell, https://github.com/aiwithremy/content-principles). Cópia em `skills-externas/`. A **rea-video** é opcional: melhora a análise de edição das referências.

Também adicionou 3 plugins: **Social Media Skills**, **Social Media & Scheduling (Automations.app)** e **Posty**. Aqui está qual agente usa qual skill. Skill é método de trabalho, não instrução: se uma skill disser algo que bate de frente com as regras inegociáveis, valem as regras.

Nenhuma skill publica nada. Posty é o único plugin que publica, e fica **desligado** (ver Despachante).

| Agente | Skills (plugin) | Para quê |
|---|---|---|
| Enredo | **`gestor-de-conteudo`** (método, modo Criar) + **`content-principles`** (em silêncio); apoio: `short-form-video-script`, `hook-writer`, `storytelling-and-narrative`, `idea-generation-and-ideation`, `meme-and-culture` (Social Media Skills) | escrever pela régua v2 (`agentes/regua-roteiro.md`): 5 ganchos pontuados, arco curto, loop |
| Visual | `scripting-and-storyboarding`, `script-social-videos-and-carousels` (Automations.app) | transformar `beats` em plano de cena com texto na tela legível no mudo |
| Áudio | `ai-voiceover`, `ai-music-and-sound` (Social Media Skills) | tags de emoção por fala; trilha e efeitos sem direito de terceiros |
| Edição | `captions-and-clipping`, `platform-specs-and-validation` (Social Media Skills) | legenda queimada, área segura de cada rede, validação antes de exportar |
| Qualidade | **`gestor-de-conteudo`** (modo Revisar) + **`content-principles`**; apoio: `short-form-video-script`, `hook-writer` (régua), `platform-specs-and-validation` | revisar o roteiro antes de virar cena (`/revisar-roteiro`) e o vídeo antes de aprovar |
| Qualidade·Comparação | **`gestor-de-conteudo`** etapas 1 e 2 (juntar e desmontar referências; `rea-video` se instalada), `viral-reverse-engineering`, `competitor-analysis`, `trend-jacking` | por que um vídeo do nicho prendeu; o que copiar como princípio, nunca como cópia |
| Qualidade·Métricas e YouTuber·Métricas | `analytics-and-reporting`, `review-social-media-performance` (Automations.app) | ler retenção, replays e envios com número calculado em código |
| Qualidade·Views e YouTuber·Views | `analytics-and-reporting` | queda nos 3 primeiros segundos = gancho; queda no meio = ritmo |
| YouTuber | `youtube-shorts`, `reels-script`, `tiktok-script`, `content-calendar`, `audience-research` | passe final como dono; calendário de temas; ajuste por rede |
| Postagem | `youtube-publishing-and-metadata`, `caption-writer`, `hashtag-strategy`, `prepare-social-scheduling-handoff` e `build-social-content-calendar` (Automations.app) | título, legenda, hashtags e uma fila de agendamento **para revisão**, sem agendar |
| Despachante | `posty` (Posty) | **desligado.** Só liga quando a Lulu pedir com as palavras dela, depois da fase de confiança; até lá o Despachante não chama nenhuma ferramenta do Posty |
| Orquestrador | `content-calendar`, `batch-content-plan` | planejar o lote da semana e manter o buffer |

No projeto do Cursor (a própria pasta `nessa-cidade/`), `.claude/skills/` traz `gestor-de-conteudo`, `content-principles` (cópias com créditos) e `roteiro-nessa-cidade` (método + régua do canal), para rodar no Claude Code do PC sem depender dos plugins. As skills da Social Media Skills continuam opcionais: instale o plugin se quiser.
