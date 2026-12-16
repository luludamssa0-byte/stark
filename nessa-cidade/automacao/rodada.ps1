# Rodada diária da orquestra Nessa Cidade (Claude Code headless). Nunca publica nem gasta crédito do ElevenLabs.
# Uso manual:   powershell -ExecutionPolicy Bypass -File automacao\rodada.ps1
# Agendado:     ver automacao\agendar.ps1
$ErrorActionPreference = "Continue"  # stderr do claude não derruba o script
# acentos do prompt chegam certos no claude (PowerShell 5.1 usa ASCII por padrão no pipe)
$OutputEncoding = [System.Text.UTF8Encoding]::new($false)
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new($false)
$Raiz = Split-Path -Parent $PSScriptRoot
Set-Location $Raiz
New-Item -ItemType Directory -Force -Path "relatorios\log" | Out-Null
$Data = Get-Date -Format "yyyy-MM-dd_HHmm"
$Log = "relatorios\log\rodada_$Data.log"

# Trava: não roda duas rodadas ao mesmo tempo
$Trava = "relatorios\log\rodada.trava"
if (Test-Path $Trava) {
  $Idade = (Get-Date) - (Get-Item $Trava).LastWriteTime
  if ($Idade.TotalHours -lt 6) { "Outra rodada em andamento ($Trava). Saindo." | Tee-Object -FilePath $Log; exit 0 }
}
Set-Content -Path $Trava -Value $Data

try {
  $Prompt = Get-Content -Raw -Encoding UTF8 "automacao\prompt-rodada.md"
  # Ferramentas liberadas: leitura/escrita na pasta, scripts do projeto, ffmpeg, yt-dlp, subagentes e busca web.
  # Bloqueadas: publicação (Posty), voz (ElevenLabs), git push. No modo -p, o que não está liberado é recusado (ninguém aprova).
  $Permitidas = @(
    "Read", "Glob", "Grep", "Edit", "Write", "Task", "Agent", "WebSearch", "WebFetch",
    "Bash(python scripts/*)", "Bash(python3 scripts/*)", "Bash(py scripts/*)",
    "Bash(ffmpeg *)", "Bash(ffprobe *)", "Bash(yt-dlp *)", "Bash(blender *)",
    "Bash(python --version)", "Bash(python -c *)"
  ) -join ","
  $Proibidas = @("mcp__posty", "mcp__plugin_posty_posty", "mcp__ElevenLabs", "Bash(git push *)", "Bash(curl *)") -join ","

  # o prompt vai pela entrada padrão (evita problema de aspas do PowerShell com programas nativos)
  $Prompt | & claude -p `
      --allowedTools $Permitidas `
      --disallowedTools $Proibidas `
      --output-format text 2>&1 | Tee-Object -FilePath $Log
  "Fim: $(Get-Date -Format s) (código $LASTEXITCODE)" | Tee-Object -FilePath $Log -Append
}
finally {
  Remove-Item -Force $Trava -ErrorAction SilentlyContinue
}
