"""
Simple splash screen with Windows API force close capability.
"""
import tkinter as tk
import sys
import os
import time
import threading

class WindowsApiSplash:
    """Splash screen with Windows API support for reliable closing."""
    
    def __init__(self, duration=3.0):
        self.duration = duration
        self.splash = None
        self.animation_running = False
        
    def create_splash(self):
        """Create the splash window."""
        self.splash = tk.Tk()
        self.splash.title("CodePulse Monitor")
        self.splash.geometry("500x300")
        self.splash.configure(bg='#2d3748')
        self.splash.resizable(False, False)
        self.splash.overrideredirect(True)
        
        # Center window
        self.splash.eval('tk::PlaceWindow . center')
        
        # Create UI elements
        title = tk.Label(
            self.splash, 
            text="CodePulse Monitor", 
            font=("Arial", 20, "bold"),
            fg="white", 
            bg='#2d3748'
        )
        title.pack(pady=50)
        
        self.status_var = tk.StringVar(value="Initializing...")
        self.status_label = tk.Label(
            self.splash, 
            textvariable=self.status_var,
            font=("Arial", 12),
            fg="#a0aec0", 
            bg='#2d3748'
        )
        self.status_label.pack(pady=20)
        
        # Progress bar
        progress_frame = tk.Frame(self.splash, bg='#2d3748')
        progress_frame.pack(pady=20, padx=50, fill='x')
        
        progress_bg = tk.Frame(progress_frame, bg='#4a5568', height=10)
        progress_bg.pack(fill='x')
        
        self.progress_fill = tk.Frame(progress_bg, bg='#4299e1', height=10)
        self.progress_fill.pack(side='left')
        
        return self.splash
    
    def animate(self, callback):
        """Run animation with force close."""
        steps = [
            ("Loading configuration...", 20),
            ("Initializing monitors...", 40),
            ("Setting up services...", 60),
            ("Preparing interface...", 80),
            ("Starting application...", 100)
        ]
        
        self.animation_running = True
        
        for i, (status, progress) in enumerate(steps):
            if not self.animation_running:
                break
                
            try:
                if self.splash and self.splash.winfo_exists():
                    self.status_var.set(status)
                    
                    # Update progress
                    width = int((progress / 100) * 400)
                    self.progress_fill.config(width=width)
                    
                    self.splash.update()
                    time.sleep(self.duration / len(steps))
                else:
                    break
            except:
                break
        
        # Force close using multiple methods
        self.force_close(callback)
    
    def force_close(self, callback):
        """Force close splash using multiple methods including Windows API."""
        print("🚀 Force closing splash...")
        
        # Stop animation
        self.animation_running = False
        
        # Try to get window handle for Windows API
        window_hwnd = None
        try:
            if os.name == 'nt':  # Windows
                import ctypes
                from ctypes import wintypes
                
                # Get window handle
                window_hwnd = self.splash.winfo_id()
                print(f"Got window handle: {window_hwnd}")
                
                # Hide window using Windows API
                user32 = ctypes.windll.user32
                user32.ShowWindow(window_hwnd, 0)  # SW_HIDE
                print("Window hidden via Windows API")
                
        except Exception as e:
            print(f"Windows API hide failed: {e}")
        
        # Standard Tkinter close
        try:
            if self.splash:
                self.splash.withdraw()
                self.splash.quit()
                self.splash.destroy()
                print("Tkinter close completed")
        except Exception as e:
            print(f"Tkinter close failed: {e}")
        
        # Final Windows API cleanup
        try:
            if window_hwnd and os.name == 'nt':
                import ctypes
                user32 = ctypes.windll.user32
                user32.DestroyWindow(window_hwnd)
                print("Window destroyed via Windows API")
        except Exception as e:
            print(f"Windows API destroy failed: {e}")
        
        # Clear reference
        self.splash = None
        
        # Execute callback
        if callback:
            try:
                callback()
                print("✅ Callback executed successfully")
            except Exception as e:
                print(f"❌ Callback error: {e}")
    
    def show_with_callback(self, callback):
        """Show splash with callback."""
        self.create_splash()
        
        # Start animation in thread
        animation_thread = threading.Thread(
            target=self.animate, 
            args=(callback,), 
            daemon=True
        )
        animation_thread.start()
        
        # Start Tkinter event loop
        try:
            self.splash.mainloop()
        except:
            pass

# Test function
def test_callback():
    print("🎉 Test callback executed - splash closed successfully!")
    import time
    time.sleep(2)  # Keep console visible
    
if __name__ == "__main__":
    splash = WindowsApiSplash(duration=3.0)
    splash.show_with_callback(test_callback)
