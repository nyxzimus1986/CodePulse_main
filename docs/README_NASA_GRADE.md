# 🚀 CodePulse Monitor - NASA Grade Edition

**The Ultimate Python File Monitoring & Auto-Restart Solution**

CodePulse Monitor is an enterprise-grade Python application that automatically monitors your scripts for file changes and restarts them instantly. Now featuring advanced analytics, gamification, web dashboard, plugin system, and much more!

## ✨ Features Overview

### 🎯 Core Features
- **Instant File Monitoring**: Real-time detection of file changes with configurable debounce
- **Auto-Restart**: Automatic script restart on file modifications
- **Multi-Script Support**: Monitor multiple Python scripts simultaneously
- **Smart Process Management**: Graceful shutdown and restart handling
- **Output Monitoring**: Real-time script output capture and display

### 🚀 Advanced Features (NEW!)
- **🎨 Dark Mode & Themes**: Light, dark, and auto themes with system integration
- **📊 Performance Analytics**: Real-time CPU, memory, and performance monitoring
- **🏆 Gamification System**: Achievements, levels, points, and streak tracking
- **🌐 Web Dashboard**: Remote monitoring via web browser
- **🔌 Plugin System**: Extensible architecture with custom plugins
- **📋 Script Profiles**: Save and load script configurations with templates
- **🎯 Advanced Dashboard**: Comprehensive real-time monitoring interface

### 💎 Professional Features
- **System Tray Integration**: Minimize to system tray
- **Keyboard Shortcuts**: Full keyboard navigation support
- **Configurable Settings**: Extensive customization options
- **Export Analytics**: Export performance data and achievements
- **Multi-Theme Support**: Automatic system theme detection
- **Plugin Architecture**: Extensible with custom functionality

## 🎮 Gamification System

Turn coding into a game! Earn points, unlock achievements, and level up:

- **🏆 30+ Achievements**: From "Hello World" to "Marathon Session"
- **📈 Experience System**: Earn XP and level up
- **🔥 Streak Tracking**: Daily usage streaks
- **🎯 Point System**: Earn points for various activities
- **🏅 Rarity Levels**: Common to Legendary achievements

### Achievement Examples
- **Hello World** (10 pts): Run your first script
- **Night Owl** (25 pts): Use CodePulse after midnight
- **Marathon Session** (100 pts): Keep running for 8+ hours
- **Script Master** (200 pts): Run 100 scripts
- **Monthly Master** (300 pts): 30-day streak

## 📊 Performance Analytics

Monitor everything in real-time:
- CPU and memory usage tracking
- Response time monitoring  
- File change statistics
- Script restart analytics
- Session summaries and trends
- Export data for analysis

## 🌐 Web Dashboard

Access your monitoring data from any device:
- Real-time metrics display
- Beautiful charts and graphs
- Remote control capabilities
- Mobile-responsive design
- WebSocket for live updates

## 🔌 Plugin System

Extend functionality with plugins:
- **Performance Monitor Plugin**: Enhanced system monitoring
- **Git Integration Plugin**: Repository integration
- **Auto-backup Plugin**: Automatic file backups
- **Custom Plugin Support**: Create your own plugins

## 📋 Script Profiles

Professional script management:
- **Template System**: Pre-configured profiles for different project types
- **Profile Inheritance**: Create profiles based on existing ones
- **Quick Switching**: Instant profile loading
- **Export/Import**: Share profiles across installations

## 🛠️ Installation

### Quick Start
```bash
git clone https://github.com/your-username/codepulse-monitor.git
cd codepulse-monitor
pip install -r requirements.txt
python src/main.py
```

### Full Feature Installation
```bash
# Install all optional dependencies for maximum features
pip install -r requirements.txt
pip install flask flask-socketio requests colorama
```

### Windows Executable
1. Download the latest release from [Releases](../../releases)
2. Extract and run `CodePulse_Monitor.exe`
3. No Python installation required!

## 🚀 Quick Start Guide

### Basic Usage
1. Launch CodePulse Monitor
2. Click "Add Script" or press `Ctrl+O`
3. Select your Python script
4. Click "Start Monitoring" or press `F5`
5. Edit your script - it will auto-restart!

### Advanced Usage
1. Enable **Dark Mode**: `View → Theme → Dark Theme`
2. Open **Web Dashboard**: `Advanced → Web Dashboard` (F9)
3. View **Achievements**: `Advanced → Achievements` (F10)
4. Check **Performance**: `Advanced → Performance Analytics`
5. Manage **Plugins**: `Advanced → Plugin Manager`

## 📖 User Guide

### Keyboard Shortcuts
- `Ctrl+O`: Add script
- `Ctrl+S`: Save output
- `Ctrl+L`: Clear output
- `Ctrl+,`: Open settings
- `Ctrl+T`: Cycle themes
- `F5`: Start all scripts
- `F6`: Stop all scripts
- `F9`: Toggle web dashboard
- `F10`: Show achievements

### Theme System
- **Light Theme**: Traditional interface
- **Dark Theme**: Easy on the eyes
- **Auto Theme**: Matches system preference

### Web Dashboard
1. Go to `Advanced → Web Dashboard`
2. Dashboard starts at `http://localhost:8080`
3. View real-time metrics, file changes, and alerts
4. Control scripts remotely

### Achievement System
- Points are earned automatically
- Check progress in `Advanced → Achievements`
- Level up by earning experience
- Maintain daily streaks for bonus achievements

## ⚙️ Configuration

### Settings Dialog (`Ctrl+,`)
- **Monitoring**: File patterns, debounce timing
- **Interface**: Window size, theme, auto-scroll
- **Process**: Restart delays, console modes  
- **Logging**: Log levels, file rotation

### Profile System
- **Save Profile**: `File → Save as Profile`
- **Load Profile**: `File → Load Profile`
- **Templates Available**: Python Basic, Web App, ML/Data Science, Node.js

## 🔧 Advanced Configuration

### Plugin Development
Create custom plugins by extending base classes:
```python
from core.plugin_system import PluginBase

class MyPlugin(PluginBase):
    def initialize(self):
        # Plugin initialization
        return True
    
    def cleanup(self):
        # Cleanup resources
        pass
```

### Custom Themes
Add custom themes via the theme manager:
```python
theme_manager.create_custom_theme(
    name="my_theme",
    base_theme="dark",
    modifications={
        'accent': '#ff6b6b',
        'bg': '#1a1a1a'
    }
)
```

## 📊 System Requirements

### Minimum Requirements
- Python 3.8+
- Windows 10/11, macOS, or Linux
- 100MB RAM
- 50MB disk space

### Recommended for Full Features
- Python 3.9+
- 256MB RAM
- Modern web browser (for dashboard)
- Internet connection (for some plugins)

### Optional Dependencies
- `psutil`: System monitoring and process management
- `pystray + Pillow`: System tray integration
- `flask + flask-socketio`: Web dashboard
- `requests`: Web functionality
- `colorama`: Enhanced terminal output

## 🏗️ Architecture

```
CodePulse Monitor/
├── src/
│   ├── core/           # Core functionality
│   │   ├── file_monitor.py     # File watching
│   │   ├── process_manager.py  # Process control
│   │   ├── config.py          # Configuration
│   │   ├── plugin_system.py   # Plugin architecture
│   │   └── profile_manager.py # Profile system
│   ├── gui/            # User interface
│   │   ├── main_window.py      # Main application
│   │   ├── settings_dialog.py # Settings interface
│   │   ├── theme_manager.py    # Theme system
│   │   ├── web_dashboard.py    # Web interface
│   │   └── advanced_dashboard.py # Advanced UI
│   └── utils/          # Utilities
│       ├── performance_analytics.py # Analytics
│       ├── gamification.py         # Achievement system
│       └── logger.py              # Logging
├── plugins/            # Plugin directory
├── config/            # Configuration files
├── assets/            # Resources and icons
└── build/             # Build system
```

## 🤝 Contributing

We welcome contributions! Here's how to get started:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Make your changes and test thoroughly
4. Commit with clear messages: `git commit -m 'Add amazing feature'`
5. Push to your branch: `git push origin feature/amazing-feature`
6. Submit a Pull Request

### Development Setup
```bash
git clone https://github.com/your-username/codepulse-monitor.git
cd codepulse-monitor
pip install -r requirements.txt
pip install -e .  # Development install
pytest  # Run tests
```

## 📈 Roadmap

### Upcoming Features
- [ ] **Cloud Sync**: Sync profiles and achievements across devices
- [ ] **Team Dashboard**: Collaborative monitoring
- [ ] **Docker Integration**: Container monitoring support
- [ ] **Mobile App**: iOS/Android companion app
- [ ] **AI Suggestions**: Intelligent optimization recommendations
- [ ] **Custom Metrics**: User-defined performance metrics
- [ ] **Notification Channels**: Slack, Discord, email notifications

### Feature Requests
Vote on features or suggest new ones in our [GitHub Discussions](../../discussions)!

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Watchdog**: File system monitoring
- **psutil**: System and process utilities  
- **Flask**: Web framework for dashboard
- **Tkinter**: GUI framework
- **PyInstaller**: Executable building
- **The Python Community**: For amazing libraries and support

## 📞 Support

- **Documentation**: [Wiki](../../wiki)
- **Issues**: [GitHub Issues](../../issues)
- **Discussions**: [GitHub Discussions](../../discussions)
- **Email**: support@codepulse-monitor.com

## 🌟 Show Your Support

If CodePulse Monitor helps you be more productive, please:
- ⭐ Star this repository
- 🐛 Report bugs
- 💡 Suggest features
- 🤝 Contribute code
- 📢 Share with others

---

**Made with ❤️ by developers, for developers**

*CodePulse Monitor - Because your code deserves the best monitoring solution!*
