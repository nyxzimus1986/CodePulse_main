"""
Feature Demo Script

Quick demo of CodePulse Monitor capabilities.
"""

import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
from pathlib import Path

def demo_features():
    """Demo the new features."""
    root = tk.Tk()
    root.title("CodePulse Monitor - Feature Demo")
    root.geometry("600x400")
    
    # Demo text
    demo_text = """
🎉 CodePulse Monitor Enhanced Features Demo

✅ NEW FEATURES IMPLEMENTED:

🎛️  MENU BAR & SETTINGS
   • File menu with shortcuts (Ctrl+O, Ctrl+S, Ctrl+Q)
   • Edit menu with settings dialog (Ctrl+,)
   • Scripts menu (F5 start, F6 stop)
   • View menu with auto-scroll toggle
   • Help menu with about & shortcuts

⚙️  SETTINGS DIALOG
   • Monitoring settings (debounce, extensions, recursive)
   • GUI settings (window size, theme, auto-scroll)
   • Process settings (restart delay, console mode)
   • Logging settings (level, rotation, size limits)

📊 PROCESS MONITOR WIDGET
   • Real-time CPU and memory usage
   • Process list with PID, status, resources
   • Kill process functionality
   • System overview stats

🔔 SYSTEM TRAY INTEGRATION
   • Minimize to tray instead of closing
   • Tray menu with quick actions
   • Start/stop scripts from tray
   • Settings access from tray

🎨 ENHANCED UI
   • Tabbed interface for scripts/monitoring
   • Professional keyboard shortcuts
   • Context menus and tooltips
   • Improved error handling

📦 OPTIONAL DEPENDENCIES
   • psutil - for process monitoring
   • pystray + Pillow - for system tray
   • All features gracefully degrade if missing

🧪 TESTING IMPROVEMENTS
   • Consolidated test suite
   • Enhanced test scripts
   • Better error reporting
   • Professional documentation

    """
    
    # Create text widget
    text_widget = tk.Text(root, wrap=tk.WORD, padx=10, pady=10)
    text_widget.pack(fill=tk.BOTH, expand=True)
    text_widget.insert(tk.END, demo_text)
    text_widget.config(state=tk.DISABLED)
    
    # Buttons
    button_frame = tk.Frame(root)
    button_frame.pack(fill=tk.X, padx=10, pady=5)
    
    def launch_app():
        """Launch the main application."""
        try:
            script_path = Path(__file__).parent.parent / "src" / "main.py"
            subprocess.Popen([sys.executable, str(script_path)])
            messagebox.showinfo("Launched", "CodePulse Monitor started!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to launch: {e}")
    
    def show_requirements():
        """Show requirements info."""
        req_text = """Optional Dependencies:

pip install psutil pystray Pillow

• psutil: System and process monitoring
• pystray: System tray integration  
• Pillow: Icon rendering for tray

The app works without these, but some features will be disabled."""
        messagebox.showinfo("Requirements", req_text)
    
    tk.Button(button_frame, text="🚀 Launch CodePulse Monitor", 
             command=launch_app, bg="lightgreen").pack(side=tk.LEFT, padx=5)
    tk.Button(button_frame, text="📋 Show Requirements", 
             command=show_requirements, bg="lightblue").pack(side=tk.LEFT, padx=5)
    tk.Button(button_frame, text="❌ Close Demo", 
             command=root.quit, bg="lightcoral").pack(side=tk.RIGHT, padx=5)
    
    root.mainloop()

if __name__ == "__main__":
    demo_features()
