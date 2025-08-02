# Changelog

All notable changes to CodePulse Monitor will be documented in this file.

## [1.0.0] - 2025-08-02

### Added
- **Core Functionality**
  - Real-time Python file monitoring with automatic script reloading
  - Professional GUI interface with custom splash screen and icons
  - Split window layout with real-time output screen
  - Process management and system resource monitoring (CPU, Memory, PID)

- **Console Management**
  - Dual-mode console launching: "Start All Scripts" (hidden) vs "Start All (With Console)" (visible)
  - Per-script console control via context menu
  - Automatic console visibility for file change restarts (debugging)
  - Fixed console window creation using `subprocess.CREATE_NO_WINDOW` flag

- **User Interface**
  - Clean, organized control panel with essential buttons
  - Real-time script monitoring with status display
  - Color-coded output screen with timestamps and message levels
  - Auto-scroll functionality with manual control
  - Context menu for individual script management

- **File Management**
  - Add individual scripts or entire directories
  - Recursive directory scanning for Python files
  - Script validation and error handling
  - Automatic file change detection and script reloading

- **Output & Logging**
  - Save output functionality with timestamped filenames
  - Clear output screen capability
  - Comprehensive logging system with file and console output
  - Color-coded message types (INFO, WARNING, ERROR, OUTPUT, SCRIPT)

- **Build & Distribution**
  - PyInstaller executable generation with asset bundling
  - Custom application icons and splash screen assets
  - Windows-specific console management features
  - Organized project structure with separate testing and documentation

### Technical Details
- **Languages**: Python 3.13.3
- **GUI Framework**: tkinter with ttk styling
- **File Monitoring**: watchdog library
- **Process Management**: subprocess with Windows API integration
- **Build System**: PyInstaller with custom asset handling
- **Dependencies**: pywin32, watchdog, Pillow

### Fixed Issues
- Console window visibility in PyInstaller executables
- File dialog parameter errors (`initialname` → `initialfile`)
- Asset path resolution for both development and executable modes
- Process cleanup and resource management

### Project Structure
- Organized folder structure with separate `testing/`, `documentation/`, and `utils/` directories
- Comprehensive documentation including troubleshooting guides
- Clean separation of concerns between core functionality and development utilities

---

*This initial release provides a complete Python file monitoring solution with professional GUI and advanced console management features.*
