# Contributing to CodePulse Monitor

Thank you for your interest in contributing to CodePulse Monitor! This document provides guidelines and information for contributors.

## How to Contribute

### Reporting Issues
- Check existing issues before creating a new one
- Use the issue templates when available
- Provide detailed information including:
  - Operating system and version
  - Python version
  - Steps to reproduce
  - Expected vs actual behavior
  - Screenshots if applicable

### Suggesting Features
- Check if the feature has already been requested
- Explain the use case and benefit
- Consider backward compatibility
- Provide mockups or examples if helpful

### Code Contributions

#### Development Setup
1. Fork the repository
2. Clone your fork locally
3. Install dependencies: `pip install -r requirements.txt`
4. Install development dependencies: `pip install -r requirements-dev.txt` (if available)

#### Coding Standards
- Follow PEP 8 style guidelines
- Use meaningful variable and function names
- Add docstrings to classes and functions
- Keep functions focused and concise
- Handle exceptions appropriately

#### Testing
- Add tests for new functionality
- Ensure existing tests pass
- Test on Windows (primary target platform)
- Test both development and executable modes
- Use the test scripts in `testing/` for manual testing

#### Pull Request Process
1. Create a feature branch from main
2. Make your changes with clear, descriptive commits
3. Update documentation if needed
4. Add or update tests as appropriate
5. Ensure the build process works
6. Submit a pull request with:
   - Clear description of changes
   - Reference to related issues
   - Screenshots/demos if applicable

## Development Guidelines

### Project Structure
```
src/
├── core/           # Core functionality
├── gui/            # User interface
├── utils/          # Utilities and helpers
└── main.py         # Application entry point

testing/            # Test scripts and utilities
documentation/      # Development documentation
utils/              # Build and development tools
```

### Key Components
- **File Monitoring**: `src/core/file_monitor.py`
- **Process Management**: `src/core/process_manager.py`
- **GUI**: `src/gui/main_window.py`
- **Configuration**: `src/core/config.py`
- **Logging**: `src/utils/logger.py`

### Building
- Use `utils/build_exe.py` or PyInstaller directly
- Test executable on clean systems
- Verify asset bundling works correctly

### Documentation
- Update README.md for user-facing changes
- Add technical documentation to `documentation/`
- Update CHANGELOG.md for releases
- Document breaking changes clearly

## Code Style

### Python Code
```python
# Good: Clear, descriptive names
def start_script_monitoring(script_path: str, show_console: bool = False) -> bool:
    """
    Start monitoring a Python script for changes.
    
    Args:
        script_path: Absolute path to the Python script
        show_console: Whether to show console window when running
        
    Returns:
        True if monitoring started successfully
    """
    pass

# Good: Proper error handling
try:
    result = process_manager.start_script(path, show_console=False)
    if result:
        logger.info(f"Script started: {path}")
    else:
        logger.error(f"Failed to start: {path}")
except Exception as e:
    logger.error(f"Error starting script {path}: {str(e)}")
```

### Commit Messages
- Use present tense ("Add feature" not "Added feature")
- Use imperative mood ("Move cursor to..." not "Moves cursor to...")
- Limit first line to 72 characters
- Reference issues when applicable

Examples:
```
Add console visibility control for script execution

Fix file dialog parameter error in save output functionality

Update documentation for console management features

Closes #123
```

## Areas for Contribution

### High Priority
- Cross-platform support (Linux, macOS)
- Plugin system for custom monitoring actions
- Configuration UI improvements
- Performance optimizations for large projects

### Medium Priority
- Script templates and examples
- Enhanced logging and debugging features
- Backup and restore functionality
- Themes and UI customization

### Documentation
- User guides and tutorials
- API documentation
- Video demonstrations
- Troubleshooting guides

## Questions?

- Check existing documentation in `documentation/`
- Look at test scripts in `testing/` for examples
- Review the codebase for similar implementations
- Create an issue for clarification

Thank you for contributing to CodePulse Monitor! 🚀
