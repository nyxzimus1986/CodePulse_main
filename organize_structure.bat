@echo off
echo Organizing CodePulse Monitor folder structure...

REM Move build scripts
if exist "build_exe.py" move "build_exe.py" "scripts\" >nul
if exist "build_config.py" move "build_config.py" "scripts\" >nul
if exist "build_launcher.py" move "build_launcher.py" "scripts\" >nul
if exist "quick_build.py" move "quick_build.py" "scripts\" >nul

REM Move tools and utilities
if exist "check_deps.py" move "check_deps.py" "tools\" >nul
if exist "status_check.py" move "status_check.py" "tools\" >nul
if exist "error_check.py" move "error_check.py" "tools\" >nul
if exist "verify_setup.py" move "verify_setup.py" "tools\" >nul
if exist "fix_summary.py" move "fix_summary.py" "tools\" >nul

REM Move test files
if exist "test_*.py" move "test_*.py" "tests\" >nul
if exist "integration_test.py" move "integration_test.py" "tests\" >nul
if exist "simple_test.py" move "simple_test.py" "tests\" >nul
if exist "quick_splash_test.py" move "quick_splash_test.py" "tests\" >nul
if exist "demo.py" move "demo.py" "tests\" >nul
if exist "nasa_grade_demo.py" move "nasa_grade_demo.py" "tests\" >nul

REM Move documentation
if exist "README_NASA_GRADE.md" move "README_NASA_GRADE.md" "docs\" >nul
if exist "NASA_GRADE_ANNOUNCEMENT.md" move "NASA_GRADE_ANNOUNCEMENT.md" "docs\" >nul
if exist "PROJECT_COMPLETE.md" move "PROJECT_COMPLETE.md" "docs\" >nul
if exist "CHANGELOG.md" move "CHANGELOG.md" "docs\" >nul
if exist "CONTRIBUTING.md" move "CONTRIBUTING.md" "docs\" >nul
if exist "SECURITY.md" move "SECURITY.md" "docs\" >nul

REM Copy utils to tools and remove utils
if exist "utils\" (
    xcopy "utils\*" "tools\" /E /I /Y >nul
    rmdir "utils" /S /Q >nul
)

REM Remove empty documentation folder if it exists
if exist "documentation\" (
    if not exist "documentation\*" rmdir "documentation" >nul
)

echo Folder structure organized successfully!
pause
