#!/usr/bin/env python3
"""
Quick Splash Test

Very quick test to verify splash screen closes.
"""

import sys
import os
import tkinter as tk

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def main():
    print("Starting quick splash test...")
    
    from gui.splash_screen import show_splash_screen
    
    root = tk.Tk()
    root.withdraw()
    
    def callback():
        print("Callback executed - splash should be closed!")
        root.quit()
    
    # Very short duration
    show_splash_screen(duration=1.0, callback=callback)
    
    print("Starting mainloop...")
    root.mainloop()
    print("Mainloop ended")
    
    root.destroy()
    print("Test complete!")

if __name__ == "__main__":
    main()
