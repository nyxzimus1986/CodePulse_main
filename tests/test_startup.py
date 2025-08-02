#!/usr/bin/env python3
"""
Startup Test Script

Tests if CodePulse Monitor can start without errors.
"""

import sys
import os
import traceback

# Add src to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_imports():
    """Test all critical imports."""
    print("🧪 Testing Critical Imports...")
    
    try:
        from gui.main_window import MainWindow
        print("   ✅ MainWindow import: OK")
    except Exception as e:
        print(f"   ❌ MainWindow import: {e}")
        return False
        
    try:
        import tkinter as tk
        print("   ✅ Tkinter import: OK")
    except Exception as e:
        print(f"   ❌ Tkinter import: {e}")
        return False
        
    return True

def test_advanced_features():
    """Test advanced features imports."""
    print("🎯 Testing Advanced Features...")
    
    features = [
        ('Theme Manager', 'gui.theme_manager', 'get_theme_manager'),
        ('Performance Analytics', 'utils.performance_analytics', 'PerformanceAnalytics'),
        ('Gamification', 'utils.gamification', 'GamificationSystem'),
        ('Plugin System', 'core.plugin_system', 'PluginManager'),
        ('Profile Manager', 'core.profile_manager', 'ProfileManager'),
        ('Web Dashboard', 'gui.web_dashboard', 'WebDashboard')
    ]
    
    success_count = 0
    for name, module, class_name in features:
        try:
            mod = __import__(module, fromlist=[class_name])
            getattr(mod, class_name)
            print(f"   ✅ {name}: OK")
            success_count += 1
        except Exception as e:
            print(f"   ⚠️ {name}: {e} (will degrade gracefully)")
    
    print(f"   📊 Advanced Features: {success_count}/{len(features)} available")
    return True

def test_main_window_creation():
    """Test creating MainWindow instance."""
    print("🏗️ Testing MainWindow Creation...")
    
    try:
        import tkinter as tk
        from gui.main_window import MainWindow
        
        # Create root window but don't display it
        root = tk.Tk()
        root.withdraw()  # Hide the window
        
        # Try creating MainWindow
        app = MainWindow(root)
        print("   ✅ MainWindow creation: OK")
        
        # Check for critical attributes
        if hasattr(app, 'scripts_tree'):
            print("   ✅ Scripts tree initialized: OK")
        else:
            print("   ⚠️ Scripts tree not found")
            
        if hasattr(app, 'file_monitor'):
            print("   ✅ File monitor initialized: OK")
        else:
            print("   ⚠️ File monitor not found")
            
        # Clean up
        root.destroy()
        print("   ✅ Cleanup: OK")
        return True
        
    except Exception as e:
        print(f"   ❌ MainWindow creation failed: {e}")
        traceback.print_exc()
        return False

def test_method_availability():
    """Test if all required methods exist."""
    print("🔍 Testing Method Availability...")
    
    try:
        import tkinter as tk
        from gui.main_window import MainWindow
        
        root = tk.Tk()
        root.withdraw()
        app = MainWindow(root)
        
        required_methods = [
            'remove_selected_script',
            'clear_all_scripts', 
            'refresh_scripts_display',
            'export_analytics',
            'load_profile',
            'save_as_profile',
            'toggle_web_dashboard',
            'show_performance_analytics',
            'show_achievements',
            'show_plugin_manager'
        ]
        
        missing_methods = []
        for method_name in required_methods:
            if hasattr(app, method_name):
                print(f"   ✅ {method_name}: OK")
            else:
                print(f"   ❌ {method_name}: MISSING")
                missing_methods.append(method_name)
        
        root.destroy()
        
        if missing_methods:
            print(f"   ⚠️ Missing methods: {missing_methods}")
            return False
        else:
            print("   ✅ All required methods available")
            return True
            
    except Exception as e:
        print(f"   ❌ Method test failed: {e}")
        return False

def main():
    """Run all startup tests."""
    print("=" * 60)
    print("🚀 CODEPULSE MONITOR - STARTUP TEST")
    print("=" * 60)
    
    tests = [
        ("Critical Imports", test_imports),
        ("Advanced Features", test_advanced_features),
        ("MainWindow Creation", test_main_window_creation),
        ("Method Availability", test_method_availability)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n🧪 {test_name}:")
        if test_func():
            passed += 1
            print(f"   ✅ PASSED")
        else:
            print(f"   ❌ FAILED")
    
    print("\n" + "=" * 60)
    print(f"📊 TEST RESULTS: {passed}/{total} PASSED")
    
    if passed == total:
        print("🎉 ALL TESTS PASSED! CodePulse Monitor should start successfully!")
        return True
    else:
        print("⚠️ Some tests failed. There may be issues starting the application.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
