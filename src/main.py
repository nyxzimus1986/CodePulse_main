#!/usr/bin/env python3
"""
CodePulse Monitor - Main Application Entry Point

A Python file monitori        # Clean up - don't destroy root, it's needed for main app
        print("🎯 Splash sequence completed, main app should be starting...")
        
    except Exception as e:
        error_msg = f"Failed to start CodePulse Monitor: {str(e)}"
        print(error_msg)
        if 'root' in locals():
            try:
                messagebox.showerror("Error", error_msg)
            except:
                pass
        sys.exit(1) that automatically reloads Python scripts
when changes are detected.
"""

import sys
import os
import tkinter as tk
from tkinter import messagebox

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from gui.main_window import MainWindow
from gui.splash_screen import show_splash_screen
from utils.logger import setup_logger

def start_main_application(root_window=None):
    """Start the main application after splash screen."""
    try:
        # Use existing root or create new one
        if root_window is None:
            root = tk.Tk()
        else:
            root = root_window
            root.deiconify()  # Show the window that was hidden
            
        app = MainWindow(root)
        
        # Center window on screen
        root.geometry("800x600")
        root.eval('tk::PlaceWindow . center')
        
        # Start the application
        root.mainloop()
        
    except Exception as e:
        error_msg = f"Failed to start CodePulse Monitor: {str(e)}"
        print(error_msg)
        messagebox.showerror("Error", error_msg)
        sys.exit(1)

def main():
    """Main application entry point."""
    try:
        # Setup logging
        logger = setup_logger()
        logger.info("Starting CodePulse Monitor")
        
        # Create root window for splash screen
        root = tk.Tk()
        root.withdraw()  # Hide the main window initially
        
        # Path to custom splash screen image - works for both dev and exe
        def get_splash_image_path():
            # Check if running as PyInstaller bundle
            if hasattr(sys, '_MEIPASS'):
                # Running as executable - assets are in the bundle
                return os.path.join(sys._MEIPASS, "assets", "icons", "splash.png")
            else:
                # Running in development - assets are relative to script
                return os.path.join(os.path.dirname(__file__), "..", "assets", "icons", "splash.png")
        
        splash_image_path = get_splash_image_path()
        
        # Track splash screen instance
        splash_instance = None
        
        # Define callback function properly
        def after_splash():
            print("🚀 Starting main application after splash...")  # Debug message
            # Start the main app using the existing root window
            start_main_application(root_window=root)
        
        # Show splash screen with custom background image
        # Scale modes: "stretch" (default), "fit" (letterbox), "crop" (fill and crop)
        splash_instance = show_splash_screen(
            duration=3.5, 
            callback=after_splash,
            splash_image_path=splash_image_path if os.path.exists(splash_image_path) else None,
            scale_mode="fit"  # Change to "stretch", "fit", or "crop" as desired
        )
        
        # Keep splash alive with update loop instead of mainloop
        import time
        start_time = time.time()
        while splash_instance and splash_instance.splash and splash_instance.splash.winfo_exists():
            try:
                splash_instance.splash.update()
                time.sleep(0.01)  # Small delay to prevent excessive CPU usage
                
                # Timeout after 10 seconds
                if time.time() - start_time > 10:
                    print("⚠️  Splash timeout, continuing...")
                    break
                    
            except Exception as e:
                print(f"Splash update error: {e}")
                break
        
        # Clean up root window
        try:
            root.destroy()
        except tk.TclError:
            pass
        
        print("� Splash sequence completed, main app should be starting...")
        
    except Exception as e:
        error_msg = f"Failed to start CodePulse Monitor: {str(e)}"
        print(error_msg)
        if 'root' in locals():
            messagebox.showerror("Error", error_msg)
        sys.exit(1)

if __name__ == "__main__":
    main()
