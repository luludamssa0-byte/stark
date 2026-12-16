# Orquestra dos Canais no Windows (Cursor + Claude Code)

A pasta continua se chamando `nessa-cidade`, mas serve aos 4 canais (ver `CLAUDE.md`).

Tudo grátis, menos a voz do ElevenLabs (que você já usa). Os comandos abaixo são para o **PowerShell**. Cada bloco é um comando; rode um de cada vez.

## 1. Instalar os programas (uma vez)

Python 3, ffmpeg, Blender e Git pelo `winget` (já vem no Windows 10/11):

```bash
winget install -e --id Python.Python.3.11
```

```bash
winget install -e --id Gyan.FFmpeg
```

```bash
winget install -e --id BlenderFoundation.Blender
```

```bash
winget install -e --id Git.Git
```

Feche e abra o PowerShell de novo (para o PATH atualizar) e confira:

```bash
python --version
```

```bash
ffmpeg -version
```

Claude Code (instalador oficial):

```bash
irm https://claude.ai/install.ps1 | iex
```

```bash
claude --version
```

Cursor: baixe em cursor.com e instale a extensão **Claude Code** dentro dele (aba Extensões). Se preferir, use só o terminal: o `claude` funciona igual.

## 2. Preparar a pasta (uma vez)

Descompacte `nessa-cidade` onde quiser, por exemplo `C:\canais\nessa-cidade`, e entre nela:

```bash
cd C:\canais\nessa-cidade
```

Bibliotecas Python do projeto:

```bash
python -m pip install -U numpy pillow yt-dlp tzdata
```

**Fonte da legenda (Inter, grátis):** baixe o zip da última versão em github.com/rsms/inter (Releases), e copie `Inter-ExtraBold.otf` e `InterDisplay-Bold.otf` para `ferramentas\fontes\` dentro do projeto. Os scripts procuram a fonte ali primeiro (ou na variável `NESSA_FONTE`).

**Blender pelos scripts.** O `motor_ep.py` precisa do Blender. Dois jeitos:

- Jeito A, mais simples (usa o Blender instalado pelo winget). Rode de dentro da pasta do projeto; o `--` separa os argumentos do Blender dos do script:

```bash
blender -b --python scripts/motor_ep.py -- EP02 --amostras 8 --fps 15
```

  Se o `blender` não for achado, use o caminho completo, algo como `"C:\Program Files\Blender Foundation\Blender 4.x\blender.exe"` (confira a versão instalada).

- Jeito B, o mesmo da nuvem (Blender como módulo Python `bpy`): o pacote `bpy` do PyPI só instala numa versão específica do Python. Veja qual em pypi.org/project/bpy, crie um ambiente com ela e rode o script com esse Python.

Os scripts `.sh` (`fila_render.sh`, `refazer_cenas.sh`, `vigia_previas.sh`) são da nuvem Linux; no Windows rode o `motor_ep.py` direto, um episódio por vez.

## 3. Usar no dia a dia

Abra a pasta no Cursor (Arquivo → Abrir pasta) e abra o Claude Code. Ele lê o `CLAUDE.md` sozinho. Todo comando começa pelo canal (`c1`, `c2`, `c3`, `c4` ou apelido: `biografias`, `nessa`, `rpg`):

| Comando | O que faz | Gasta crédito? |
|---|---|---|
| `/novo-episodio c3` ou `/novo-episodio c3 Nessa cidade, ...` | busca referências reais, faz 3 remixes, 5 ganchos e o roteiro FALA \| NA TELA; passa pela Qualidade | não |
| `/revisar-roteiro c3 EP06` ou `/revisar-roteiro c1 caminho/roteiro.json` | diz em que fala o espectador rolaria e os 3 problemas mais graves | não |
| `/montar-episodio c3 EP11` | reserva o episódio; Visual → Áudio → (para e pergunta antes da voz) → Cenas → Edição → revisão | só se você disser "sim" na hora da voz |

| `/canais` | os 4 canais, o que falta em cada um, fila e quem está em qual episódio | não |

Os 15 papéis estão em `.claude/agents/` (um subagente por agente; cada um recebe o canal e lê o próprio `agentes/<papel>/prompt.md`, a memória e a bíblia daquele canal). As skills ficam em `.claude/skills/`.

**Vários agentes ao mesmo tempo:** abra um terminal por sessão no Cursor e rode `claude -n <nome>` em cada um (por exemplo, uma sessão por canal). As sessões dividem a mesma pasta e não se atropelam: o Quadro é travado e cada episódio é reservado por quem está nele. Passo a passo em `PARALELO.md`.

Conferências manuais, se quiser:

```bash
python scripts/quadro.py fila
```

```bash
python scripts/checar_roteiro.py episodios/EP0*/roteiro.json
```

```bash
python scripts/medir_roteiros.py
```


## Vídeo teste de um roteiro (grátis)

Para ver como fica um roteiro antes de filmar ou renderizar: voz grátis (Kokoro), texto na tela e legenda, com um quadro de "cena para filmar" no lugar de cada cena. Não gasta crédito e não posta.

Uma vez só, no terminal do Cursor (PowerShell), instale a voz e a conferência grátis (~850 MB):

```powershell
pip install kokoro-onnx sherpa-onnx soundfile pillow numpy
$K = "$HOME\kit-livre\modelos"; New-Item -ItemType Directory -Force $K | Out-Null; Set-Location $K
curl.exe -L -o kokoro-v1.0.fp16.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.fp16.onnx
curl.exe -L -o voices-v1.0.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
curl.exe -L -o parakeet.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8.tar.bz2
tar -xjf parakeet.tar.bz2; Remove-Item parakeet.tar.bz2
```

Depois, da pasta do projeto:

```powershell
python scripts/video_teste.py --canal c2 EP01 --voz alex
```

Sai em `canais/canal-2-a-definir/episodios/EP01/teste/` (`video_teste.mp4` e `relatorio.md`, com o tempo de cada fala e a conferência da voz). Vozes: `alex`, `dora`, `santa`.

## 4. O que o projeto nunca faz sozinho

- Postar ou agendar em rede social. O pacote pronto fica em `episodios\EPxx\final\` e você posta.
- Gastar crédito do ElevenLabs. O `/montar-episodio` para e pergunta; na automação (`automacao\`) o ElevenLabs fica bloqueado.
- Aprovar episódio por você. Nos 5 primeiros postados, o Quadro exige o seu OK: `python scripts/quadro.py revisar EPxx --agente lulu --ok`.

## 5. Automação diária

Ver `automacao\LEIA.md`: uma rodada por dia com `claude -p`, agendada no Agendador de Tarefas do Windows, que anda a fila até "Para revisão" e nunca publica.

## Problemas comuns

| Sintoma | Causa e saída |
|---|---|
| `python` abre a Microsoft Store | Desligue os "aliases de execução de aplicativo" do Python em Configurações → Aplicativos → Configurações avançadas, ou use `py` no lugar de `python`. |
| `ZoneInfoNotFoundError` | `python -m pip install tzdata` (o `quadro.py` também cai para UTC−3 sozinho). |
| legenda sai com outra fonte | a Inter não está em `ferramentas\fontes\`. |
| `yt-dlp` não acha views | o site mudou; atualize: `python -m pip install -U yt-dlp`. |
| "Sign in to confirm you’re not a bot" | muitas consultas seguidas: espere um pouco ou use `--cookies-from-browser edge` (ou chrome) no `referencias.py`. |
