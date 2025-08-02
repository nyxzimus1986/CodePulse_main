# PowerShell script to launch Python scripts with visible console windows
# This allows testing of console window management functionality

param(
    [string]$ScriptPath = "hybrid_gui_console_script.py"
)

Write-Host "=" -ForegroundColor Green -NoNewline
Write-Host ("=" * 58) -ForegroundColor Green
Write-Host "  CONSOLE WINDOW LAUNCHER" -ForegroundColor Yellow
Write-Host "=" -ForegroundColor Green -NoNewline  
Write-Host ("=" * 58) -ForegroundColor Green
Write-Host ""
Write-Host "This script launches Python scripts in new console windows" -ForegroundColor Cyan
Write-Host "so you can test console window management in CodePulse Monitor." -ForegroundColor Cyan
Write-Host ""
Write-Host "Script to launch: $ScriptPath" -ForegroundColor White
Write-Host ""

if (-not (Test-Path $ScriptPath)) {
    Write-Host "ERROR: Script file '$ScriptPath' not found!" -ForegroundColor Red
    Write-Host "Available Python scripts:" -ForegroundColor Yellow
    Get-ChildItem -Path "." -Filter "*.py" | ForEach-Object { 
        Write-Host "  - $($_.Name)" -ForegroundColor White
    }
    Write-Host ""
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "Launching $ScriptPath in a new console window..." -ForegroundColor Green
Write-Host "This will create a visible console window that can be managed." -ForegroundColor Green
Write-Host ""

# Launch Python script in a new console window
Start-Process -FilePath "python" -ArgumentList $ScriptPath -WindowStyle Normal

Write-Host "Script launched! Check for:" -ForegroundColor Yellow
Write-Host "  1. A new console window with script output" -ForegroundColor White
Write-Host "  2. Any GUI windows the script creates" -ForegroundColor White
Write-Host "  3. Process in CodePulse Monitor (if monitoring)" -ForegroundColor White
Write-Host ""
Write-Host "You can now test console management:" -ForegroundColor Cyan
Write-Host "  - Add the script to CodePulse Monitor" -ForegroundColor White
Write-Host "  - Use 'Hide Consoles' button to hide the console window" -ForegroundColor White
Write-Host "  - Use 'Show Consoles' button to show it again" -ForegroundColor White
Write-Host "  - Use 'Debug Console Info' to see window details" -ForegroundColor White
Write-Host ""

Read-Host "Press Enter to exit this launcher"
