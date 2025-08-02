# Console Management Feature

## Overview
The CodePulse Monitor includes console management functionality that allows you to hide and show console windows of running Python scripts, helping to keep your desktop clean while monitoring multiple scripts.

⚠️ **Important Note**: Console window management only works with scripts that create visible console windows. Scripts launched from IDEs, integrated terminals (like VS Code), or background processes may not have manipulatable console windows.

## Features

### Hide Consoles Button
- **Purpose**: Hides all console windows associated with currently running Python scripts
- **Location**: Control panel in the main window
- **Function**: `hide_consoles()`

### Show Consoles Button  
- **Purpose**: Shows all previously hidden console windows
- **Location**: Control panel in the main window
- **Function**: `show_consoles()`

### Debug Console Info Button
- **Purpose**: Shows debugging information about running processes and available windows
- **Location**: Control panel in the main window
- **Function**: `debug_console_info()`

## How It Works

### Console Detection
The system identifies console windows by:
1. **Process ID Matching**: Links console windows to running script processes
2. **Window Class**: Looks for `ConsoleWindowClass` and `CascadiaHostWindow` windows
3. **Window Title**: Searches for Python-related titles or script names
4. **Process Tree**: Includes child processes that might have their own console windows

### Window Management
- Uses Windows API (`win32gui`) to manipulate console windows
- **Hide**: Uses `SW_HIDE` to make windows invisible
- **Show**: Uses `SW_SHOW` and `SW_RESTORE` to make windows visible and restore their state

## Requirements

### Dependencies
- **pywin32**: Required for Windows API access
- **win32gui**: Console window enumeration and manipulation
- **win32con**: Windows constants for show/hide states
- **psutil**: Process tree analysis

### Installation
```bash
pip install pywin32>=306
```

## Usage Instructions

### Creating Testable Console Windows
For console management to work, scripts need to run in visible console windows:

1. **Command Prompt Launch**: 
   ```cmd
   python your_script.py
   ```

2. **Batch File Launch**: Create a `.bat` file:
   ```batch
   @echo off
   python your_script.py
   pause
   ```

3. **Direct Console Launch**: Use `subprocess` with `creationflags`:
   ```python
   import subprocess
   subprocess.Popen([sys.executable, script_path], 
                   creationflags=subprocess.CREATE_NEW_CONSOLE)
   ```

### Basic Usage
1. **Start Scripts**: Use "Start All Scripts" or individual "Start" buttons
2. **Hide Consoles**: Click "Hide Consoles" to hide all console windows
3. **Show Consoles**: Click "Show Consoles" to restore hidden windows
4. **Debug Info**: Click "Debug Console Info" to see process and window details

### Best Practices
- **Monitor Output**: Use the output screen to monitor script activity while consoles are hidden
- **Debugging**: Show consoles when debugging to see detailed output
- **Clean Desktop**: Hide consoles during normal monitoring to reduce desktop clutter
- **Test Setup**: Use the provided `test_console_window.py` to verify functionality

## Error Handling

### Missing Dependencies
- If `pywin32` is not installed, shows warning dialog with installation instructions
- Logs warning message to output screen

### Window Access Issues
- Individual window errors are ignored to prevent system disruption
- Summary messages show how many windows were successfully hidden/shown
- Detailed error messages logged for troubleshooting

### No Console Windows Found
- Provides helpful feedback about why no windows were found
- Suggests running scripts from Command Prompt for better console window support
- Shows process information to help diagnose issues

## Technical Details

### Window Enumeration Process
1. **Get Running Processes**: Iterate through all managed script processes
2. **Build Process Tree**: Include child processes using `psutil`
3. **Enumerate Windows**: Use `win32gui.EnumWindows()` to find all system windows
4. **Match Process IDs**: Compare window process IDs with script process IDs
5. **Filter Console Windows**: Identify console windows by class name and title
6. **Apply Action**: Hide or show matching console windows

### Enhanced Detection
- **Multiple Window Classes**: Supports traditional console and Windows Terminal
- **Text Matching**: Looks for Python, CMD, PowerShell references in window titles
- **Script Name Matching**: Matches script filenames in window titles
- **Visibility Checking**: Only acts on visible windows when hiding

### Safety Features
- **Process Validation**: Only affects windows of currently managed scripts
- **Error Isolation**: Individual window errors don't stop the entire operation
- **Status Reporting**: Clear feedback on operation success/failure
- **Window State Preservation**: Maintains window positions and states

## Limitations

### Platform Specific
- **Windows Only**: Uses Windows-specific APIs
- **Console Windows**: Only affects console-type windows
- **Python Scripts**: Designed for Python script console windows

### Environment Dependencies
- **IDE Terminals**: VS Code, PyCharm terminals may not create manipulatable windows
- **Background Processes**: Services and daemon processes typically don't have console windows
- **Subprocess Flags**: Scripts need to be launched with appropriate console creation flags

### Known Issues
- **Third-party Consoles**: May not work with non-standard console applications
- **Administrative Rights**: Some system processes may require elevated privileges
- **Window State**: Hidden windows remain in memory and continue execution
- **Terminal Integration**: Integrated terminals (PowerShell ISE, VS Code) don't create traditional console windows

## Troubleshooting

### No Console Windows Found
1. **Check Process Status**: Use "Debug Console Info" to see running processes
2. **Verify Launch Method**: Ensure scripts are launched from Command Prompt or with console creation flags
3. **Test with Sample**: Use `test_console_window.py` to verify basic functionality
4. **Check Dependencies**: Ensure pywin32 is properly installed

### Console Management Not Working
1. **Run as Administrator**: Some windows may require elevated privileges
2. **Check Window Classes**: Different terminal applications use different window classes
3. **Verify Process Tree**: Child processes might have the actual console windows
4. **Test Manually**: Try hiding/showing windows manually using Windows Task Manager

## Future Enhancements

### Potential Features
- **Minimize Instead of Hide**: Option to minimize windows instead of hiding
- **Selective Management**: Choose which script consoles to hide/show
- **Window Position Memory**: Remember and restore window positions
- **Cross-platform Support**: Linux/macOS compatibility using platform-specific APIs
- **Enhanced Process Launch**: Built-in options to launch scripts with guaranteed console windows

### Integration Improvements
- **Auto-detection**: Automatically detect when scripts create console windows
- **Smart Launching**: Option to force console window creation for better management
- **Window Grouping**: Group related console windows by project or script type
