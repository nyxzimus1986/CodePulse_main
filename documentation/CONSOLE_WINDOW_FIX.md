# Console Window Fix Applied

## Issue
The "Start All Scripts" button in the .exe was still opening console windows even though it was supposed to run scripts without console windows.

## Root Cause
When running from a PyInstaller executable built with `--windowed`, subprocess creation can still inherit console behavior. The `subprocess.PIPE` alone wasn't sufficient to prevent console windows from appearing.

## Solution Applied
Added explicit `subprocess.CREATE_NO_WINDOW` flag when `show_console=False` to completely suppress console window creation.

### Code Changes in `src/core/process_manager.py`:

**Before:**
```python
if show_console:
    # Allow console window to appear
    process = subprocess.Popen(
        cmd,
        cwd=config['working_dir'],
        env=env,
        creationflags=subprocess.CREATE_NEW_CONSOLE if sys.platform == 'win32' else 0
    )
else:
    # Capture output (no console window)
    process = subprocess.Popen(
        cmd,
        cwd=config['working_dir'],
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        bufsize=1,
        universal_newlines=True
    )
```

**After:**
```python
if show_console:
    # Allow console window to appear and don't capture output
    creation_flags = subprocess.CREATE_NEW_CONSOLE if sys.platform == 'win32' else 0
    process = subprocess.Popen(
        cmd,
        cwd=config['working_dir'],
        env=env,
        creationflags=creation_flags
    )
else:
    # Capture output and explicitly prevent console window
    creation_flags = subprocess.CREATE_NO_WINDOW if sys.platform == 'win32' else 0
    process = subprocess.Popen(
        cmd,
        cwd=config['working_dir'],
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        bufsize=1,
        universal_newlines=True,
        creationflags=creation_flags
    )
```

## Expected Result
- **"Start All Scripts"**: No console windows (completely hidden)
- **"Start All (With Console)"**: Visible console windows
- **Context menu options**: Proper console control per script

## Test Instructions
1. Build new executable with fix
2. Add the `hybrid_gui_console_script.py` as test script
3. Click "Start All Scripts" - should see GUI but no console
4. Click "Start All (With Console)" - should see both GUI and console
5. Use context menu for individual script console control

---

*Fix applied to ensure proper console window suppression in PyInstaller executable.*
