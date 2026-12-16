# Agenda a rodada diária no Agendador de Tarefas do Windows (só para o seu usuário, sem admin).
# Uso:      powershell -ExecutionPolicy Bypass -File automacao\agendar.ps1            (todo dia às 08:00)
#           powershell -ExecutionPolicy Bypass -File automacao\agendar.ps1 -Hora 19:30
# Remover:  Unregister-ScheduledTask -TaskName "NessaCidade-Rodada" -Confirm:$false
param([string]$Hora = "08:00")
$Raiz = Split-Path -Parent $PSScriptRoot
$Script = Join-Path $PSScriptRoot "rodada.ps1"
$Acao = New-ScheduledTaskAction -Execute "powershell.exe" `
          -Argument "-NoProfile -ExecutionPolicy Bypass -File `"$Script`"" -WorkingDirectory $Raiz
$Gatilho = New-ScheduledTaskTrigger -Daily -At $Hora
$Config = New-ScheduledTaskSettingsSet -StartWhenAvailable -DontStopIfGoingOnBatteries -AllowStartIfOnBatteries `
            -ExecutionTimeLimit (New-TimeSpan -Hours 4) -MultipleInstances IgnoreNew
Register-ScheduledTask -TaskName "NessaCidade-Rodada" -Action $Acao -Trigger $Gatilho -Settings $Config `
  -Description "Rodada diária da orquestra Nessa Cidade (claude -p). Não publica." -Force | Out-Null
Write-Host "Agendado: todo dia às $Hora. Teste agora com: Start-ScheduledTask -TaskName NessaCidade-Rodada"
