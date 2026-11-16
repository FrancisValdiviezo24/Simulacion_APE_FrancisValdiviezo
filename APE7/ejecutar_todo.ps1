$ErrorActionPreference = 'Stop'
& "$PSScriptRoot/java/ejecutar.ps1"
Push-Location "$PSScriptRoot/python"
try {
    python main.py
    if ($LASTEXITCODE -ne 0) { throw 'Error al ejecutar Python.' }
    python comparar.py
    if ($LASTEXITCODE -ne 0) { throw 'Error al comparar los resultados.' }
} finally { Pop-Location }
