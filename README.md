# CodePulse Monitor

A professional Python file monitoring application that automatically reloads Python scripts when changes are detected. Features a modern GUI with comprehensive process management and system integration.

## ✨ Features

### Core Functionality
- 🔄 Real-time monitoring of Python files with configurable debounce
- ⚡ Automatic script reloading on file changes
- 🎯 Multi-script management with individual process control
- 📊 Real-time output capture and display
- 🎨 Professional GUI interface with modern design

### Enhanced UI & UX
- 📋 **Menu Bar with Shortcuts** - Full menu system with keyboard shortcuts
- ⚙️ **Settings Dialog** - Comprehensive configuration with tabbed interface
- 📈 **Process Monitor Widget** - Real-time CPU/memory monitoring with process list
- 🔔 **System Tray Integration** - Minimize to tray with quick actions
- 🎪 **Tabbed Interface** - Organized scripts and monitoring in separate tabs

### Process Management
- 🖥️ Console window management (hide/show consoles)
- 🔧 Configurable restart delays and shutdown timeouts
- 💾 Process information tracking (PID, CPU, memory usage)
- 🛠️ Kill process functionality from GUI
- 📝 Comprehensive logging with rotation

### Configuration & Settings
- 🎛️ GUI settings (window size, theme, auto-scroll)
- 📁 Monitoring settings (file extensions, recursive watch, debounce)
- ⚙️ Process settings (console mode, timeouts, restart behavior)
- 📊 Logging settings (level, file rotation, size limits)
- 💾 Persistent configuration with JSON storage

### System Integration
- 🏗️ Compiled executable for easy distribution
- 🎨 Custom splash screen and window icons
- 🔧 Professional build system with PyInstaller
- 📦 Graceful degradation when optional dependencies missing

## Project Structure

> 📁 **Note**: To organize this project's folder structure, run `organize.ps1` in PowerShell or see `FOLDER_STRUCTURE.md` for the recommended layout.

```
CodePulse_Main/
├── src/
│   ├── core/
│   │   ├── __init__.py
│   │   ├── file_monitor.py      # File watching logic
│   │   ├── process_manager.py   # Script execution and reloading
│   │   └── config.py           # Configuration management
│   ├── gui/
│   │   ├── __init__.py
│   │   ├── main_window.py      # Main GUI window
│   │   └── widgets.py          # Custom widgets
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── logger.py           # Logging utilities
│   │   └── helpers.py          # Helper functions
│   └── main.py                 # Application entry point
├── testing/                    # Test scripts and utilities
│   ├── hybrid_gui_console_script.py  # Console management testing
│   ├── test_save_output.py     # Save output testing
│   └── README.md              # Testing documentation
├── documentation/              # Development documentation
│   ├── CONSOLE_MYSTERY_SOLVED.md     # Console issue analysis
│   ├── INTERFACE_CLEANUP_COMPLETE.md # UI cleanup documentation  
│   └── README.md              # Documentation index
├── utils/                      # Development utilities
│   ├── build_exe.py           # Build script
│   ├── create_icon.py         # Icon generation
│   └── README.md              # Utilities documentation
├── tests/                      # Unit tests
│   ├── __init__.py
│   ├── test_file_monitor.py
│   ├── test_process_manager.py
│   └── test_config.py
├── config/
│   └── default_config.json     # Default configuration
├── logs/                       # Log files directory
├── build/                      # Build artifacts
├── dist/                       # Distribution files
├── assets/
│   └── icons/                  # Application icons
├── requirements.txt            # Python dependencies
├── setup.py                   # Package setup
├── build_exe.py              # PyInstaller build script
└── README.md
```

## 🚀 Quick Start

### Option 1: Demo Launcher
```bash
python demo.py          # Feature overview and launcher
```

### Option 2: Smart Launcher  
```bash
python launch.py        # Dependency checking and startup
```

### Option 3: Direct Launch
```bash
python src/main.py      # Direct application start
```

## 📦 Installation

### Core Dependencies (Required)
```bash
pip install watchdog
```

### Optional Dependencies (Enhanced Features)
```bash
pip install psutil pystray Pillow
```

**Or install everything at once:**
```bash
pip install -r requirements.txt
```

## ⌨️ Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+O` | Add Script |
| `Ctrl+S` | Save Output |
| `Ctrl+L` | Clear Output |
| `Ctrl+,` | Open Settings |
| `Ctrl+Q` | Exit Application |
| `F5` | Start All Scripts |
| `F6` | Stop All Scripts |
| `Delete` | Remove Selected Script |

## 🎛️ Settings & Configuration

Access via `Edit → Settings` or `Ctrl+,`:

- **Monitoring**: File extensions, debounce timing, recursive watching
- **Interface**: Window size, theme, auto-scroll behavior  
- **Process**: Restart delays, shutdown timeouts, console visibility
- **Logging**: Log levels, file rotation, size limits

## 🏗️ Building Executable

Create a standalone executable:
```bash
python build_exe.py
```

The executable will be created in the `dist/` directory with all dependencies bundled.

## Usage

1. Launch the application
2. Add directories or files to monitor
3. Configure reload settings
## 🏗️ Building Executable

### Method 1: Enhanced Build Script (Recommended)
```bash
python build_exe.py
```
**Features:**
- Automatic dependency checking and installation
- Optional feature detection (psutil, pystray, Pillow)
- Complete asset bundling
- Launch script generation
- Build summary with feature report

### Method 2: Build Launcher (Advanced)
```bash
# Interactive mode
python build_launcher.py

# Specific profiles
python build_launcher.py --profile full     # Full features
python build_launcher.py --profile minimal  # Quick build
python build_launcher.py --profile debug    # Debug build
```

### Method 3: Quick Build (Development)
```bash
python quick_build.py
```
**For rapid development cycles - minimal features**

### Build Profiles

| Profile | Description | Features | Size |
|---------|-------------|----------|------|
| **full** | Production build | All features, optimized | ~25-35 MB |
| **minimal** | Quick testing | Core only, fast build | ~15-20 MB |
| **debug** | Development | Console output, debugging | ~30-40 MB |

### Build Outputs
- `CodePulse_Monitor.exe` - Main executable
- `Launch_CodePulse_Monitor.bat` - Windows launcher
- `Launch_CodePulse_Monitor.ps1` - PowerShell launcher
- Complete `assets/` and `config/` folders
- Documentation files (README, requirements, etc.)

## 🎨 Customization

### Custom Splash Screen
To use your own full splash screen image:
1. Save your image as `assets/icons/splash.png` (500x350 pixels)
2. Supported formats: PNG, JPG, BMP, GIF
3. Your image will be used as the entire splash screen background
4. Use `python assets/icons/create_sample_splash.py` to create a sample splash screen

### Custom Application Icon
1. Save icon as `assets/icons/app.ico` (Windows ICO format)
2. Alternative formats: `app.png`, `icon.ico`, `icon.png`
3. Build script will automatically detect and include

## Dependencies

- watchdog: File system monitoring
- tkinter: GUI framework
- psutil: Process management
- Pillow: Image processing for custom logos
- pywin32: Windows API access for console management
- PyInstaller: Executable creation
