"""
Ultra-simple splash screen that forces termination for PyInstaller.
This approach uses a separate process to avoid Tkinter event loop issues.
"""
import tkinter as tk
import sys
import os
import time
import threading
from PIL import Image, ImageTk

class ForcedSplash:
    """Splash screen that forces termination after display."""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("CodePulse Monitor")
        self.root.geometry("500x300")
        self.root.configure(bg='#2d3748')
        self.root.resizable(False, False)
        
        # Center the window
        self.root.eval('tk::PlaceWindow . center')
        
        # Remove window decorations
        self.root.overrideredirect(True)
        
        # Create content
        title_label = tk.Label(
            self.root, 
            text="CodePulse Monitor", 
            font=("Arial", 20, "bold"),
            fg="white", 
            bg='#2d3748'
        )
        title_label.pack(pady=50)
        
        self.status_label = tk.Label(
            self.root, 
            text="Starting up...", 
            font=("Arial", 12),
            fg="#a0aec0", 
            bg='#2d3748'
        )
        self.status_label.pack(pady=20)
        
        # Progress bar
        self.progress_frame = tk.Frame(self.root, bg='#2d3748')
        self.progress_frame.pack(pady=20, padx=50, fill='x')
        
        self.progress_bg = tk.Frame(self.progress_frame, bg='#4a5568', height=10)
        self.progress_bg.pack(fill='x')
        
        self.progress_fill = tk.Frame(self.progress_bg, bg='#4299e1', height=10)
        self.progress_fill.pack(side='left')
        
    def animate_and_exit(self):
        """Show animation then force exit."""
        steps = [
            ("Initializing components...", 20),
            ("Loading configuration...", 40),
            ("Starting services...", 60),
            ("Preparing interface...", 80),
            ("Almost ready...", 100)
        ]
        
        for i, (status, progress) in enumerate(steps):
            if not self.root.winfo_exists():
                break
                
            self.status_label.config(text=status)
            
            # Update progress bar
            width = int((progress / 100) * 400)  # 400px max width
            self.progress_fill.config(width=width)
            
            self.root.update()
            time.sleep(0.8)  # Show each step for 0.8 seconds
        
        # Brief final display
        self.status_label.config(text="Starting application...")
        self.root.update()
        time.sleep(0.5)
        
        # Force terminate this splash process
        print("🚀 Splash complete - launching main application...")
        
        # Launch main app in separate process
        import subprocess
        main_script = os.path.join(os.path.dirname(__file__), "launch_main.py")
        subprocess.Popen([sys.executable, main_script], 
                        creationflags=subprocess.CREATE_NEW_CONSOLE if os.name == 'nt' else 0)
        
        # Force exit this splash
        os._exit(0)
    
    def show(self):
        """Show splash and start animation."""
        self.root.after(100, self.animate_and_exit)  # Start animation after window shows
        self.root.mainloop()

if __name__ == "__main__":
    splash = ForcedSplash()
    splash.show()
