@echo off
echo CodePulse Monitor - Debug Mode
echo ================================
echo.

REM Change to script directory
echo Current directory: %CD%
cd /d "%~dp0"
echo Changed to: %CD%
echo.

REM Check Python
echo Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    pause
    exit /b 1
)
echo.

REM Check Python path and version
echo Python executable location:
where python
echo.

REM List directory contents
echo Project structure:
dir /b
echo.

REM Check if main.py exists
if not exist "src\main.py" (
    echo ERROR: src\main.py not found!
    echo Current directory contents:
    dir
    pause
    exit /b 1
)

REM Check dependencies
echo Checking dependencies...
python -c "import sys; print('Python path:', sys.executable)"
python -c "import watchdog; print('watchdog:', watchdog.__version__)" 2>nul || echo watchdog: NOT INSTALLED
python -c "import psutil; print('psutil:', psutil.__version__)" 2>nul || echo psutil: NOT INSTALLED  
python -c "import PIL; print('PIL/Pillow:', PIL.__version__)" 2>nul || echo PIL/Pillow: NOT INSTALLED
python -c "import tkinter; print('tkinter: OK')" 2>nul || echo tkinter: NOT INSTALLED
echo.

REM Try to start application
echo Starting application with full output...
echo ========================================
python src/main.py
echo ========================================
echo.

echo Application finished with exit code: %ERRORLEVEL%
pause
