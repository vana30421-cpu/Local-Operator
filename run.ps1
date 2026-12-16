param()
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
$python = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"
if (-not (Test-Path $python)) { throw "Environment missing. Run .\install.ps1 first." }
& $python main.py
if ($LASTEXITCODE -ne 0) { throw "Local Operator exited with code $LASTEXITCODE" }
