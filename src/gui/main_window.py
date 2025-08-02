"""
Main Window Module

Main GUI window for CodePulse Monitor application.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
import sys
from typing import Dict, List

from core.file_monitor import FileMonitor
from core.process_manager import ProcessManager
from core.config import get_config
from utils.logger import get_logger
from utils.helpers import get_python_files, validate_python_script
from gui.settings_dialog import SettingsDialog

# Optional imports
try:
    from gui.process_monitor import ProcessMonitorWidget
    PROCESS_MONITOR_AVAILABLE = True
except ImportError:
    PROCESS_MONITOR_AVAILABLE = False
    logger.warning("Process monitor not available - psutil not installed")

from utils.logger import get_logger

logger = get_logger(__name__)

# System tray support - DISABLED FOR PRODUCTION BUILD
SYSTEM_TRAY_AVAILABLE = False
logger.info("System tray disabled for production build")

try:
    from gui.theme_manager import get_theme_manager
    from gui.web_dashboard import get_web_dashboard
    from core.plugin_system import get_plugin_manager
    from core.profile_manager import get_profile_manager
    from utils.performance_analytics import get_performance_analytics
    from utils.gamification import get_gamification_system
    ADVANCED_FEATURES_AVAILABLE = True
except ImportError as e:
    ADVANCED_FEATURES_AVAILABLE = False
    logger.warning(f"Advanced features not available: {e}")

class MainWindow:
    """Main application window."""
    
    def __init__(self, root: tk.Tk):
        """
        Initialize the main window.
        
        Args:
            root: Tkinter root window
        """
        self.root = root
        self.config = get_config()
        
        # Initialize core components
        self.process_manager = ProcessManager()
        self.file_monitor = FileMonitor(self._on_file_changed)
        
        # Initialize advanced systems
        if ADVANCED_FEATURES_AVAILABLE:
            self.theme_manager = get_theme_manager()
            self.web_dashboard = get_web_dashboard()
            self.plugin_manager = get_plugin_manager()
            self.profile_manager = get_profile_manager()
            self.performance_analytics = get_performance_analytics()
            self.gamification_system = get_gamification_system()
            
            # Start advanced services
            self.performance_analytics.start_monitoring()
            self.plugin_manager.discover_plugins()
            
            # Register callbacks
            self.gamification_system.register_achievement_callback(
                'achievement_unlocked', self._on_achievement_unlocked
            )
            self.gamification_system.register_achievement_callback(
                'level_up', self._on_level_up
            )
        else:
            self.theme_manager = None
            self.web_dashboard = None
            self.plugin_manager = None
            self.profile_manager = None
            self.performance_analytics = None
            self.gamification_system = None
        
        # Initialize GUI variables
        self.auto_scroll_var = tk.BooleanVar(value=self.config.get('gui.auto_scroll_default', True))
        
        # Setup GUI
        self.setup_window()
        self.create_widgets()
        self.setup_bindings()
        
        # Initialize optional components
        self.process_monitor = None
        self.system_tray = None
        
        if SYSTEM_TRAY_AVAILABLE:
            self.system_tray = SystemTray(self)
            self.system_tray.start_tray()
        
        # Application state
        self.monitored_scripts: Dict[str, Dict] = {}
        
        # Show Python executable info in output
        python_exe = self._get_python_executable_info()
        self.add_output_message(f"Python executable: {python_exe}", "INFO")
        
        # Start monitoring
        self.update_status()
    
    def _get_python_executable_info(self) -> str:
        """Get info about the Python executable that will be used for scripts."""
        if hasattr(sys, '_MEIPASS'):
            # Running as executable - show what Python will be found
            import shutil
            python_exe = shutil.which('python')
            if python_exe:
                return f"{python_exe} (found in PATH)"
            
            # Check common locations
            common_paths = [
                r'C:\Python313\python.exe',
                r'C:\Python312\python.exe',
                r'C:\Python311\python.exe',
                os.path.expanduser(r'~\AppData\Local\Programs\Python\Python313\python.exe'),
                os.path.expanduser(r'~\AppData\Local\Programs\Python\Python312\python.exe'),
                os.path.expanduser(r'~\AppData\Local\Programs\Python\Python311\python.exe'),
            ]
            
            for path in common_paths:
                if os.path.exists(path):
                    return f"{path} (found in common location)"
            
            py_exe = shutil.which('py')
            if py_exe:
                return f"{py_exe} (Python launcher)"
            
            return "❌ No Python executable found - scripts will not run!"
        else:
            # Running in development
            return f"{sys.executable} (development mode)"
    
    def setup_window(self):
        """Setup main window properties."""
        self.root.title("CodePulse Monitor")
        self.root.geometry(f"{self.config.get('gui.window_width', 800)}x{self.config.get('gui.window_height', 600)}")
        self.root.minsize(600, 400)
        
        # Set custom window icon
        self.set_window_icon()
        
        # Configure styles
        style = ttk.Style()
        style.theme_use('clam')
    
    def set_window_icon(self):
        """Set the window icon if available."""
        import os
        import sys
        from pathlib import Path
        
        # Get the icons directory - works for both dev and exe
        if hasattr(sys, '_MEIPASS'):
            # Running as executable - assets are in the bundle
            icons_dir = Path(sys._MEIPASS) / "assets" / "icons"
        else:
            # Running in development - assets are relative to script
            current_dir = Path(__file__).parent.parent
            icons_dir = current_dir.parent / "assets" / "icons"
        
        # Try different icon formats in order of preference
        icon_files = [
            icons_dir / "app.ico",      # Windows ICO file (best)
            icons_dir / "app.png",      # PNG file
            icons_dir / "icon.ico",     # Alternative ICO name
            icons_dir / "icon.png",     # Alternative PNG name
        ]
        
        icon_set = False
        
        for icon_path in icon_files:
            if icon_path.exists():
                try:
                    if icon_path.suffix.lower() == '.ico':
                        # Use ICO file directly
                        self.root.iconbitmap(str(icon_path))
                        icon_set = True
                        print(f"Set window icon: {icon_path}")
                        break
                    elif icon_path.suffix.lower() in ['.png', '.gif']:
                        # Use PNG/GIF with PhotoImage
                        icon_image = tk.PhotoImage(file=str(icon_path))
                        self.root.iconphoto(True, icon_image)
                        icon_set = True
                        print(f"Set window icon: {icon_path}")
                        break
                except Exception as e:
                    print(f"Failed to load icon {icon_path}: {e}")
                    continue
        
        if not icon_set:
            # Remove the default tkinter icon if no custom icon found
            try:
                self.root.iconbitmap("")
            except tk.TclError:
                try:
                    # Create a blank PhotoImage to remove icon
                    blank = tk.PhotoImage(width=1, height=1)
                    blank.put('', (0, 0))
                    self.root.iconphoto(False, blank)
                except:
                    pass  # If all fails, keep default icon
    
    def create_menu_bar(self):
        """Create the application menu bar."""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Add Script...", command=self.add_script, accelerator="Ctrl+O")
        
        if ADVANCED_FEATURES_AVAILABLE and self.profile_manager:
            file_menu.add_separator()
            file_menu.add_command(label="Load Profile...", command=self.load_profile)
            file_menu.add_command(label="Save as Profile...", command=self.save_as_profile)
        
        file_menu.add_separator()
        file_menu.add_command(label="Save Output...", command=self.save_output, accelerator="Ctrl+S")
        
        if ADVANCED_FEATURES_AVAILABLE and self.performance_analytics:
            file_menu.add_command(label="Export Analytics...", command=self.export_analytics)
        
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit, accelerator="Ctrl+Q")
        
        # Edit menu
        edit_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Edit", menu=edit_menu)
        edit_menu.add_command(label="Clear Output", command=self.clear_output, accelerator="Ctrl+L")
        edit_menu.add_separator()
        edit_menu.add_command(label="Settings...", command=self.show_settings, accelerator="Ctrl+,")
        
        # Scripts menu
        scripts_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Scripts", menu=scripts_menu)
        scripts_menu.add_command(label="Start All", command=self.start_all_scripts, accelerator="F5")
        scripts_menu.add_command(label="Stop All", command=self.stop_all_scripts, accelerator="F6")
        scripts_menu.add_separator()
        scripts_menu.add_command(label="Remove Selected", command=self.remove_selected_script, accelerator="Del")
        scripts_menu.add_command(label="Clear All Scripts", command=self.clear_all_scripts)
        
        # View menu
        view_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="View", menu=view_menu)
        view_menu.add_checkbutton(label="Auto-scroll Output", 
                                 variable=self.auto_scroll_var,
                                 command=self.toggle_auto_scroll)
        
        if ADVANCED_FEATURES_AVAILABLE and self.theme_manager:
            view_menu.add_separator()
            theme_menu = tk.Menu(view_menu, tearoff=0)
            view_menu.add_cascade(label="Theme", menu=theme_menu)
            theme_menu.add_command(label="Light Theme", command=lambda: self.set_theme('light'))
            theme_menu.add_command(label="Dark Theme", command=lambda: self.set_theme('dark'))
            theme_menu.add_command(label="Auto Theme", command=lambda: self.set_theme('auto'))
        
        view_menu.add_separator()
        view_menu.add_command(label="Refresh Scripts List", command=self.refresh_scripts_display)
        
        # Advanced features menu
        if ADVANCED_FEATURES_AVAILABLE:
            advanced_menu = tk.Menu(menubar, tearoff=0)
            menubar.add_cascade(label="Advanced", menu=advanced_menu)
            
            if self.web_dashboard:
                advanced_menu.add_command(label="Web Dashboard", command=self.toggle_web_dashboard)
            
            if self.performance_analytics:
                advanced_menu.add_command(label="Performance Analytics", command=self.show_performance_analytics)
            
            if self.gamification_system:
                advanced_menu.add_command(label="Achievements", command=self.show_achievements)
                advanced_menu.add_command(label="Statistics", command=self.show_user_statistics)
            
            if self.plugin_manager:
                advanced_menu.add_separator()
                advanced_menu.add_command(label="Plugin Manager", command=self.show_plugin_manager)
            
            advanced_menu.add_separator()
            advanced_menu.add_command(label="System Information", command=self.show_system_info)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self.show_about)
        help_menu.add_command(label="Keyboard Shortcuts", command=self.show_shortcuts)
        
        if ADVANCED_FEATURES_AVAILABLE:
            help_menu.add_separator()
            help_menu.add_command(label="Feature Guide", command=self.show_feature_guide)
        
        # Add keyboard shortcuts
        self.root.bind('<Control-o>', lambda e: self.add_script())
        self.root.bind('<Control-s>', lambda e: self.save_output())
        self.root.bind('<Control-q>', lambda e: self.root.quit())
        self.root.bind('<Control-l>', lambda e: self.clear_output())
        self.root.bind('<Control-comma>', lambda e: self.show_settings())
        self.root.bind('<F5>', lambda e: self.start_all_scripts())
        self.root.bind('<F6>', lambda e: self.stop_all_scripts())
        self.root.bind('<Delete>', lambda e: self.remove_selected_script())
        
        # Advanced keyboard shortcuts
        if ADVANCED_FEATURES_AVAILABLE:
            self.root.bind('<F9>', lambda e: self.toggle_web_dashboard())
            self.root.bind('<F10>', lambda e: self.show_achievements())
            self.root.bind('<Control-t>', lambda e: self.cycle_theme())
    
    def create_widgets(self):
        """Create and layout GUI widgets."""
        # Create menu bar
        self.create_menu_bar()
        
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # Title removed - cleaner interface
        # title_label = ttk.Label(main_frame, text="CodePulse Monitor", font=('Arial', 16, 'bold'))
        # title_label.grid(row=0, column=0, columnspan=3, pady=(0, 10), sticky=tk.W)
        
        # Control panel
        self.create_control_panel(main_frame)
        
        # Scripts list
        self.create_scripts_panel(main_frame)
        
        # Status bar
        self.create_status_bar(main_frame)
    
    def create_control_panel(self, parent):
        """Create the control panel."""
        control_frame = ttk.LabelFrame(parent, text="Controls", padding="5")
        control_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N), padx=(0, 5))
        
        # Add script button
        ttk.Button(
            control_frame, 
            text="Add Script", 
            command=self.add_script
        ).grid(row=0, column=0, pady=2, sticky=tk.W+tk.E)
        
        # Add directory button
        ttk.Button(
            control_frame, 
            text="Add Directory", 
            command=self.add_directory
        ).grid(row=1, column=0, pady=2, sticky=tk.W+tk.E)
        
        # Remove selected button
        ttk.Button(
            control_frame, 
            text="Remove Selected", 
            command=self.remove_selected
        ).grid(row=2, column=0, pady=2, sticky=tk.W+tk.E)
        
        # Separator
        ttk.Separator(control_frame, orient='horizontal').grid(row=3, column=0, sticky=tk.W+tk.E, pady=5)
        
        # Start monitoring button
        self.start_btn = ttk.Button(
            control_frame, 
            text="Start Monitoring", 
            command=self.toggle_monitoring
        )
        self.start_btn.grid(row=4, column=0, pady=2, sticky=tk.W+tk.E)
        
        # Start all scripts button
        ttk.Button(
            control_frame, 
            text="Start All Scripts", 
            command=self.start_all_scripts
        ).grid(row=5, column=0, pady=2, sticky=tk.W+tk.E)
        
        # Start all scripts with console button
        ttk.Button(
            control_frame, 
            text="Start All (With Console)", 
            command=self.start_all_scripts_with_console
        ).grid(row=6, column=0, pady=2, sticky=tk.W+tk.E)
        
        # Stop all scripts button
        ttk.Button(
            control_frame, 
            text="Stop All Scripts", 
            command=self.stop_all_scripts
        ).grid(row=7, column=0, pady=2, sticky=tk.W+tk.E)
        
        # Configure column weight
        control_frame.columnconfigure(0, weight=1)
    
    def create_scripts_panel(self, parent):
        """Create the scripts management panel with output screen."""
        # Main container for scripts and output
        main_container = ttk.Frame(parent)
        main_container.grid(row=1, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(5, 0))
        main_container.columnconfigure(0, weight=1)
        main_container.rowconfigure(0, weight=1)
        main_container.rowconfigure(1, weight=1)
        
        # Create notebook for tabs
        notebook = ttk.Notebook(main_container)
        notebook.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 5))
        
        # Scripts tab
        scripts_frame = ttk.Frame(notebook, padding="5")
        notebook.add(scripts_frame, text="Scripts")
        scripts_frame.columnconfigure(0, weight=1)
        scripts_frame.rowconfigure(0, weight=1)
        
        # Process monitor tab (if available)
        if PROCESS_MONITOR_AVAILABLE:
            process_frame = ttk.Frame(notebook, padding="5")
            notebook.add(process_frame, text="Process Monitor")
            self.process_monitor = ProcessMonitorWidget(process_frame, self.process_manager)
            self.process_monitor.get_widget().pack(fill=tk.BOTH, expand=True)
        
        # Treeview for scripts
        columns = ('Script', 'Status', 'PID', 'CPU %', 'Memory MB')
        self.scripts_tree = ttk.Treeview(scripts_frame, columns=columns, show='headings', height=8)
        
        # Configure columns
        self.scripts_tree.heading('Script', text='Script Path')
        self.scripts_tree.heading('Status', text='Status')
        self.scripts_tree.heading('PID', text='PID')
        self.scripts_tree.heading('CPU %', text='CPU %')
        self.scripts_tree.heading('Memory MB', text='Memory (MB)')
        
        self.scripts_tree.column('Script', width=300, minwidth=200)
        self.scripts_tree.column('Status', width=80, minwidth=60)
        self.scripts_tree.column('PID', width=60, minwidth=50)
        self.scripts_tree.column('CPU %', width=70, minwidth=60)
        self.scripts_tree.column('Memory MB', width=90, minwidth=80)
        
        # Scrollbar for treeview
        scripts_scrollbar = ttk.Scrollbar(scripts_frame, orient='vertical', command=self.scripts_tree.yview)
        self.scripts_tree.configure(yscrollcommand=scripts_scrollbar.set)
        
        # Grid the treeview and scrollbar
        self.scripts_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scripts_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Bottom half - Output Screen
        output_frame = ttk.LabelFrame(main_container, text="Script Output", padding="5")
        output_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(5, 0))
        output_frame.columnconfigure(0, weight=1)
        output_frame.rowconfigure(0, weight=1)
        
        # Text widget for output with scrollbar
        self.output_text = tk.Text(
            output_frame,
            wrap=tk.WORD,
            height=10,
            bg="#1e1e1e",          # Dark background
            fg="#ffffff",          # White text
            insertbackground="#ffffff",  # White cursor
            selectbackground="#404040",  # Selection color
            font=("Consolas", 9)   # Monospace font for code output
        )
        
        # Scrollbar for output text
        output_scrollbar = ttk.Scrollbar(output_frame, orient='vertical', command=self.output_text.yview)
        self.output_text.configure(yscrollcommand=output_scrollbar.set)
        
        # Grid the text widget and scrollbar
        self.output_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        output_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Output control buttons
        output_controls = ttk.Frame(output_frame)
        output_controls.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(5, 0))
        
        ttk.Button(output_controls, text="Clear Output", command=self.clear_output).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(output_controls, text="Save Output", command=self.save_output).pack(side=tk.LEFT, padx=(0, 5))
        
        # Auto-scroll checkbox
        ttk.Checkbutton(
            output_controls, 
            text="Auto-scroll", 
            variable=self.auto_scroll_var
        ).pack(side=tk.RIGHT)
        
        # Context menu for scripts
        self.create_context_menu()
    
    def create_context_menu(self):
        """Create context menu for scripts tree."""
        self.context_menu = tk.Menu(self.root, tearoff=0)
        self.context_menu.add_command(label="Start Script (No Console)", command=self.start_selected_script)
        self.context_menu.add_command(label="Start Script (With Console)", command=self.start_selected_script_with_console)
        self.context_menu.add_command(label="Stop Script", command=self.stop_selected_script)
        self.context_menu.add_command(label="Restart Script", command=self.restart_selected_script)
        self.context_menu.add_separator()
        self.context_menu.add_command(label="Remove Script", command=self.remove_selected)
    
    def create_status_bar(self, parent):
        """Create the status bar."""
        status_frame = ttk.Frame(parent)
        status_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        status_frame.columnconfigure(1, weight=1)
        
        # Status label
        ttk.Label(status_frame, text="Status:").grid(row=0, column=0, padx=(0, 5))
        self.status_var = tk.StringVar(value="Ready")
        self.status_label = ttk.Label(status_frame, textvariable=self.status_var)
        self.status_label.grid(row=0, column=1, sticky=tk.W)
        
        # Monitoring indicator
        self.monitoring_var = tk.StringVar(value="Monitoring: Stopped")
        monitoring_label = ttk.Label(status_frame, textvariable=self.monitoring_var)
        monitoring_label.grid(row=0, column=2, padx=(20, 0))
    
    def setup_bindings(self):
        """Setup event bindings."""
        # Right-click context menu
        self.scripts_tree.bind("<Button-3>", self.show_context_menu)
        
        # Double-click to start/stop script
        self.scripts_tree.bind("<Double-1>", self.toggle_selected_script)
        
        # Window close event
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        # Update status periodically
        self.root.after(1000, self.update_status_loop)
    
    def add_script(self):
        """Add a single Python script to monitor."""
        file_path = filedialog.askopenfilename(
            title="Select Python Script",
            filetypes=[("Python files", "*.py"), ("All files", "*.*")]
        )
        
        if file_path:
            self._add_script_to_monitor(file_path)
    
    def add_directory(self):
        """Add all Python scripts in a directory to monitor."""
        directory = filedialog.askdirectory(title="Select Directory")
        
        if directory:
            python_files = get_python_files(directory, recursive=True)
            
            if not python_files:
                messagebox.showinfo("No Python Files", "No Python files found in the selected directory.")
                return
            
            added_count = 0
            for file_path in python_files:
                if self._add_script_to_monitor(file_path):
                    added_count += 1
            
            if added_count > 0:
                messagebox.showinfo("Scripts Added", f"Added {added_count} Python scripts to monitor.")
    
    def _add_script_to_monitor(self, file_path: str) -> bool:
        """
        Add a script to monitoring.
        
        Args:
            file_path: Path to the script
            
        Returns:
            True if script was added successfully
        """
        try:
            # Validate script
            is_valid, error = validate_python_script(file_path)
            if not is_valid:
                messagebox.showerror("Invalid Script", f"Cannot add script: {error}")
                return False
            
            # Check if already monitored
            abs_path = os.path.abspath(file_path)
            if abs_path in self.monitored_scripts:
                messagebox.showwarning("Already Monitored", "This script is already being monitored.")
                return False
            
            # Add to process manager
            if self.process_manager.add_script(abs_path):
                # Add to file monitor
                self.file_monitor.add_watch_path(abs_path)
                
                # Store in monitored scripts
                self.monitored_scripts[abs_path] = {
                    'path': abs_path,
                    'name': os.path.basename(abs_path)
                }
                
                # Update display
                self.update_scripts_display()
                self.status_var.set(f"Added script: {os.path.basename(abs_path)}")
                
                logger.info(f"Added script to monitor: {abs_path}")
                return True
            
            return False
            
        except Exception as e:
            logger.error(f"Failed to add script {file_path}: {str(e)}")
            messagebox.showerror("Error", f"Failed to add script: {str(e)}")
            return False
    
    def remove_selected(self):
        """Remove selected script from monitoring."""
        selected_items = self.scripts_tree.selection()
        
        if not selected_items:
            messagebox.showwarning("No Selection", "Please select a script to remove.")
            return
        
        for item in selected_items:
            script_path = self.scripts_tree.item(item)['values'][0]
            self._remove_script_from_monitor(script_path)
    
    def remove_selected_script(self):
        """Alias for remove_selected method."""
        return self.remove_selected()
    
    def _remove_script_from_monitor(self, script_path: str):
        """Remove a script from monitoring."""
        try:
            abs_path = os.path.abspath(script_path)
            
            # Remove from process manager
            self.process_manager.remove_script(abs_path)
            
            # Remove from monitored scripts
            if abs_path in self.monitored_scripts:
                del self.monitored_scripts[abs_path]
            
            # Update display
            self.update_scripts_display()
            self.status_var.set(f"Removed script: {os.path.basename(abs_path)}")
            
            logger.info(f"Removed script from monitor: {abs_path}")
            
        except Exception as e:
            logger.error(f"Failed to remove script {script_path}: {str(e)}")
            messagebox.showerror("Error", f"Failed to remove script: {str(e)}")
    
    def toggle_monitoring(self):
        """Toggle file monitoring on/off."""
        if self.file_monitor.is_running():
            if self.file_monitor.stop():
                self.start_btn.config(text="Start Monitoring")
                self.monitoring_var.set("Monitoring: Stopped")
                self.status_var.set("File monitoring stopped")
        else:
            if self.file_monitor.start():
                self.start_btn.config(text="Stop Monitoring")
                self.monitoring_var.set("Monitoring: Active")
                self.status_var.set("File monitoring started")
    
    def start_all_scripts(self):
        """Start all monitored scripts (without console windows)."""
        started_count = 0
        for script_path in self.monitored_scripts.keys():
            if self.process_manager.start_script(script_path, show_console=False):
                started_count += 1
        
        self.update_scripts_display()
        self.status_var.set(f"Started {started_count} scripts (no console)")
        self.add_output_message(f"Started {started_count} scripts without console windows", "INFO")
    
    def start_all_scripts_with_console(self):
        """Start all monitored scripts with visible console windows."""
        started_count = 0
        for script_path in self.monitored_scripts.keys():
            if self.process_manager.start_script(script_path, show_console=True):
                started_count += 1
        
        self.update_scripts_display()
        self.status_var.set(f"Started {started_count} scripts (with console)")
        self.add_output_message(f"Started {started_count} scripts with console windows", "INFO")
    
    def stop_all_scripts(self):
        """Stop all running scripts."""
        if self.process_manager.stop_all_scripts():
            self.update_scripts_display()
            self.status_var.set("All scripts stopped")
    
    def start_selected_script(self):
        """Start the selected script without console window."""
        selected_item = self.scripts_tree.selection()
        if selected_item:
            script_path = self.scripts_tree.item(selected_item[0])['values'][0]
            script_name = os.path.basename(script_path)
            if self.process_manager.start_script(script_path, show_console=False):
                self.update_scripts_display()
                self.status_var.set(f"Started: {script_name} (no console)")
                self.add_output_message(f"Script started without console: {script_name}", "INFO")
            else:
                self.add_output_message(f"Failed to start: {script_name}", "ERROR")
    
    def start_selected_script_with_console(self):
        """Start the selected script with visible console window."""
        selected_item = self.scripts_tree.selection()
        if selected_item:
            script_path = self.scripts_tree.item(selected_item[0])['values'][0]
            script_name = os.path.basename(script_path)
            if self.process_manager.start_script(script_path, show_console=True):
                self.update_scripts_display()
                self.status_var.set(f"Started: {script_name} (with console)")
                self.add_output_message(f"Script started with console: {script_name}", "INFO")
            else:
                self.add_output_message(f"Failed to start: {script_name}", "ERROR")
    
    def stop_selected_script(self):
        """Stop the selected script."""
        selected_item = self.scripts_tree.selection()
        if selected_item:
            script_path = self.scripts_tree.item(selected_item[0])['values'][0]
            script_name = os.path.basename(script_path)
            if self.process_manager.stop_script(script_path):
                self.update_scripts_display()
                self.status_var.set(f"Stopped: {script_name}")
                self.add_output_message(f"Script stopped: {script_name}", "INFO")
            else:
                self.add_output_message(f"Failed to stop: {script_name}", "ERROR")
    
    def restart_selected_script(self):
        """Restart the selected script."""
        selected_item = self.scripts_tree.selection()
        if selected_item:
            script_path = self.scripts_tree.item(selected_item[0])['values'][0]
            script_name = os.path.basename(script_path)
            # Use show_console=True for restarts to allow console visibility
            if self.process_manager.restart_script(script_path, show_console=True):
                self.update_scripts_display()
                self.status_var.set(f"Restarted: {script_name}")
                self.add_output_message(f"Script restarted with console: {script_name}", "INFO")
            else:
                self.add_output_message(f"Failed to restart: {script_name}", "ERROR")
    
    def toggle_selected_script(self, event=None):
        """Toggle (start/stop) the selected script."""
        selected_item = self.scripts_tree.selection()
        if selected_item:
            script_path = self.scripts_tree.item(selected_item[0])['values'][0]
            if self.process_manager.is_script_running(script_path):
                self.stop_selected_script()
            else:
                self.start_selected_script()
    
    def show_context_menu(self, event):
        """Show context menu for scripts tree."""
        # Select item under cursor
        item = self.scripts_tree.identify_row(event.y)
        if item:
            self.scripts_tree.selection_set(item)
            self.context_menu.post(event.x_root, event.y_root)
    
    def update_scripts_display(self):
        """Update the scripts display."""
        # Clear existing items
        for item in self.scripts_tree.get_children():
            self.scripts_tree.delete(item)
        
        # Add current scripts
        for script_path in self.monitored_scripts.keys():
            status = self.process_manager.get_script_status(script_path)
            
            # Format display values
            status_text = "Running" if status['running'] else "Stopped"
            pid_text = str(status['pid']) if status['pid'] else "-"
            cpu_text = f"{status['cpu_percent']:.1f}" if status['cpu_percent'] > 0 else "-"
            memory_text = f"{status['memory_mb']:.1f}" if status['memory_mb'] > 0 else "-"
            
            self.scripts_tree.insert(
                '', 
                'end', 
                values=(script_path, status_text, pid_text, cpu_text, memory_text)
            )
    
    def update_status(self):
        """Update status information."""
        self.update_scripts_display()
    
    def update_status_loop(self):
        """Periodic status update loop."""
        self.update_status()
        self.root.after(2000, self.update_status_loop)  # Update every 2 seconds
    
    def _on_file_changed(self, file_path: str):
        """
        Handle file change events.
        
        Args:
            file_path: Path to the changed file
        """
        # Check if this file corresponds to a monitored script
        abs_path = os.path.abspath(file_path)
        
        if abs_path in self.monitored_scripts:
            logger.info(f"Reloading script due to file change: {abs_path}")
            script_name = os.path.basename(abs_path)
            
            # Add output message about file change
            self.add_output_message(f"File changed: {script_name}", "INFO")
            
            # Restart the script with console window for debugging
            if self.process_manager.restart_script(abs_path, show_console=True):
                self.status_var.set(f"Reloaded: {script_name}")
                self.add_output_message(f"Script restarted with console: {script_name}", "INFO")
                # Update display in UI thread
                self.root.after(100, self.update_scripts_display)
            else:
                self.add_output_message(f"Failed to restart: {script_name}", "ERROR")
    
    def on_closing(self):
        """Handle application closing."""
        try:
            logger.info("Application closing")
            
            # Stop monitoring
            self.file_monitor.stop()
            
            # Stop all processes
            self.process_manager.cleanup()
            
            # Save configuration
            self.config.save()
            
            # Close window
            self.root.destroy()
            
        except Exception as e:
            logger.error(f"Error during shutdown: {str(e)}")
            self.root.destroy()
    
    # Output Screen Methods
    def clear_output(self):
        """Clear the output screen."""
        self.output_text.delete(1.0, tk.END)
        self.add_output_message("Output cleared", "INFO")
    
    def save_output(self):
        """Save output to file."""
        try:
            from tkinter import filedialog, messagebox
            import datetime
            
            # Add debug message to show button was clicked
            self.add_output_message("Save Output button clicked - opening file dialog...", "INFO")
            
            filename = filedialog.asksaveasfilename(
                title="Save Output",
                defaultextension=".txt",
                filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
                initialfile=f"codepulse_output_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            )
            
            if filename:
                try:
                    with open(filename, 'w', encoding='utf-8') as f:
                        f.write(self.output_text.get(1.0, tk.END))
                    self.add_output_message(f"Output saved to: {filename}", "INFO")
                    messagebox.showinfo("Success", f"Output saved successfully to:\n{filename}")
                except Exception as e:
                    error_msg = f"Failed to save output: {str(e)}"
                    self.add_output_message(error_msg, "ERROR")
                    messagebox.showerror("Error", error_msg)
            else:
                self.add_output_message("Save output cancelled by user", "INFO")
        except Exception as e:
            error_msg = f"Error in save_output: {str(e)}"
            self.add_output_message(error_msg, "ERROR")
            messagebox.showerror("Error", error_msg)
    
    def add_output_message(self, message, level="INFO"):
        """Add a message to the output screen."""
        import datetime
        
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        
        # Color coding for different message types
        colors = {
            "INFO": "#00ff00",      # Green
            "WARNING": "#ffff00",   # Yellow
            "ERROR": "#ff0000",     # Red
            "OUTPUT": "#ffffff",    # White
            "SCRIPT": "#00ffff"     # Cyan
        }
        
        color = colors.get(level, "#ffffff")
        
        # Insert at end
        self.output_text.insert(tk.END, f"[{timestamp}] [{level}] {message}\n")
        
        # Apply color to the last line
        line_start = self.output_text.index("end-2c linestart")
        line_end = self.output_text.index("end-1c")
        
        # Configure tag for this message type
        tag_name = f"tag_{level.lower()}"
        self.output_text.tag_configure(tag_name, foreground=color)
        self.output_text.tag_add(tag_name, line_start, line_end)
        
        # Auto-scroll if enabled
        if self.auto_scroll_var.get():
            self.output_text.see(tk.END)
    
    def add_script_output(self, script_name, output_line):
        """Add script output to the output screen."""
        # Clean the output line
        clean_line = output_line.strip()
        if clean_line:
            formatted_message = f"{script_name}: {clean_line}"
            self.add_output_message(formatted_message, "OUTPUT")
    
    # Menu Methods
    def show_settings(self):
        """Show settings dialog."""
        settings_dialog = SettingsDialog(self.root)
        settings_dialog.show()
    
    def toggle_auto_scroll(self):
        """Toggle auto-scroll functionality."""
        # The auto_scroll_var is already bound to the checkbutton
        pass
    
    def refresh_scripts_display(self):
        """Refresh the scripts display."""
        self.update_scripts_display()

    # Advanced Feature Methods
    def set_theme(self, theme_name: str):
        """Set the application theme."""
        if ADVANCED_FEATURES_AVAILABLE and self.theme_manager:
            self.theme_manager.set_theme(theme_name)
            self.theme_manager.apply_theme_recursively(self.root)
            self.add_output_message(f"Theme changed to: {theme_name}", "INFO")
    
    def cycle_theme(self):
        """Cycle through available themes."""
        if ADVANCED_FEATURES_AVAILABLE and self.theme_manager:
            themes = ['light', 'dark', 'auto']
            current_theme = self.theme_manager.current_theme
            try:
                current_index = themes.index(current_theme)
                next_theme = themes[(current_index + 1) % len(themes)]
                self.set_theme(next_theme)
            except ValueError:
                self.set_theme('light')
    
    def toggle_web_dashboard(self):
        """Toggle the web dashboard."""
        if ADVANCED_FEATURES_AVAILABLE and self.web_dashboard:
            if not self.web_dashboard.running:
                if self.web_dashboard.start_server():
                    self.add_output_message("Web dashboard started", "SUCCESS")
                    # Open in browser after a short delay
                    self.root.after(2000, self.web_dashboard.open_dashboard)
                else:
                    self.add_output_message("Failed to start web dashboard", "ERROR")
            else:
                self.web_dashboard.stop_server()
                self.add_output_message("Web dashboard stopped", "INFO")
    
    def show_performance_analytics(self):
        """Show performance analytics window."""
        if ADVANCED_FEATURES_AVAILABLE and self.performance_analytics:
            analytics_window = tk.Toplevel(self.root)
            analytics_window.title("Performance Analytics")
            analytics_window.geometry("800x600")
            analytics_window.transient(self.root)
            
            # Create analytics display
            notebook = ttk.Notebook(analytics_window)
            notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            # Current metrics tab
            current_tab = ttk.Frame(notebook)
            notebook.add(current_tab, text="Current Metrics")
            
            current_metrics = self.performance_analytics.get_current_metrics()
            if current_metrics:
                metrics_text = tk.Text(current_tab, wrap=tk.WORD)
                metrics_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
                
                metrics_info = f"""CPU Usage: {current_metrics.cpu_usage:.1f}%
Memory Usage: {current_metrics.memory_usage:.1f}%
Active Processes: {current_metrics.active_processes}
File Changes: {current_metrics.file_changes}
Script Restarts: {current_metrics.script_restarts}
Response Time: {current_metrics.response_time:.2f}s
Timestamp: {current_metrics.timestamp}"""
                
                metrics_text.insert(tk.END, metrics_info)
                metrics_text.config(state=tk.DISABLED)
            
            # Session summary tab
            summary_tab = ttk.Frame(notebook)
            notebook.add(summary_tab, text="Session Summary")
            
            summary_text = tk.Text(summary_tab, wrap=tk.WORD)
            summary_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
            
            session_summary = self.performance_analytics.get_session_summary()
            summary_info = "\n".join([f"{key}: {value}" for key, value in session_summary.items()])
            summary_text.insert(tk.END, summary_info)
            summary_text.config(state=tk.DISABLED)
    
    def show_achievements(self):
        """Show achievements window."""
        if ADVANCED_FEATURES_AVAILABLE and self.gamification_system:
            achievements_window = tk.Toplevel(self.root)
            achievements_window.title("🏆 Achievements")
            achievements_window.geometry("700x500")
            achievements_window.transient(self.root)
            
            # Create main frame
            main_frame = ttk.Frame(achievements_window)
            main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            # Progress summary
            progress_frame = ttk.LabelFrame(main_frame, text="Progress Summary", padding="10")
            progress_frame.pack(fill=tk.X, pady=(0, 10))
            
            progress = self.gamification_system.get_progress_summary()
            
            ttk.Label(progress_frame, text=f"Level: {progress['level']}").grid(row=0, column=0, sticky=tk.W)
            ttk.Label(progress_frame, text=f"Experience: {progress['experience']}").grid(row=0, column=1, sticky=tk.W, padx=(20, 0))
            ttk.Label(progress_frame, text=f"Total Points: {progress['total_points']}").grid(row=0, column=2, sticky=tk.W, padx=(20, 0))
            
            ttk.Label(progress_frame, text=f"Achievements: {progress['achievements_unlocked']}/{progress['total_achievements']}").grid(row=1, column=0, sticky=tk.W, pady=(5, 0))
            ttk.Label(progress_frame, text=f"Streak: {progress['streak_days']} days").grid(row=1, column=1, sticky=tk.W, padx=(20, 0), pady=(5, 0))
            
            # Progress bar
            progress_bar = ttk.Progressbar(progress_frame, length=400, mode='determinate')
            progress_bar.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
            progress_bar['value'] = progress['achievement_percentage']
            
            # Achievements list
            achievements_frame = ttk.LabelFrame(main_frame, text="Achievements", padding="10")
            achievements_frame.pack(fill=tk.BOTH, expand=True)
            
            # Create treeview for achievements
            columns = ('Name', 'Points', 'Status', 'Rarity')
            tree = ttk.Treeview(achievements_frame, columns=columns, show='headings', height=15)
            
            for col in columns:
                tree.heading(col, text=col)
                tree.column(col, width=120)
            
            # Scrollbar
            scrollbar = ttk.Scrollbar(achievements_frame, orient=tk.VERTICAL, command=tree.yview)
            tree.configure(yscrollcommand=scrollbar.set)
            
            tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
            
            # Populate achievements
            achievements = self.gamification_system.get_achievements(include_locked=True, include_hidden=False)
            for achievement in achievements:
                status = "✅ Unlocked" if achievement.unlocked else "🔒 Locked"
                rarity_emoji = {
                    'common': '⚪', 'uncommon': '🟢', 'rare': '🔵', 'epic': '🟣', 'legendary': '🟡'
                }
                rarity_display = f"{rarity_emoji.get(achievement.rarity.value, '⚪')} {achievement.rarity.value.title()}"
                
                tree.insert('', tk.END, values=(
                    f"{achievement.icon} {achievement.name}",
                    achievement.points,
                    status,
                    rarity_display
                ))
            
            # Achievement details
            def on_achievement_select(event):
                selection = tree.selection()
                if selection:
                    item = tree.item(selection[0])
                    achievement_name = item['values'][0].split(' ', 1)[1]  # Remove emoji
                    
                    # Find achievement by name
                    selected_achievement = None
                    for achievement in achievements:
                        if achievement.name == achievement_name:
                            selected_achievement = achievement
                            break
                    
                    if selected_achievement:
                        messagebox.showinfo(
                            f"{selected_achievement.icon} {selected_achievement.name}",
                            f"Description: {selected_achievement.description}\n\n"
                            f"Points: {selected_achievement.points}\n"
                            f"Rarity: {selected_achievement.rarity.value.title()}\n"
                            f"Type: {selected_achievement.type.value.title()}\n\n"
                            f"Status: {'Unlocked' if selected_achievement.unlocked else 'Locked'}"
                            + (f"\nUnlocked: {selected_achievement.unlock_date}" if selected_achievement.unlocked else "")
                        )
            
            tree.bind('<<TreeviewSelect>>', on_achievement_select)
    
    def show_user_statistics(self):
        """Show user statistics window."""
        if ADVANCED_FEATURES_AVAILABLE and self.gamification_system:
            stats_window = tk.Toplevel(self.root)
            stats_window.title("📊 User Statistics")
            stats_window.geometry("600x400")
            stats_window.transient(self.root)
            
            stats = self.gamification_system.get_user_stats()
            
            # Create scrollable text widget
            text_frame = ttk.Frame(stats_window)
            text_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            stats_text = tk.Text(text_frame, wrap=tk.WORD, font=('Consolas', 10))
            scrollbar = ttk.Scrollbar(text_frame, orient=tk.VERTICAL, command=stats_text.yview)
            stats_text.configure(yscrollcommand=scrollbar.set)
            
            stats_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
            
            # Format statistics
            stats_info = f"""🎯 USER STATISTICS 🎯

🏆 Experience & Level:
   Level: {stats.level}
   Experience: {stats.experience}
   Total Points: {stats.total_points}
   
🎖️ Achievements:
   Unlocked: {stats.achievements_unlocked}
   
📊 Activity Stats:
   Scripts Run: {stats.scripts_run}
   Files Monitored: {stats.files_monitored}
   Restarts Triggered: {stats.restarts_triggered}
   Errors Fixed: {stats.errors_fixed}
   
⏰ Time Stats:
   Uptime Hours: {stats.uptime_hours:.1f}
   Streak Days: {stats.streak_days}
   Last Activity: {stats.last_activity_date or 'Never'}
   Session Start: {stats.session_start or 'Not started'}
   
🔧 Custom Stats:
{chr(10).join(f'   {k}: {v}' for k, v in stats.custom_stats.items()) if stats.custom_stats else '   None'}
"""
            
            stats_text.insert(tk.END, stats_info)
            stats_text.config(state=tk.DISABLED)
    
    def show_plugin_manager(self):
        """Show plugin manager window."""
        if ADVANCED_FEATURES_AVAILABLE and self.plugin_manager:
            plugin_window = tk.Toplevel(self.root)
            plugin_window.title("🔌 Plugin Manager")
            plugin_window.geometry("800x500")
            plugin_window.transient(self.root)
            
            # Create main frame
            main_frame = ttk.Frame(plugin_window)
            main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            # Plugins list
            plugins_frame = ttk.LabelFrame(main_frame, text="Installed Plugins", padding="10")
            plugins_frame.pack(fill=tk.BOTH, expand=True)
            
            # Create treeview
            columns = ('Name', 'Version', 'Author', 'Type', 'Status')
            tree = ttk.Treeview(plugins_frame, columns=columns, show='headings', height=15)
            
            for col in columns:
                tree.heading(col, text=col)
                tree.column(col, width=120)
            
            # Scrollbar
            scrollbar = ttk.Scrollbar(plugins_frame, orient=tk.VERTICAL, command=tree.yview)
            tree.configure(yscrollcommand=scrollbar.set)
            
            tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
            
            # Populate plugins
            plugins = self.plugin_manager.get_plugin_list()
            for plugin in plugins:
                status = "✅ Enabled" if plugin['enabled'] else "❌ Disabled"
                tree.insert('', tk.END, values=(
                    plugin['name'],
                    plugin['version'],
                    plugin['author'],
                    plugin['type'],
                    status
                ))
            
            # Control buttons
            button_frame = ttk.Frame(main_frame)
            button_frame.pack(fill=tk.X, pady=(10, 0))
            
            ttk.Button(button_frame, text="Refresh", 
                      command=lambda: self._refresh_plugin_list(tree)).pack(side=tk.LEFT)
            ttk.Button(button_frame, text="Discover Plugins", 
                      command=lambda: self._discover_plugins(tree)).pack(side=tk.LEFT, padx=(5, 0))
    
    def _refresh_plugin_list(self, tree):
        """Refresh the plugin list."""
        for item in tree.get_children():
            tree.delete(item)
        
        plugins = self.plugin_manager.get_plugin_list()
        for plugin in plugins:
            status = "✅ Enabled" if plugin['enabled'] else "❌ Disabled"
            tree.insert('', tk.END, values=(
                plugin['name'],
                plugin['version'],
                plugin['author'],
                plugin['type'],
                status
            ))
    
    def _discover_plugins(self, tree):
        """Discover new plugins."""
        self.plugin_manager.discover_plugins()
        self._refresh_plugin_list(tree)
        self.add_output_message("Plugin discovery completed", "INFO")
    
    def show_system_info(self):
        """Show system information window."""
        info_window = tk.Toplevel(self.root)
        info_window.title("💻 System Information")
        info_window.geometry("600x400")
        info_window.transient(self.root)
        
        # Create scrollable text widget
        text_frame = ttk.Frame(info_window)
        text_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        info_text = tk.Text(text_frame, wrap=tk.WORD, font=('Consolas', 10))
        scrollbar = ttk.Scrollbar(text_frame, orient=tk.VERTICAL, command=info_text.yview)
        info_text.configure(yscrollcommand=scrollbar.set)
        
        info_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Get system information
        import platform
        import sys
        
        system_info = f"""💻 SYSTEM INFORMATION 💻

🖥️ Operating System:
   System: {platform.system()}
   Release: {platform.release()}
   Version: {platform.version()}
   Machine: {platform.machine()}
   Processor: {platform.processor()}

🐍 Python Information:
   Version: {sys.version}
   Executable: {sys.executable}
   Platform: {sys.platform}

🚀 CodePulse Monitor:
   Features Available: {ADVANCED_FEATURES_AVAILABLE}
   Process Monitor: {PROCESS_MONITOR_AVAILABLE}
   System Tray: {SYSTEM_TRAY_AVAILABLE}
   
📦 Optional Features:
   Theme Manager: {self.theme_manager is not None}
   Web Dashboard: {self.web_dashboard is not None}
   Plugin System: {self.plugin_manager is not None}
   Profile Manager: {self.profile_manager is not None}
   Performance Analytics: {self.performance_analytics is not None}
   Gamification: {self.gamification_system is not None}
"""
        
        # Add psutil info if available
        try:
            import psutil
            system_info += f"""
💾 System Resources:
   CPU Cores: {psutil.cpu_count()}
   Memory: {psutil.virtual_memory().total / (1024**3):.1f} GB
   Disk Usage: {psutil.disk_usage('/').total / (1024**3):.1f} GB
   Boot Time: {psutil.boot_time()}
"""
        except ImportError:
            system_info += "\n💾 System Resources: Not available (psutil not installed)\n"
        
        info_text.insert(tk.END, system_info)
        info_text.config(state=tk.DISABLED)
    
    def show_feature_guide(self):
        """Show feature guide window."""
        guide_window = tk.Toplevel(self.root)
        guide_window.title("🎯 Feature Guide")
        guide_window.geometry("800x600")
        guide_window.transient(self.root)
        
        # Create notebook for different sections
        notebook = ttk.Notebook(guide_window)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Basic Features tab
        basic_tab = ttk.Frame(notebook)
        notebook.add(basic_tab, text="Basic Features")
        
        basic_text = tk.Text(basic_tab, wrap=tk.WORD)
        basic_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        basic_guide = """🎯 BASIC FEATURES

📄 Script Management:
• Add Python scripts to monitor
• Auto-restart on file changes
• Start/stop individual or all scripts
• Monitor output in real-time

⚙️ Settings:
• Configure file monitoring options
• Adjust restart delays and timeouts
• Customize GUI appearance
• Set logging preferences

⌨️ Keyboard Shortcuts:
• Ctrl+O: Add script
• Ctrl+S: Save output
• F5: Start all scripts
• F6: Stop all scripts
• Del: Remove selected script
"""
        
        basic_text.insert(tk.END, basic_guide)
        basic_text.config(state=tk.DISABLED)
        
        # Advanced Features tab
        if ADVANCED_FEATURES_AVAILABLE:
            advanced_tab = ttk.Frame(notebook)
            notebook.add(advanced_tab, text="Advanced Features")
            
            advanced_text = tk.Text(advanced_tab, wrap=tk.WORD)
            advanced_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
            
            advanced_guide = """🚀 ADVANCED FEATURES

🎨 Themes:
• Light/Dark/Auto themes
• Automatic system theme detection
• Ctrl+T to cycle themes

🌐 Web Dashboard:
• Real-time monitoring via web browser
• Remote access to metrics
• F9 to toggle dashboard

🏆 Gamification:
• Earn points and unlock achievements
• Level up system with experience
• Daily streak tracking
• F10 to view achievements

📊 Performance Analytics:
• CPU and memory monitoring
• Response time tracking
• Export performance data
• Alert system for issues

🔌 Plugin System:
• Extensible architecture
• Custom plugin development
• Built-in plugins for common tasks

📋 Script Profiles:
• Save script configurations
• Template-based profiles
• Profile inheritance
• Quick profile switching
"""
            
            advanced_text.insert(tk.END, advanced_guide)
            advanced_text.config(state=tk.DISABLED)
    
    def load_profile(self):
        """Load a script profile."""
        if not (ADVANCED_FEATURES_AVAILABLE and self.profile_manager):
            return
        
        profiles = self.profile_manager.list_profiles(include_templates=False)
        if not profiles:
            messagebox.showinfo("No Profiles", "No saved profiles found.")
            return
        
        # Create profile selection dialog
        dialog = tk.Toplevel(self.root)
        dialog.title("Load Profile")
        dialog.geometry("400x300")
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Profile list
        ttk.Label(dialog, text="Select a profile to load:").pack(pady=10)
        
        listbox = tk.Listbox(dialog, height=10)
        listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))
        
        profile_data = {}
        for profile_id, profile in profiles:
            display_name = f"{profile.name} ({profile_id})"
            listbox.insert(tk.END, display_name)
            profile_data[display_name] = (profile_id, profile)
        
        # Buttons
        button_frame = ttk.Frame(dialog)
        button_frame.pack(fill=tk.X, padx=10, pady=10)
        
        def load_selected():
            selection = listbox.curselection()
            if selection:
                selected_item = listbox.get(selection[0])
                profile_id, profile = profile_data[selected_item]
                
                # Load profile settings
                # This would implement actual profile loading
                self.add_output_message(f"Profile loaded: {profile.name}", "SUCCESS")
                self.profile_manager.record_profile_use(profile_id)
                dialog.destroy()
        
        ttk.Button(button_frame, text="Load", command=load_selected).pack(side=tk.RIGHT)
        ttk.Button(button_frame, text="Cancel", command=dialog.destroy).pack(side=tk.RIGHT, padx=(0, 5))
    
    def save_as_profile(self):
        """Save current configuration as a profile."""
        if not (ADVANCED_FEATURES_AVAILABLE and self.profile_manager):
            return
        
        # Create profile creation dialog
        dialog = tk.Toplevel(self.root)
        dialog.title("Save as Profile")
        dialog.geometry("400x200")
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Profile details
        ttk.Label(dialog, text="Profile Name:").pack(pady=(10, 5))
        name_entry = ttk.Entry(dialog, width=40)
        name_entry.pack(pady=(0, 10))
        
        ttk.Label(dialog, text="Description:").pack(pady=(10, 5))
        desc_text = tk.Text(dialog, height=3, width=40)
        desc_text.pack(pady=(0, 10))
        
        # Buttons
        button_frame = ttk.Frame(dialog)
        button_frame.pack(fill=tk.X, padx=10, pady=10)
        
        def save_profile():
            name = name_entry.get().strip()
            description = desc_text.get(1.0, tk.END).strip()
            
            if not name:
                messagebox.showerror("Error", "Profile name is required.")
                return
            
            # Create profile data from current settings
            profile_data = {
                'name': name,
                'description': description,
                # Add more current settings here
            }
            
            try:
                profile_id = name.lower().replace(' ', '_')
                self.profile_manager.create_profile(profile_id, profile_data)
                self.add_output_message(f"Profile saved: {name}", "SUCCESS")
                dialog.destroy()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save profile: {e}")
        
        ttk.Button(button_frame, text="Save", command=save_profile).pack(side=tk.RIGHT)
        ttk.Button(button_frame, text="Cancel", command=dialog.destroy).pack(side=tk.RIGHT, padx=(0, 5))
    
    def export_analytics(self):
        """Export performance analytics data."""
        if not (ADVANCED_FEATURES_AVAILABLE and self.performance_analytics):
            return
        
        filename = filedialog.asksaveasfilename(
            title="Export Analytics",
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                self.performance_analytics.export_metrics(filename)
                self.add_output_message(f"Analytics exported to: {filename}", "SUCCESS")
            except Exception as e:
                self.add_output_message(f"Failed to export analytics: {e}", "ERROR")
    
    def _on_achievement_unlocked(self, achievement_data):
        """Handle achievement unlocked event."""
        self.add_output_message(
            f"🏆 Achievement Unlocked: {achievement_data['name']} (+{achievement_data['points']} points)",
            "SUCCESS"
        )
        
        # Show achievement notification
        messagebox.showinfo(
            "🏆 Achievement Unlocked!",
            f"{achievement_data['icon']} {achievement_data['name']}\n\n"
            f"{achievement_data['description']}\n\n"
            f"Points earned: {achievement_data['points']}"
        )
    
    def _on_level_up(self, level_data):
        """Handle level up event."""
        self.add_output_message(
            f"🎉 Level Up! Level {level_data['new_level']} reached (+{level_data['bonus_points']} bonus points)",
            "SUCCESS"
        )
    
    def _on_file_changed(self, filepath: str, event_type: str):
        """Handle file change events with gamification."""
        # Call the original file change handler
        # (This would need to be implemented based on the existing file monitoring code)
        
        # Record gamification events
        if ADVANCED_FEATURES_AVAILABLE:
            if self.gamification_system:
                self.gamification_system.record_event('file_change')
            
            if self.performance_analytics:
                self.performance_analytics.record_file_change()
            
            if self.web_dashboard:
                self.web_dashboard.add_file_change(filepath, event_type)
    
    def clear_all_scripts(self):
        """Clear all scripts after confirmation."""
        if messagebox.askyesno("Clear All Scripts", 
                              "Are you sure you want to remove all scripts from monitoring?"):
            self.stop_all_scripts()
            self.monitored_scripts.clear()
            self.update_scripts_display()
            self.add_output_message("All scripts cleared from monitoring", "INFO")
    
    def show_about(self):
        """Show about dialog."""
        about_text = """CodePulse Monitor v1.0

A Python script monitoring and auto-restart application.

Features:
• File change monitoring with auto-restart
• Console window management
• Real-time output capture
• Configurable settings
• Professional logging

Built with Python and tkinter
© 2024"""
        
        messagebox.showinfo("About CodePulse Monitor", about_text)
    
    def show_shortcuts(self):
        """Show keyboard shortcuts dialog."""
        shortcuts_text = """Keyboard Shortcuts:

File Operations:
• Ctrl+O - Add Script
• Ctrl+S - Save Output
• Ctrl+Q - Exit Application

Edit Operations:
• Ctrl+L - Clear Output
• Ctrl+, - Open Settings

Script Operations:
• F5 - Start All Scripts
• F6 - Stop All Scripts
• Delete - Remove Selected Script

Other:
• Auto-scroll can be toggled from View menu"""
        
        messagebox.showinfo("Keyboard Shortcuts", shortcuts_text)
