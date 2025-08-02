# Testing Scripts

This folder contains various test scripts and utilities for CodePulse Monitor development.

## Test Scripts

### GUI & Console Testing
- **`hybrid_gui_console_script.py`** - Creates both GUI window and console output for testing console management
- **`gui_test_script.py`** - Simple GUI test script
- **`sample_test_script.py`** - Basic test script for monitoring

### Console Management Testing  
- **`test_console_management.py`** - Tests console hide/show functionality
- **`test_console_visibility.py`** - Tests console window visibility
- **`test_console_window.py`** - Console window creation tests

### Feature Testing
- **`test_save_output.py`** - Tests the save output dialog functionality
- **`test_splash_path.py`** - Tests splash screen asset path resolution
- **`test_monitored_script.py`** - Script for testing monitoring functionality
- **`test_all_windows.py`** - Multi-window testing script

## Batch & PowerShell Scripts
- **`test_console_window.bat`** - Windows batch file for console testing
- **`test_exe.bat`** - Batch file for executable testing
- **`launch_with_console.ps1`** - PowerShell script for console window testing

## Usage

### Testing Console Management
1. Add `hybrid_gui_console_script.py` to CodePulse Monitor
2. Use "Start All Scripts" (no console) vs "Start All (With Console)" to test dual-mode functionality
3. Right-click scripts for individual console control

### Testing Save Output
1. Run `test_save_output.py` to test file dialog functionality
2. Or use the CodePulse Monitor's Save Output button

### Manual Testing
- Run any of the test scripts directly with `python script_name.py`
- Use the batch files for Windows-specific testing
- PowerShell scripts for advanced console management testing

---

*These test scripts were used during the development process to validate console management, file monitoring, and GUI functionality.*
