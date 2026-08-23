# run.ps1 - activa el venv y ejecuta run.py
$venv = Join-Path $PSScriptRoot '.venv\Scripts\Activate.ps1'
if (Test-Path $venv) { & $venv } else { Write-Error "No se encontró .venv\Scripts\Activate.ps1" ; exit 1 }
python "$PSScriptRoot\run.py"
