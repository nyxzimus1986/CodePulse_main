# Testing Directory Cleanup Script

# Files to KEEP:
# - sample_test_script.py (basic test script)
# - enhanced_test_script.py (new comprehensive test)
# - test_suite.py (unit tests)
# - README.md (documentation)

# Files to REMOVE (redundant/outdated):
Remove-Item "gui_test_script.py" -ErrorAction SilentlyContinue
Remove-Item "hybrid_gui_console_script.py" -ErrorAction SilentlyContinue
Remove-Item "launch_with_console.ps1" -ErrorAction SilentlyContinue
Remove-Item "test_all_windows.py" -ErrorAction SilentlyContinue
Remove-Item "test_console_management.py" -ErrorAction SilentlyContinue
Remove-Item "test_console_visibility.py" -ErrorAction SilentlyContinue
Remove-Item "test_console_window.bat" -ErrorAction SilentlyContinue
Remove-Item "test_console_window.py" -ErrorAction SilentlyContinue
Remove-Item "test_exe.bat" -ErrorAction SilentlyContinue
Remove-Item "test_monitored_script.py" -ErrorAction SilentlyContinue
Remove-Item "test_save_output.py" -ErrorAction SilentlyContinue
Remove-Item "test_splash_path.py" -ErrorAction SilentlyContinue

Write-Host "✅ Cleaned up testing directory - kept essential files only"
Write-Host "📁 Remaining files:"
Get-ChildItem | Select-Object Name
