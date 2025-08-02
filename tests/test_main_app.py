"""
Simple test to check if main application components can be imported.
"""
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_imports():
    print("🧪 Testing imports...")
    
    try:
        import tkinter as tk
        print("✅ tkinter imported successfully")
    except Exception as e:
        print(f"❌ tkinter import failed: {e}")
        return False
    
    try:
        from gui.main_window import MainWindow
        print("✅ MainWindow imported successfully")
    except Exception as e:
        print(f"❌ MainWindow import failed: {e}")
        return False
    
    try:
        # Test creating basic tkinter window
        root = tk.Tk()
        root.withdraw()  # Hide it
        print("✅ Tkinter root window created successfully")
        root.destroy()
    except Exception as e:
        print(f"❌ Tkinter window creation failed: {e}")
        return False
    
    return True

def test_main_app_function():
    print("🧪 Testing main app function...")
    
    try:
        from main import start_main_application
        print("✅ start_main_application imported successfully")
        return True
    except Exception as e:
        print(f"❌ start_main_application import failed: {e}")
        return False

def main():
    print("🚀 CodePulse Monitor - Import Test")
    print("=" * 40)
    
    if not test_imports():
        print("❌ Basic imports failed!")
        return
    
    if not test_main_app_function():
        print("❌ Main app function import failed!")
        return
    
    print("✅ All imports successful! Main app should be able to start.")
    
    # Test the actual function call
    print("🎯 Testing actual main app startup...")
    try:
        from main import start_main_application
        print("⚠️  This will try to start the main app - it should show the GUI")
        print("📱 If GUI appears, the issue was with callback execution in exe")
        print("🔄 Starting main app now...")
        start_main_application()
    except Exception as e:
        print(f"❌ Main app startup failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
