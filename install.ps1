param()
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
if (-not (Get-Command py -ErrorAction SilentlyContinue)) {
  throw "Python Launcher (py) not found. Install Python 3.11+ first."
}
py -3 -c "import sys; assert sys.version_info >= (3,11), 'Python 3.11+ required'"
py -3 -m venv .venv
& .\.venv\Scripts\python.exe -m pip install --upgrade pip
& .\.venv\Scripts\python.exe -m pip install -r requirements.txt
Write-Host "Installation complete. Run .\run.ps1" -ForegroundColor Green
