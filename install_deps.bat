@echo off
echo Installing CodePulse Monitor Dependencies...
echo.
echo Installing required packages...
pip install -r requirements.txt
if errorlevel 1 (
    echo.
    echo ERROR: Failed to install dependencies
    echo Make sure Python and pip are installed properly
) else (
    echo.
    echo Dependencies installed successfully!
    echo You can now run the application with run.bat
)
echo.
pause
