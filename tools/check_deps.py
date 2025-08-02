#!/usr/bin/env python3
"""
Test script to check Flask dependencies for CodePulse Monitor web dashboard.
"""

import sys
import importlib.util

def check_dependency(module_name, package_name=None):
    """Check if a module is available."""
    if package_name is None:
        package_name = module_name
    
    try:
        spec = importlib.util.find_spec(module_name)
        if spec is not None:
            print(f"✅ {package_name} is available")
            return True
        else:
            print(f"❌ {package_name} is not available")
            return False
    except ImportError:
        print(f"❌ {package_name} is not available")
        return False

def main():
    """Check all required dependencies."""
    print("Checking CodePulse Monitor Web Dashboard Dependencies...")
    print("=" * 60)
    
    dependencies = [
        ("flask", "Flask"),
        ("flask_socketio", "Flask-SocketIO"),
        ("threading", "Threading"),
        ("socket", "Socket"),
        ("json", "JSON"),
        ("datetime", "DateTime"),
        ("pathlib", "Pathlib"),
    ]
    
    all_available = True
    for module_name, display_name in dependencies:
        if not check_dependency(module_name, display_name):
            all_available = False
    
    print("=" * 60)
    if all_available:
        print("🎉 All dependencies are available! Web dashboard should work.")
    else:
        print("⚠️  Some dependencies are missing. Install with:")
        print("   pip install flask flask-socketio")
    
    return all_available

if __name__ == "__main__":
    main()
