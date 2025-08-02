"""
System Tray Integration

Provides system tray functionality for CodePulse Monitor.
"""

import tkinter as tk
from tkinter import messagebox
import threading
import sys

try:
    import pystray
    from PIL import Image, ImageDraw
    TRAY_AVAILABLE = True
except ImportError:
    TRAY_AVAILABLE = False

from utils.logger import get_logger

logger = get_logger(__name__)

class SystemTray:
    """System tray integration for the application."""
    
    def __init__(self, main_window):
        """Initialize system tray."""
        self.main_window = main_window
        self.root = main_window.root
        self.tray_icon = None
        self.tray_thread = None
        
        if not TRAY_AVAILABLE:
            logger.warning("System tray not available - pystray/PIL not installed")
            return
        
        self.setup_tray()
    
    def setup_tray(self):
        """Set up the system tray icon."""
        if not TRAY_AVAILABLE:
            return
        
        # Create icon
        icon_image = self.create_icon_image()
        
        # Create menu
        menu = pystray.Menu(
            pystray.MenuItem("Show", self.show_window, default=True),
            pystray.MenuItem("Hide", self.hide_window),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("Start All Scripts", self.start_all_scripts),
            pystray.MenuItem("Stop All Scripts", self.stop_all_scripts),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("Settings", self.show_settings),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("Exit", self.quit_application)
        )
        
        # Create tray icon
        self.tray_icon = pystray.Icon(
            "CodePulse Monitor",
            icon_image,
            menu=menu
        )
        
        # Setup window protocol
        self.root.protocol("WM_DELETE_WINDOW", self.on_window_close)
    
    def create_icon_image(self):
        """Create the tray icon image."""
        # Create a simple icon programmatically
        width = 16
        height = 16
        
        # Create image
        image = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)
        
        # Draw a simple pulse icon
        draw.ellipse([2, 2, 14, 14], fill=(0, 120, 255, 255), outline=(0, 80, 180, 255))
        draw.ellipse([6, 6, 10, 10], fill=(255, 255, 255, 255))
        
        return image
    
    def start_tray(self):
        """Start the system tray in a separate thread."""
        if not TRAY_AVAILABLE or self.tray_icon is None:
            return
        
        self.tray_thread = threading.Thread(target=self.tray_icon.run, daemon=True)
        self.tray_thread.start()
        logger.info("System tray started")
    
    def stop_tray(self):
        """Stop the system tray."""
        if self.tray_icon:
            self.tray_icon.stop()
            logger.info("System tray stopped")
    
    def on_window_close(self):
        """Handle window close event."""
        if TRAY_AVAILABLE:
            # Hide to tray instead of closing
            self.hide_window()
        else:
            # No tray available, just quit
            self.quit_application()
    
    def show_window(self, icon=None, item=None):
        """Show the main window."""
        self.root.after(0, self._show_window)
    
    def _show_window(self):
        """Show window on main thread."""
        self.root.deiconify()
        self.root.lift()
        self.root.focus_force()
    
    def hide_window(self, icon=None, item=None):
        """Hide the main window."""
        self.root.after(0, self.root.withdraw)
    
    def start_all_scripts(self, icon=None, item=None):
        """Start all scripts via tray."""
        self.root.after(0, self.main_window.start_all_scripts)
    
    def stop_all_scripts(self, icon=None, item=None):
        """Stop all scripts via tray."""
        self.root.after(0, self.main_window.stop_all_scripts)
    
    def show_settings(self, icon=None, item=None):
        """Show settings via tray."""
        self.root.after(0, self.main_window.show_settings)
    
    def quit_application(self, icon=None, item=None):
        """Quit the application."""
        self.root.after(0, self._quit_application)
    
    def _quit_application(self):
        """Quit on main thread."""
        self.stop_tray()
        self.root.quit()
    
    def update_tooltip(self, status_message):
        """Update the tray icon tooltip."""
        if self.tray_icon:
            self.tray_icon.title = f"CodePulse Monitor - {status_message}"
