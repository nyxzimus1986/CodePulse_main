@echo off
echo Starting CodePulse Monitor...
echo.
python src/main.py
if errorlevel 1 (
    echo.
    echo ERROR: Application failed to start
    echo Make sure Python and dependencies are installed
    echo You can install dependencies with: pip install -r requirements.txt
)
pause
