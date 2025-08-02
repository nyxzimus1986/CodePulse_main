@echo off
echo CodePulse Monitor - Quick Test
echo.
echo Installing dependencies...
pip install -r requirements.txt
echo.
echo Starting CodePulse Monitor...
python src/main.py
echo.
echo Application closed.
pause
