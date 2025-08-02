#!/usr/bin/env python3
"""
Simple test to verify CodePulse Monitor can start
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

def test_imports():
    """Test importing the main components"""
    print("🧪 Testing CodePulse Monitor imports...")
    
    try:
        from utils.logger import get_logger
        print("✅ Logger import: OK")
    except Exception as e:
        print(f"❌ Logger import failed: {e}")
        return False
    
    try:
        from core.config import get_config
        print("✅ Config import: OK")
    except Exception as e:
        print(f"❌ Config import failed: {e}")
        return False
    
    try:
        from gui.main_window import MainWindow
        print("✅ MainWindow import: OK")
    except Exception as e:
        print(f"❌ MainWindow import failed: {e}")
        return False
    
    # Test advanced features (optional)
    try:
        from gui.theme_manager import get_theme_manager
        print("✅ Theme Manager import: OK")
    except Exception as e:
        print(f"⚠️ Theme Manager import failed: {e}")
    
    try:
        from utils.performance_analytics import PerformanceAnalytics
        print("✅ Performance Analytics import: OK")
    except Exception as e:
        print(f"⚠️ Performance Analytics import failed: {e}")
    
    try:
        from utils.gamification import GamificationSystem
        print("✅ Gamification import: OK")
    except Exception as e:
        print(f"⚠️ Gamification import failed: {e}")
    
    return True

def test_basic_creation():
    """Test creating basic components"""
    print("\n🏗️ Testing component creation...")
    
    try:
        import tkinter as tk
        root = tk.Tk()
        root.withdraw()  # Hide window
        
        from gui.main_window import MainWindow
        app = MainWindow(root)
        print("✅ MainWindow creation: OK")
        
        # Test some basic methods
        if hasattr(app, 'config'):
            print("✅ Config initialized: OK")
        
        if hasattr(app, 'logger'):
            print("✅ Logger initialized: OK")
            
        root.destroy()
        return True
        
    except Exception as e:
        print(f"❌ Component creation failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("=" * 60)
    print("🚀 CODEPULSE MONITOR - INTEGRATION TEST")
    print("=" * 60)
    
    success = True
    
    if not test_imports():
        success = False
    
    if not test_basic_creation():
        success = False
    
    print("\n" + "=" * 60)
    if success:
        print("🎉 ALL TESTS PASSED! CodePulse Monitor is ready!")
    else:
        print("❌ TESTS FAILED! Please check the errors above.")
    print("=" * 60)
