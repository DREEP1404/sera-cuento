$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
$pythonLocal = Join-Path $PSScriptRoot '.venv/Scripts/python.exe'
if (-not (Test-Path -LiteralPath $pythonLocal)) {
    Write-Host 'Primero crea el entorno: python -m venv .venv'
    Write-Host 'Después instala las dependencias: .\.venv\Scripts\python.exe -m pip install -r requirements.txt'
    exit 1
}
& $pythonLocal -m sera_cuento
