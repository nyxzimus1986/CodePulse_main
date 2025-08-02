#!/usr/bin/env python3
"""
Minimal splash test - no threading
"""

import sys
import os
import tkinter as tk

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def simple_splash_test():
    """Test splash screen without complex animation."""
    print("Creating simple splash...")
    
    root = tk.Tk()
    root.withdraw()
    
    # Create simple splash window
    splash = tk.Toplevel()
    splash.title("Test Splash")
    splash.geometry("300x200")
    splash.overrideredirect(True)
    splash.attributes("-topmost", True)
    
    # Center it
    x = (splash.winfo_screenwidth() - 300) // 2
    y = (splash.winfo_screenheight() - 200) // 2
    splash.geometry(f"300x200+{x}+{y}")
    
    # Add content
    label = tk.Label(splash, text="Test Splash Screen\nThis should close automatically", 
                     font=("Arial", 14), bg="lightblue", fg="darkblue")
    label.pack(expand=True)
    
    print("Splash created, will close in 2 seconds...")
    
    def close_splash():
        print("Closing splash...")
        splash.destroy()
        root.quit()
        print("Splash closed!")
    
    # Schedule close after 2 seconds
    root.after(2000, close_splash)
    
    print("Starting mainloop...")
    root.mainloop()
    print("Mainloop finished")
    
    root.destroy()
    print("Test complete!")

if __name__ == "__main__":
    simple_splash_test()
