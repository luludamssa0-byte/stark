# Agenda a rodada diária de UM canal no Agendador de Tarefas do Windows (só para o seu usuário, sem admin).
# Uso:      powershell -ExecutionPolicy Bypass -File automacao\agendar.ps1 -Canal c3              (todo dia às 08:00)
#           powershell -ExecutionPolicy Bypass -File automacao\agendar.ps1 -Canal c1 -Hora 09:30
# Um canal por tarefa; dê horários diferentes para não disputar a máquina (render e yt-dlp pesam).
# Remover:  Unregister-ScheduledTask -TaskName "Orquestra-Rodada-c3" -Confirm:$false
param([string]$Canal = "c3", [string]$Hora = "08:00")
$Raiz = Split-Path -Parent $PSScriptRoot
Set-Location $Raiz
$Id = (& python scripts/canal.py resolver $Canal 2>&1 | Out-String).Trim()
if ($LASTEXITCODE -ne 0) { Write-Host "Canal inválido: $Canal`n$Id"; exit 1 }
$Script = Join-Path $PSScriptRoot "rodada.ps1"
$Acao = New-ScheduledTaskAction -Execute "powershell.exe" `
          -Argument "-NoProfile -ExecutionPolicy Bypass -File `"$Script`" -Canal $Id" -WorkingDirectory $Raiz
$Gatilho = New-ScheduledTaskTrigger -Daily -At $Hora
$Config = New-ScheduledTaskSettingsSet -StartWhenAvailable -DontStopIfGoingOnBatteries -AllowStartIfOnBatteries `
            -ExecutionTimeLimit (New-TimeSpan -Hours 4) -MultipleInstances IgnoreNew
Register-ScheduledTask -TaskName "Orquestra-Rodada-$Id" -Action $Acao -Trigger $Gatilho -Settings $Config `
  -Description "Rodada diária do canal $Id da orquestra (claude -p). Não publica." -Force | Out-Null
Write-Host "Agendado: canal $Id todo dia às $Hora. Teste agora com: Start-ScheduledTask -TaskName Orquestra-Rodada-$Id"
