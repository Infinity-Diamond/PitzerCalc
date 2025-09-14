# Requires: PowerShell

$ErrorActionPreference = 'Stop'

Write-Host "[1/5] Creating virtual environment at .venv" -ForegroundColor Cyan
python -m venv .venv

$venvActivate = Join-Path (Resolve-Path ".").Path ".venv\Scripts\Activate.ps1"

Write-Host "[2/5] Activating virtual environment" -ForegroundColor Cyan
. $venvActivate

Write-Host "[3/5] Upgrading pip" -ForegroundColor Cyan
python -m pip install --upgrade pip

Write-Host "[4/5] Installing dependencies from requirements.txt" -ForegroundColor Cyan
python -m pip install -r requirements.txt

Write-Host "[5/5] Done" -ForegroundColor Green
Write-Host "To activate later: `n    . .\.venv\Scripts\Activate.ps1" -ForegroundColor Yellow
Write-Host "To run script: `n    python pitzercalculations.py" -ForegroundColor Yellow
