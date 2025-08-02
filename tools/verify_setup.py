"""
Setup Verification Script

Verifies that all components are working correctly.
"""

import sys
import os
from pathlib import Path

def test_imports():
    """Test all core imports."""
    print("🔍 Testing core imports...")
    
    try:
        # Core imports
        sys.path.insert(0, str(Path(__file__).parent / "src"))
        
        from core.file_monitor import FileMonitor
        from core.process_manager import ProcessManager
        from core.config import get_config
        from utils.logger import get_logger
        from gui.main_window import MainWindow
        from gui.settings_dialog import SettingsDialog
        
        print("✅ Core imports successful")
        
        # Optional imports
        try:
            from gui.process_monitor import ProcessMonitorWidget
            print("✅ Process monitor available")
        except ImportError as e:
            print(f"⚠️  Process monitor unavailable: {e}")
        
        try:
            from gui.system_tray import SystemTray
            print("✅ System tray available")  
        except ImportError as e:
            print(f"⚠️  System tray unavailable: {e}")
            
        return True
        
    except Exception as e:
        print(f"❌ Import failed: {e}")
        return False

def test_config():
    """Test configuration system."""
    print("\n🔧 Testing configuration...")
    
    try:
        from core.config import get_config
        config = get_config()
        
        # Test getting values
        window_width = config.get('gui.window_width', 800)
        debounce_time = config.get('monitoring.debounce_time', 1.0)
        
        print(f"✅ Config loaded: window_width={window_width}, debounce={debounce_time}")
        return True
        
    except Exception as e:
        print(f"❌ Config test failed: {e}")
        return False

def test_file_structure():
    """Test file structure."""
    print("\n📁 Testing file structure...")
    
    required_files = [
        "src/main.py",
        "src/core/file_monitor.py", 
        "src/core/process_manager.py",
        "src/core/config.py",
        "src/gui/main_window.py",
        "src/gui/settings_dialog.py",
        "src/utils/logger.py",
        "requirements.txt",
        "build_exe.py"
    ]
    
    missing = []
    for file_path in required_files:
        if not (Path(__file__).parent / file_path).exists():
            missing.append(file_path)
    
    if missing:
        print("❌ Missing files:")
        for file in missing:
            print(f"   • {file}")
        return False
    else:
        print("✅ All required files present")
        return True

def main():
    """Run verification tests."""
    print("🔬 CodePulse Monitor Setup Verification")
    print("=" * 50)
    
    tests = [
        ("File Structure", test_file_structure),
        ("Core Imports", test_imports), 
        ("Configuration", test_config)
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} crashed: {e}")
            results.append((test_name, False))
    
    print("\n📊 Verification Results:")
    print("-" * 30)
    
    passed = 0
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} {test_name}")
        if result:
            passed += 1
    
    print(f"\nOverall: {passed}/{len(results)} tests passed")
    
    if passed == len(results):
        print("\n🎉 Setup verified! Ready to run CodePulse Monitor.")
        print("   Run: python src/main.py")
    else:
        print("\n⚠️  Some issues found. Check the errors above.")

if __name__ == "__main__":
    main()
