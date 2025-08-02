"""
Settings Dialog Module

Settings/preferences dialog for CodePulse Monitor.
"""

import tkinter as tk
from tkinter import ttk, messagebox, colorchooser
from typing import Dict, Any

from core.config import get_config
from utils.logger import get_logger

logger = get_logger(__name__)

class SettingsDialog:
    """Settings dialog window."""
    
    def __init__(self, parent):
        """Initialize settings dialog."""
        self.parent = parent
        self.config = get_config()
        self.dialog = None
        self.settings_vars = {}
        
    def show(self):
        """Show the settings dialog."""
        self.dialog = tk.Toplevel(self.parent)
        self.dialog.title("Settings - CodePulse Monitor")
        self.dialog.geometry("500x400")
        self.dialog.resizable(True, True)
        self.dialog.transient(self.parent)
        self.dialog.grab_set()
        
        # Center on parent
        self.dialog.geometry("+%d+%d" % (
            self.parent.winfo_rootx() + 50,
            self.parent.winfo_rooty() + 50
        ))
        
        self.create_widgets()
        self.load_current_settings()
        
        # Make dialog modal
        self.parent.wait_window(self.dialog)
        
    def create_widgets(self):
        """Create settings dialog widgets."""
        # Main container
        main_frame = ttk.Frame(self.dialog, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.dialog.columnconfigure(0, weight=1)
        self.dialog.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Create notebook for categories
        notebook = ttk.Notebook(main_frame)
        notebook.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        main_frame.rowconfigure(0, weight=1)
        
        # Monitoring settings
        monitoring_frame = ttk.Frame(notebook, padding="10")
        notebook.add(monitoring_frame, text="Monitoring")
        self.create_monitoring_settings(monitoring_frame)
        
        # GUI settings
        gui_frame = ttk.Frame(notebook, padding="10")
        notebook.add(gui_frame, text="Interface")
        self.create_gui_settings(gui_frame)
        
        # Process settings
        process_frame = ttk.Frame(notebook, padding="10")
        notebook.add(process_frame, text="Process")
        self.create_process_settings(process_frame)
        
        # Logging settings
        logging_frame = ttk.Frame(notebook, padding="10")
        notebook.add(logging_frame, text="Logging")
        self.create_logging_settings(logging_frame)
        
        # Advanced features settings
        advanced_frame = ttk.Frame(notebook, padding="10")
        notebook.add(advanced_frame, text="Advanced")
        self.create_advanced_settings(advanced_frame)
        
        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        
        ttk.Button(button_frame, text="OK", command=self.apply_settings).pack(side=tk.RIGHT, padx=(5, 0))
        ttk.Button(button_frame, text="Cancel", command=self.cancel).pack(side=tk.RIGHT)
        ttk.Button(button_frame, text="Apply", command=self.apply_settings_only).pack(side=tk.RIGHT, padx=(0, 5))
        ttk.Button(button_frame, text="Reset to Defaults", command=self.reset_defaults).pack(side=tk.LEFT)
        
    def create_monitoring_settings(self, parent):
        """Create monitoring settings."""
        row = 0
        
        # Debounce time
        ttk.Label(parent, text="File Change Debounce (seconds):").grid(row=row, column=0, sticky=tk.W, pady=2)
        self.settings_vars['monitoring.debounce_time'] = tk.DoubleVar()
        debounce_spin = ttk.Spinbox(parent, from_=0.1, to=10.0, increment=0.1, width=10,
                                   textvariable=self.settings_vars['monitoring.debounce_time'])
        debounce_spin.grid(row=row, column=1, sticky=tk.W, padx=(10, 0), pady=2)
        row += 1
        
        # Recursive watch
        self.settings_vars['monitoring.recursive_watch'] = tk.BooleanVar()
        ttk.Checkbutton(parent, text="Watch subdirectories recursively",
                       variable=self.settings_vars['monitoring.recursive_watch']).grid(
                           row=row, column=0, columnspan=2, sticky=tk.W, pady=2)
        row += 1
        
        # File extensions
        ttk.Label(parent, text="File Extensions to Monitor:").grid(row=row, column=0, sticky=tk.W, pady=2)
        self.settings_vars['monitoring.file_extensions'] = tk.StringVar()
        ttk.Entry(parent, textvariable=self.settings_vars['monitoring.file_extensions'],
                 width=30).grid(row=row, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=2)
        row += 1
        
        ttk.Label(parent, text="(comma-separated, e.g., .py,.pyx,.pyi)", 
                 font=('TkDefaultFont', 8)).grid(row=row, column=1, sticky=tk.W, padx=(10, 0))
        
    def create_gui_settings(self, parent):
        """Create GUI settings."""
        row = 0
        
        # Window size
        ttk.Label(parent, text="Default Window Width:").grid(row=row, column=0, sticky=tk.W, pady=2)
        self.settings_vars['gui.window_width'] = tk.IntVar()
        ttk.Spinbox(parent, from_=600, to=1920, increment=50, width=10,
                   textvariable=self.settings_vars['gui.window_width']).grid(
                       row=row, column=1, sticky=tk.W, padx=(10, 0), pady=2)
        row += 1
        
        ttk.Label(parent, text="Default Window Height:").grid(row=row, column=0, sticky=tk.W, pady=2)
        self.settings_vars['gui.window_height'] = tk.IntVar()
        ttk.Spinbox(parent, from_=400, to=1080, increment=50, width=10,
                   textvariable=self.settings_vars['gui.window_height']).grid(
                       row=row, column=1, sticky=tk.W, padx=(10, 0), pady=2)
        row += 1
        
        # Theme
        ttk.Label(parent, text="Theme:").grid(row=row, column=0, sticky=tk.W, pady=2)
        self.settings_vars['gui.theme'] = tk.StringVar()
        theme_combo = ttk.Combobox(parent, textvariable=self.settings_vars['gui.theme'],
                                  values=['default', 'clam', 'alt', 'classic'], state='readonly', width=15)
        theme_combo.grid(row=row, column=1, sticky=tk.W, padx=(10, 0), pady=2)
        row += 1
        
        # Auto-scroll default
        self.settings_vars['gui.auto_scroll_default'] = tk.BooleanVar()
        ttk.Checkbutton(parent, text="Auto-scroll output by default",
                       variable=self.settings_vars['gui.auto_scroll_default']).grid(
                           row=row, column=0, columnspan=2, sticky=tk.W, pady=2)
        row += 1
        
        # Console on restart
        self.settings_vars['gui.console_on_restart'] = tk.BooleanVar()
        ttk.Checkbutton(parent, text="Show console windows on auto-restart",
                       variable=self.settings_vars['gui.console_on_restart']).grid(
                           row=row, column=0, columnspan=2, sticky=tk.W, pady=2)
        
    def create_process_settings(self, parent):
        """Create process settings."""
        row = 0
        
        # Restart delay
        ttk.Label(parent, text="Restart Delay (seconds):").grid(row=row, column=0, sticky=tk.W, pady=2)
        self.settings_vars['process.restart_delay'] = tk.DoubleVar()
        ttk.Spinbox(parent, from_=0.1, to=5.0, increment=0.1, width=10,
                   textvariable=self.settings_vars['process.restart_delay']).grid(
                       row=row, column=1, sticky=tk.W, padx=(10, 0), pady=2)
        row += 1
        
        # Shutdown timeout
        ttk.Label(parent, text="Shutdown Timeout (seconds):").grid(row=row, column=0, sticky=tk.W, pady=2)
        self.settings_vars['process.shutdown_timeout'] = tk.DoubleVar()
        ttk.Spinbox(parent, from_=1.0, to=30.0, increment=1.0, width=10,
                   textvariable=self.settings_vars['process.shutdown_timeout']).grid(
                       row=row, column=1, sticky=tk.W, padx=(10, 0), pady=2)
        row += 1
        
        # Default console mode
        ttk.Label(parent, text="Default Console Mode:").grid(row=row, column=0, sticky=tk.W, pady=2)
        self.settings_vars['process.default_console_mode'] = tk.StringVar()
        console_combo = ttk.Combobox(parent, textvariable=self.settings_vars['process.default_console_mode'],
                                    values=['hidden', 'visible'], state='readonly', width=15)
        console_combo.grid(row=row, column=1, sticky=tk.W, padx=(10, 0), pady=2)
        
    def create_logging_settings(self, parent):
        """Create logging settings."""
        row = 0
        
        # Log level
        ttk.Label(parent, text="Log Level:").grid(row=row, column=0, sticky=tk.W, pady=2)
        self.settings_vars['logging.level'] = tk.StringVar()
        level_combo = ttk.Combobox(parent, textvariable=self.settings_vars['logging.level'],
                                  values=['DEBUG', 'INFO', 'WARNING', 'ERROR'], state='readonly', width=15)
        level_combo.grid(row=row, column=1, sticky=tk.W, padx=(10, 0), pady=2)
        row += 1
        
        # Max log files
        ttk.Label(parent, text="Max Log Files:").grid(row=row, column=0, sticky=tk.W, pady=2)
        self.settings_vars['logging.max_log_files'] = tk.IntVar()
        ttk.Spinbox(parent, from_=1, to=20, increment=1, width=10,
                   textvariable=self.settings_vars['logging.max_log_files']).grid(
                       row=row, column=1, sticky=tk.W, padx=(10, 0), pady=2)
        row += 1
        
        # Max log size
        ttk.Label(parent, text="Max Log Size (MB):").grid(row=row, column=0, sticky=tk.W, pady=2)
        self.settings_vars['logging.max_log_size_mb'] = tk.IntVar()
        ttk.Spinbox(parent, from_=1, to=100, increment=1, width=10,
                   textvariable=self.settings_vars['logging.max_log_size_mb']).grid(
                       row=row, column=1, sticky=tk.W, padx=(10, 0), pady=2)
    
    def create_advanced_settings(self, parent):
        """Create advanced features settings."""
        row = 0
        
        # Theme selection
        ttk.Label(parent, text="Theme:").grid(row=row, column=0, sticky=tk.W, pady=2)
        self.settings_vars['advanced.theme'] = tk.StringVar()
        theme_combo = ttk.Combobox(parent, textvariable=self.settings_vars['advanced.theme'],
                                  values=['light', 'dark', 'auto'], state='readonly', width=15)
        theme_combo.grid(row=row, column=1, sticky=tk.W, padx=(10, 0), pady=2)
        row += 1
        
        # Performance monitoring
        self.settings_vars['advanced.performance_monitoring'] = tk.BooleanVar()
        ttk.Checkbutton(parent, text="Enable performance monitoring",
                       variable=self.settings_vars['advanced.performance_monitoring']).grid(
                           row=row, column=0, columnspan=2, sticky=tk.W, pady=2)
        row += 1
        
        # Gamification
        self.settings_vars['advanced.gamification'] = tk.BooleanVar()
        ttk.Checkbutton(parent, text="Enable gamification & achievements",
                       variable=self.settings_vars['advanced.gamification']).grid(
                           row=row, column=0, columnspan=2, sticky=tk.W, pady=2)
        row += 1
        
        # Web dashboard
        self.settings_vars['advanced.web_dashboard'] = tk.BooleanVar()
        ttk.Checkbutton(parent, text="Enable web dashboard",
                       variable=self.settings_vars['advanced.web_dashboard']).grid(
                           row=row, column=0, columnspan=2, sticky=tk.W, pady=2)
        row += 1
        
        # Web dashboard port
        ttk.Label(parent, text="Web Dashboard Port:").grid(row=row, column=0, sticky=tk.W, pady=2)
        self.settings_vars['advanced.web_dashboard_port'] = tk.IntVar()
        ttk.Spinbox(parent, from_=8000, to=9999, increment=1, width=10,
                   textvariable=self.settings_vars['advanced.web_dashboard_port']).grid(
                       row=row, column=1, sticky=tk.W, padx=(10, 0), pady=2)
        row += 1
        
        # Plugin system
        self.settings_vars['advanced.plugins_enabled'] = tk.BooleanVar()
        ttk.Checkbutton(parent, text="Enable plugin system",
                       variable=self.settings_vars['advanced.plugins_enabled']).grid(
                           row=row, column=0, columnspan=2, sticky=tk.W, pady=2)
        
    def load_current_settings(self):
        """Load current settings into the dialog."""
        # Monitoring settings
        self.settings_vars['monitoring.debounce_time'].set(
            self.config.get('monitoring.debounce_time', 1.0))
        self.settings_vars['monitoring.recursive_watch'].set(
            self.config.get('monitoring.recursive_watch', True))
        
        extensions = self.config.get('monitoring.file_extensions', ['.py'])
        self.settings_vars['monitoring.file_extensions'].set(','.join(extensions))
        
        # GUI settings
        self.settings_vars['gui.window_width'].set(
            self.config.get('gui.window_width', 800))
        self.settings_vars['gui.window_height'].set(
            self.config.get('gui.window_height', 600))
        self.settings_vars['gui.theme'].set(
            self.config.get('gui.theme', 'default'))
        self.settings_vars['gui.auto_scroll_default'].set(
            self.config.get('gui.auto_scroll_default', True))
        self.settings_vars['gui.console_on_restart'].set(
            self.config.get('gui.console_on_restart', True))
        
        # Process settings
        self.settings_vars['process.restart_delay'].set(
            self.config.get('process.restart_delay', 0.5))
        self.settings_vars['process.shutdown_timeout'].set(
            self.config.get('process.shutdown_timeout', 5.0))
        self.settings_vars['process.default_console_mode'].set(
            self.config.get('process.default_console_mode', 'hidden'))
        
        # Logging settings
        self.settings_vars['logging.level'].set(
            self.config.get('logging.level', 'INFO'))
        self.settings_vars['logging.max_log_files'].set(
            self.config.get('logging.max_log_files', 5))
        self.settings_vars['logging.max_log_size_mb'].set(
            self.config.get('logging.max_log_size_mb', 10))
        
        # Advanced settings
        self.settings_vars['advanced.theme'].set(
            self.config.get('advanced.theme', 'light'))
        self.settings_vars['advanced.performance_monitoring'].set(
            self.config.get('advanced.performance_monitoring', True))
        self.settings_vars['advanced.gamification'].set(
            self.config.get('advanced.gamification', True))
        self.settings_vars['advanced.web_dashboard'].set(
            self.config.get('advanced.web_dashboard', False))
        self.settings_vars['advanced.web_dashboard_port'].set(
            self.config.get('advanced.web_dashboard_port', 8080))
        self.settings_vars['advanced.plugins_enabled'].set(
            self.config.get('advanced.plugins_enabled', True))
    
    def apply_settings(self):
        """Apply settings and close dialog."""
        if self.apply_settings_only():
            self.dialog.destroy()
    
    def apply_settings_only(self):
        """Apply settings without closing dialog."""
        try:
            # Apply all settings
            for key, var in self.settings_vars.items():
                if key == 'monitoring.file_extensions':
                    # Handle comma-separated extensions
                    extensions = [ext.strip() for ext in var.get().split(',') if ext.strip()]
                    self.config.set(key, extensions)
                else:
                    self.config.set(key, var.get())
            
            # Save configuration
            self.config.save()
            
            messagebox.showinfo("Settings Applied", "Settings have been applied successfully.")
            return True
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to apply settings: {str(e)}")
            return False
    
    def cancel(self):
        """Cancel and close dialog."""
        self.dialog.destroy()
    
    def reset_defaults(self):
        """Reset settings to defaults."""
        if messagebox.askyesno("Reset Settings", "Reset all settings to default values?"):
            self.config.reset_to_defaults()
            self.load_current_settings()
            messagebox.showinfo("Settings Reset", "Settings have been reset to defaults.")
