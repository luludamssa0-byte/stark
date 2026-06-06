<div align="center">
<img width="1200" height="475" alt="GHBanner" src="https://github.com/user-attachments/assets/0aa67016-6eaf-458a-adb2-6e31a0763ed6" />
</div>

# Run and deploy your AI Studio app

This contains everything you need to run your app locally.

View your app in AI Studio: https://ai.studio/apps/drive/1d8qr8SPh-Ayb9MbYX5qCNSY_iU_wVBPT

## 🧠 JARVIS (assistente autônomo)

Este repositório também contém o **JARVIS**, um assistente pessoal autônomo
local-first (pasta `jarvis/`). Ele roda em segundo plano no Windows, executa
tarefas, ajuda em projetos, roda automações e mantém um "segundo cérebro".

- Plano: [`docs/JARVIS_PLAN.md`](docs/JARVIS_PLAN.md)
- Arquitetura: [`docs/JARVIS_ARCHITECTURE.md`](docs/JARVIS_ARCHITECTURE.md)
- Como instalar/usar: [`jarvis/README.md`](jarvis/README.md)
- **Prompt-mestre para o Claude Code do terminal:** [`JARVIS_BUILD_PROMPT.md`](JARVIS_BUILD_PROMPT.md)

## Run Locally

**Prerequisites:**  Node.js


1. Install dependencies:
   `npm install`
2. Set the `GEMINI_API_KEY` in [.env.local](.env.local) to your Gemini API key
3. Run the app:
   `npm run dev`
