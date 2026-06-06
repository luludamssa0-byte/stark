# ============================================================================
#  JARVIS — Instalador para Windows
#  Uso: clique direito > "Executar com PowerShell"  (ou rode: ./install.ps1)
#  Faz: cria venv, instala dependências Python, instala Ollama + modelos,
#       configura o .env e registra o serviço para iniciar com o Windows.
# ============================================================================
$ErrorActionPreference = "Stop"
$Root = $PSScriptRoot
Write-Host "==> Instalando JARVIS em $Root" -ForegroundColor Cyan

# 1) Python ------------------------------------------------------------------
function Test-Cmd($name) { $null -ne (Get-Command $name -ErrorAction SilentlyContinue) }

if (-not (Test-Cmd python)) {
    Write-Host "Python não encontrado. Instale em https://www.python.org/downloads/ (marque 'Add to PATH')." -ForegroundColor Red
    exit 1
}

# 2) Ambiente virtual + dependências -----------------------------------------
Write-Host "==> Criando ambiente virtual (.venv)" -ForegroundColor Cyan
python -m venv "$Root\.venv"
$Py = "$Root\.venv\Scripts\python.exe"
& $Py -m pip install --upgrade pip
& $Py -m pip install -r "$Root\requirements.txt"

# 3) Ollama (cérebro local grátis) -------------------------------------------
if (-not (Test-Cmd ollama)) {
    Write-Host "==> Instalando Ollama..." -ForegroundColor Cyan
    try {
        winget install -e --id Ollama.Ollama --accept-source-agreements --accept-package-agreements
    } catch {
        Write-Host "Não consegui instalar via winget. Baixe manualmente em https://ollama.com/download" -ForegroundColor Yellow
    }
}

Write-Host "==> Baixando modelos (pode demorar)..." -ForegroundColor Cyan
try {
    ollama pull qwen2.5:7b
    ollama pull nomic-embed-text
} catch {
    Write-Host "Falha ao baixar modelos. Rode manualmente: ollama pull qwen2.5:7b" -ForegroundColor Yellow
}

# 4) .env --------------------------------------------------------------------
if (-not (Test-Path "$Root\.env")) {
    Copy-Item "$Root\.env.example" "$Root\.env"
    Write-Host "==> Criado .env — edite-o para configurar Gemini/Telegram/pastas." -ForegroundColor Green
}

# 5) Tarefa agendada: inicia o watchdog no logon (sem janela) ----------------
Write-Host "==> Registrando início automático com o Windows..." -ForegroundColor Cyan
$Pyw = "$Root\.venv\Scripts\pythonw.exe"
$Action  = New-ScheduledTaskAction -Execute $Pyw -Argument "-m jarvis.core.watchdog" -WorkingDirectory $Root
$Trigger = New-ScheduledTaskTrigger -AtLogOn
$Settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable
try {
    Register-ScheduledTask -TaskName "JARVIS" -Action $Action -Trigger $Trigger -Settings $Settings -Force | Out-Null
    Write-Host "==> Tarefa 'JARVIS' registrada (inicia no logon)." -ForegroundColor Green
} catch {
    Write-Host "Não consegui registrar a tarefa automaticamente: $_" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "==> Instalação concluída!" -ForegroundColor Green
Write-Host "Para iniciar agora:  & '$Py' -m jarvis.core.watchdog"
Write-Host "Painel/API:          http://127.0.0.1:8765/status"
Write-Host "CLI:                 & '$Py' -m jarvis.cli status"
