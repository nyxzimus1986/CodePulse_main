# CodePulse Monitor - PowerShell Launcher
Write-Host "Starting CodePulse Monitor..." -ForegroundColor Green
Write-Host ""

# Change to script directory
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $scriptDir
Write-Host "Working directory: $scriptDir"

# Check if Python is available
try {
    $pythonVersion = python --version 2>&1
    Write-Host "Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "ERROR: Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python 3.8+ and try again"
    Read-Host "Press Enter to continue"
    exit 1
}

# Check if main script exists
if (-not (Test-Path "src\main.py")) {
    Write-Host "ERROR: src\main.py not found!" -ForegroundColor Red
    Write-Host "Current directory: $(Get-Location)"
    Read-Host "Press Enter to continue"
    exit 1
}

# Check dependencies
Write-Host "Checking dependencies..." -ForegroundColor Yellow
try {
    python -c "import watchdog, psutil, PIL, tkinter" 2>$null
    Write-Host "Dependencies OK" -ForegroundColor Green
} catch {
    Write-Host "Installing missing dependencies..." -ForegroundColor Yellow
    pip install -r requirements.txt
    if ($LASTEXITCODE -ne 0) {
        Write-Host "ERROR: Failed to install dependencies" -ForegroundColor Red
        Read-Host "Press Enter to continue"
        exit 1
    }
}

Write-Host ""
Write-Host "Launching CodePulse Monitor..." -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan

# Start the application
python src/main.py

Write-Host "========================================" -ForegroundColor Cyan
if ($LASTEXITCODE -eq 0) {
    Write-Host "Application closed normally" -ForegroundColor Green
} else {
    Write-Host "Application failed with exit code: $LASTEXITCODE" -ForegroundColor Red
}

Read-Host "Press Enter to continue"
