#!/usr/bin/env python3
"""
Test script for splash screen in PyInstaller executable environment.
"""

import sys
import tkinter as tk
from pathlib import Path

# Add src to path
project_root = Path(__file__).parent
src_path = project_root / "src"
sys.path.insert(0, str(src_path))

def test_splash_screen():
    """Test the splash screen functionality."""
    from gui.splash_screen import SplashScreen
    
    print("🚀 Starting splash screen test...")
    
    splash_completed = False
    
    def on_splash_complete():
        """Called when splash screen completes."""
        nonlocal splash_completed
        splash_completed = True
        print("✅ Splash screen callback executed!")
        
        # Force close the splash if it's still visible
        if splash.is_visible():
            print("⚠️  Splash still visible, force closing...")
            splash.close()
        
        # Create a simple test window to show it worked
        root = tk.Tk()
        root.title("CodePulse Monitor - Splash Test")
        root.geometry("400x200")
        
        label = tk.Label(
            root, 
            text="🎉 Splash Screen Test Complete!\n\nThe splash screen should have animated\nand closed properly.",
            font=("Arial", 12),
            justify="center"
        )
        label.pack(expand=True)
        
        def check_and_close():
            print("🔄 Checking if test should close...")
            root.destroy()
        
        # Close after 3 seconds
        root.after(3000, check_and_close)
        root.mainloop()
        print("🎯 Test complete!")
    
    # Test splash screen
    print("📱 Splash screen should appear, animate, and close automatically.")
    
    # Create hidden root window
    root = tk.Tk()
    root.withdraw()  # Hide the root window
    
    # Show splash screen
    splash = SplashScreen(duration=4.0)  # 4 second duration for testing
    splash.show(on_splash_complete)
    
    # Add a safety timeout in case callback doesn't work
    def safety_timeout():
        if not splash_completed:
            print("⚠️  Safety timeout triggered - splash didn't complete properly")
            if splash.is_visible():
                print("🔧 Force closing stuck splash screen...")
                splash.close()
            on_splash_complete()
    
    root.after(8000, safety_timeout)  # 8 second safety timeout
    
    # Start the main loop
    print("🔄 Starting Tkinter main loop...")
    root.mainloop()
    print("🏁 Main loop finished")

if __name__ == "__main__":
    test_splash_screen()
