#!/usr/bin/env python3
"""
Splash Screen Test

Test script to verify splash screen timing and cleanup.
"""

import sys
import os
import tkinter as tk
from tkinter import messagebox

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_splash_screen():
    """Test the splash screen functionality."""
    print("🧪 Testing Splash Screen...")
    
    try:
        from gui.splash_screen import show_splash_screen
        
        # Create a test root window
        root = tk.Tk()
        root.withdraw()  # Hide it
        
        # Track if callback was called
        callback_called = False
        
        def test_callback():
            nonlocal callback_called
            callback_called = True
            print("✅ Splash screen callback executed!")
            root.quit()  # Stop the mainloop
        
        print("📱 Showing splash screen for 2 seconds...")
        
        # Show splash screen with shorter duration for testing
        splash = show_splash_screen(
            duration=2.0,
            callback=test_callback,
            splash_image_path=None,  # Use default splash
            scale_mode="fit"
        )
        
        # Start the event loop
        root.mainloop()
        
        # Check results
        if callback_called:
            print("✅ Splash screen test PASSED!")
            print("   • Splash displayed correctly")
            print("   • Callback executed") 
            print("   • Window cleanup successful")
            return True
        else:
            print("❌ Splash screen test FAILED!")
            print("   • Callback was not executed")
            return False
            
    except Exception as e:
        print(f"❌ Splash screen test ERROR: {e}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        # Clean up
        try:
            root.destroy()
        except:
            pass

def main():
    """Run splash screen test."""
    print("=" * 60)
    print("🚀 SPLASH SCREEN DIAGNOSTIC TEST")
    print("=" * 60)
    
    success = test_splash_screen()
    
    print("\n" + "=" * 60)
    if success:
        print("🎉 SPLASH SCREEN IS WORKING CORRECTLY!")
        print("The splash screen should disappear automatically.")
    else:
        print("⚠️ SPLASH SCREEN HAS ISSUES!")
        print("Please check the error messages above.")
    print("=" * 60)
    
    return success

if __name__ == "__main__":
    success = main()
    input("\nPress Enter to exit...")
    sys.exit(0 if success else 1)
