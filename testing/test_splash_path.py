#!/usr/bin/env python3
"""
Test script to verify splash screen path resolution in executable
"""

import os
import sys

def test_splash_path():
    """Test if splash screen can be found."""
    print("Testing splash screen path resolution...")
    print(f"sys.argv[0]: {sys.argv[0]}")
    print(f"__file__ available: {'__file__' in globals()}")
    print(f"hasattr(sys, '_MEIPASS'): {hasattr(sys, '_MEIPASS')}")
    
    if hasattr(sys, '_MEIPASS'):
        print(f"sys._MEIPASS: {sys._MEIPASS}")
        splash_path = os.path.join(sys._MEIPASS, "assets", "icons", "splash.png")
        print(f"Executable splash path: {splash_path}")
    else:
        splash_path = os.path.join(os.path.dirname(sys.argv[0]), "assets", "icons", "splash.png")
        print(f"Development splash path: {splash_path}")
    
    print(f"Splash screen exists: {os.path.exists(splash_path)}")
    
    if os.path.exists(splash_path):
        print("✅ Splash screen found!")
    else:
        print("❌ Splash screen NOT found!")
        
        # List available files
        if hasattr(sys, '_MEIPASS'):
            assets_dir = os.path.join(sys._MEIPASS, "assets")
            if os.path.exists(assets_dir):
                print("Available assets:")
                for root, dirs, files in os.walk(assets_dir):
                    level = root.replace(assets_dir, '').count(os.sep)
                    indent = ' ' * 2 * level
                    print(f"{indent}{os.path.basename(root)}/")
                    subindent = ' ' * 2 * (level + 1)
                    for file in files:
                        print(f"{subindent}{file}")

if __name__ == "__main__":
    test_splash_path()
