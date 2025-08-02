#!/usr/bin/env python3
"""
Error Detection and Fix Script for CodePulse Monitor
"""

import sys
import os
import importlib
import traceback
from pathlib import Path

# Add src to path
script_dir = Path(__file__).parent.absolute()
src_dir = script_dir / "src"
sys.path.insert(0, str(src_dir))

def check_file_exists(filepath):
    """Check if a file exists."""
    path = Path(filepath)
    if path.exists():
        print(f"✅ {filepath}: EXISTS")
        return True
    else:
        print(f"❌ {filepath}: MISSING")
        return False

def test_import(module_name, description=""):
    """Test importing a module."""
    try:
        importlib.import_module(module_name)
        print(f"✅ {module_name} {description}: OK")
        return True
    except Exception as e:
        print(f"❌ {module_name} {description}: {e}")
        return False

def main():
    """Main error detection."""
    print("=" * 80)
    print("🔍 CODEPULSE MONITOR - ERROR DETECTION")
    print("=" * 80)
    
    errors_found = []
    
    # Check directory structure
    print("\n📁 Checking directory structure...")
    required_dirs = [
        "src",
        "src/core",
        "src/gui", 
        "src/utils",
        "assets",
        "config"
    ]
    
    for dir_path in required_dirs:
        if not check_file_exists(dir_path):
            errors_found.append(f"Missing directory: {dir_path}")
    
    # Check core files
    print("\n📄 Checking core files...")
    required_files = [
        "src/main.py",
        "src/core/__init__.py", 
        "src/core/config.py",
        "src/gui/__init__.py",
        "src/gui/main_window.py",
        "src/utils/__init__.py",
        "src/utils/logger.py"
    ]
    
    for file_path in required_files:
        if not check_file_exists(file_path):
            errors_found.append(f"Missing file: {file_path}")
    
    # Check advanced feature files
    print("\n🚀 Checking advanced feature files...")
    advanced_files = [
        "src/gui/theme_manager.py",
        "src/utils/performance_analytics.py", 
        "src/utils/gamification.py",
        "src/core/plugin_system.py",
        "src/core/profile_manager.py",
        "src/gui/web_dashboard.py",
        "src/gui/advanced_dashboard.py"
    ]
    
    for file_path in advanced_files:
        if not check_file_exists(file_path):
            errors_found.append(f"Missing advanced feature file: {file_path}")
    
    # Test imports
    print("\n🔗 Testing imports...")
    
    # Core imports
    core_imports = [
        ("utils.logger", "Logger"),
        ("core.config", "Config"),
        ("gui.main_window", "Main Window")
    ]
    
    for module, desc in core_imports:
        if not test_import(module, desc):
            errors_found.append(f"Import error: {module}")
    
    # Advanced feature imports
    advanced_imports = [
        ("gui.theme_manager", "Theme Manager"),
        ("utils.performance_analytics", "Performance Analytics"),
        ("utils.gamification", "Gamification"),
        ("core.plugin_system", "Plugin System"),
        ("core.profile_manager", "Profile Manager"),
        ("gui.web_dashboard", "Web Dashboard"),
        ("gui.advanced_dashboard", "Advanced Dashboard")
    ]
    
    for module, desc in advanced_imports:
        if not test_import(module, desc):
            errors_found.append(f"Advanced feature import error: {module}")
    
    # Test basic functionality
    print("\n🧪 Testing basic functionality...")
    try:
        from utils.logger import get_logger
        logger = get_logger("test")
        logger.info("Test log message")
        print("✅ Logger functionality: OK")
    except Exception as e:
        print(f"❌ Logger functionality: {e}")
        errors_found.append(f"Logger functionality error: {e}")
    
    try:
        from core.config import get_config
        config = get_config()
        print("✅ Config functionality: OK")
    except Exception as e: 
        print(f"❌ Config functionality: {e}")
        errors_found.append(f"Config functionality error: {e}")
    
    # Test GUI creation (without showing window)
    print("\n🖥️ Testing GUI creation...")
    try:
        import tkinter as tk
        root = tk.Tk()
        root.withdraw()
        
        from gui.main_window import MainWindow
        app = MainWindow(root)
        
        # Check if advanced features are available
        if hasattr(app, 'theme_manager'):
            print("✅ Theme manager integrated: OK")
        else:
            print("⚠️ Theme manager not integrated")
            
        if hasattr(app, 'performance_analytics'):
            print("✅ Performance analytics integrated: OK")
        else:
            print("⚠️ Performance analytics not integrated")
            
        if hasattr(app, 'gamification'):
            print("✅ Gamification integrated: OK")
        else:
            print("⚠️ Gamification not integrated")
        
        root.destroy()
        print("✅ GUI creation: OK")
        
    except Exception as e:
        print(f"❌ GUI creation: {e}")
        traceback.print_exc()
        errors_found.append(f"GUI creation error: {e}")
    
    # Summary
    print("\n" + "=" * 80)
    if errors_found:
        print("❌ ERRORS DETECTED:")
        for error in errors_found:
            print(f"   • {error}")
        print(f"\n🔧 Total errors found: {len(errors_found)}")
    else:
        print("🎉 NO ERRORS FOUND - ALL SYSTEMS GO!")
    print("=" * 80)
    
    return len(errors_found) == 0

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
