@echo off
echo 🚀 CodePulse Monitor Build Menu
echo ================================
echo.
echo Select build type:
echo   1. Full Build (Recommended)
echo   2. Quick Build (Development)
echo   3. Build Launcher (Advanced)
echo   4. Exit
echo.
set /p choice="Enter choice (1-4): "

if "%choice%"=="1" (
    echo.
    echo Starting full build...
    python build_exe.py
    goto end
)

if "%choice%"=="2" (
    echo.
    echo Starting quick build...
    python quick_build.py
    goto end
)

if "%choice%"=="3" (
    echo.
    echo Starting build launcher...
    python build_launcher.py
    goto end
)

if "%choice%"=="4" (
    echo Goodbye!
    goto end
)

echo Invalid choice. Please try again.
pause
cls
goto :0

:end
echo.
echo Build process completed.
pause
