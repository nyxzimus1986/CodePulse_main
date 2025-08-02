#!/usr/bin/env python3
"""
Simple splash screen test with direct debugging.
"""

import sys
import tkinter as tk
from pathlib import Path

# Add src to path
project_root = Path(__file__).parent
src_path = project_root / "src"
sys.path.insert(0, str(src_path))

def simple_test():
    """Simple direct test."""
    from gui.splash_screen import SplashScreen
    
    print("🚀 Simple splash test starting...")
    
    # Create root
    root = tk.Tk()
    root.withdraw()
    
    def callback():
        print("✅ Callback executed - splash should be closed now!")
        # Show a completion window
        test_window = tk.Toplevel()
        test_window.title("Test Complete")
        test_window.geometry("300x100")
        label = tk.Label(test_window, text="Splash test completed!\nThis window will close in 2 seconds.")
        label.pack(expand=True)
        test_window.after(2000, lambda: [test_window.destroy(), root.quit()])
    
    # Create and show splash
    splash = SplashScreen(duration=2.0)  # Short duration for testing
    splash.show(callback)
    
    print("🔄 Starting main loop...")
    root.mainloop()
    print("🏁 Test finished!")

if __name__ == "__main__":
    simple_test()
