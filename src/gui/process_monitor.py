"""
Process Monitor Widget

Shows real-time process information and system resources.
"""

import tkinter as tk
from tkinter import ttk
import psutil
import threading
import time
from typing import Dict, List

from utils.logger import get_logger

logger = get_logger(__name__)

class ProcessMonitorWidget:
    """Widget for monitoring process information."""
    
    def __init__(self, parent, process_manager):
        """Initialize the process monitor widget."""
        self.parent = parent
        self.process_manager = process_manager
        self.is_monitoring = False
        self.monitor_thread = None
        
        # Create the widget
        self.frame = ttk.LabelFrame(parent, text="Process Monitor", padding="5")
        self.create_widgets()
        
        # Start monitoring
        self.start_monitoring()
    
    def create_widgets(self):
        """Create the monitoring widgets."""
        # System info
        system_frame = ttk.Frame(self.frame)
        system_frame.pack(fill=tk.X, pady=(0, 5))
        
        ttk.Label(system_frame, text="System CPU:").pack(side=tk.LEFT)
        self.cpu_var = tk.StringVar(value="0%")
        ttk.Label(system_frame, textvariable=self.cpu_var, 
                 foreground="blue").pack(side=tk.LEFT, padx=(5, 15))
        
        ttk.Label(system_frame, text="Memory:").pack(side=tk.LEFT)
        self.memory_var = tk.StringVar(value="0%")
        ttk.Label(system_frame, textvariable=self.memory_var,
                 foreground="green").pack(side=tk.LEFT, padx=(5, 0))
        
        # Process list with scrollbar
        list_frame = ttk.Frame(self.frame)
        list_frame.pack(fill=tk.BOTH, expand=True)
        
        # Treeview for process information
        columns = ('PID', 'Name', 'Status', 'CPU%', 'Memory')
        self.process_tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=6)
        
        # Configure columns
        self.process_tree.heading('PID', text='PID')
        self.process_tree.heading('Name', text='Script Name')
        self.process_tree.heading('Status', text='Status')
        self.process_tree.heading('CPU%', text='CPU%')
        self.process_tree.heading('Memory', text='Memory (MB)')
        
        self.process_tree.column('PID', width=60, anchor=tk.CENTER)
        self.process_tree.column('Name', width=150, anchor=tk.W)
        self.process_tree.column('Status', width=80, anchor=tk.CENTER)
        self.process_tree.column('CPU%', width=60, anchor=tk.CENTER)
        self.process_tree.column('Memory', width=80, anchor=tk.CENTER)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.process_tree.yview)
        self.process_tree.configure(yscrollcommand=scrollbar.set)
        
        self.process_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Control buttons
        button_frame = ttk.Frame(self.frame)
        button_frame.pack(fill=tk.X, pady=(5, 0))
        
        ttk.Button(button_frame, text="Refresh", 
                  command=self.refresh_processes).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(button_frame, text="Kill Selected", 
                  command=self.kill_selected_process).pack(side=tk.LEFT)
        
        # Status
        self.status_var = tk.StringVar(value="Monitoring...")
        ttk.Label(button_frame, textvariable=self.status_var,
                 font=('TkDefaultFont', 8)).pack(side=tk.RIGHT)
    
    def start_monitoring(self):
        """Start process monitoring in background thread."""
        if not self.is_monitoring:
            self.is_monitoring = True
            self.monitor_thread = threading.Thread(target=self._monitor_loop, daemon=True)
            self.monitor_thread.start()
    
    def stop_monitoring(self):
        """Stop process monitoring."""
        self.is_monitoring = False
    
    def _monitor_loop(self):
        """Background monitoring loop."""
        while self.is_monitoring:
            try:
                # Update system stats
                cpu_percent = psutil.cpu_percent(interval=0.1)
                memory = psutil.virtual_memory()
                
                self.parent.after(0, self._update_system_stats, cpu_percent, memory.percent)
                
                # Update process list every 2 seconds
                self.parent.after(0, self.refresh_processes)
                
                time.sleep(2)
                
            except Exception as e:
                logger.error(f"Error in process monitoring: {e}")
                time.sleep(5)
    
    def _update_system_stats(self, cpu_percent, memory_percent):
        """Update system statistics display."""
        self.cpu_var.set(f"{cpu_percent:.1f}%")
        self.memory_var.set(f"{memory_percent:.1f}%")
    
    def refresh_processes(self):
        """Refresh the process list."""
        try:
            # Clear existing items
            for item in self.process_tree.get_children():
                self.process_tree.delete(item)
            
            # Get managed processes
            managed_processes = self.process_manager.get_process_info()
            
            for script_name, info in managed_processes.items():
                if info.get('process') and info['process'].poll() is None:
                    try:
                        # Get process object
                        pid = info['process'].pid
                        process = psutil.Process(pid)
                        
                        # Get process stats
                        cpu_percent = process.cpu_percent()
                        memory_info = process.memory_info()
                        memory_mb = memory_info.rss / 1024 / 1024
                        status = process.status()
                        
                        # Insert into tree
                        self.process_tree.insert('', tk.END, values=(
                            pid,
                            script_name,
                            status.upper(),
                            f"{cpu_percent:.1f}%",
                            f"{memory_mb:.1f}"
                        ))
                        
                    except (psutil.NoSuchProcess, psutil.AccessDenied):
                        # Process ended or access denied
                        continue
            
            self.status_var.set(f"Updated: {time.strftime('%H:%M:%S')}")
            
        except Exception as e:
            logger.error(f"Error refreshing processes: {e}")
            self.status_var.set("Error updating")
    
    def kill_selected_process(self):
        """Kill the selected process."""
        selection = self.process_tree.selection()
        if not selection:
            return
        
        item = self.process_tree.item(selection[0])
        pid = int(item['values'][0])
        script_name = item['values'][1]
        
        if tk.messagebox.askyesno("Kill Process", 
                                 f"Kill process {script_name} (PID: {pid})?"):
            try:
                process = psutil.Process(pid)
                process.terminate()
                self.refresh_processes()
                
            except (psutil.NoSuchProcess, psutil.AccessDenied) as e:
                tk.messagebox.showerror("Error", f"Failed to kill process: {e}")
    
    def get_widget(self):
        """Return the main widget frame."""
        return self.frame
