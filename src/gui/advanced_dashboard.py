"""
Advanced Dashboard Widget

Comprehensive dashboard showing all advanced features.
"""

import tkinter as tk
from tkinter import ttk
from typing import Dict, Any, Optional
import threading
import time

from utils.logger import get_logger

logger = get_logger(__name__)

try:
    from gui.theme_manager import get_theme_manager
    from utils.performance_analytics import get_performance_analytics
    from utils.gamification import get_gamification_system
    ADVANCED_FEATURES_AVAILABLE = True
except ImportError:
    ADVANCED_FEATURES_AVAILABLE = False

class AdvancedDashboard(ttk.Frame):
    """Advanced dashboard widget with real-time monitoring."""
    
    def __init__(self, parent):
        """Initialize advanced dashboard."""
        super().__init__(parent)
        
        self.parent = parent
        self.update_thread = None
        self.running = False
        
        if ADVANCED_FEATURES_AVAILABLE:
            self.theme_manager = get_theme_manager()
            self.performance_analytics = get_performance_analytics()
            self.gamification_system = get_gamification_system()
        else:
            self.theme_manager = None
            self.performance_analytics = None
            self.gamification_system = None
        
        self.create_widgets()
        self.start_updates()
    
    def create_widgets(self):
        """Create dashboard widgets."""
        # Main container with padding
        main_frame = ttk.Frame(self, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_frame = ttk.Frame(main_frame)
        title_frame.pack(fill=tk.X, pady=(0, 15))
        
        title_label = ttk.Label(title_frame, text="🚀 Advanced Dashboard", 
                               font=('Segoe UI', 14, 'bold'))
        title_label.pack(side=tk.LEFT)
        
        # Refresh button
        refresh_btn = ttk.Button(title_frame, text="🔄 Refresh", 
                                command=self.refresh_data, width=12)
        refresh_btn.pack(side=tk.RIGHT)
        
        # Create notebook for different sections
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Performance tab
        self.create_performance_tab()
        
        # Gamification tab
        self.create_gamification_tab()
        
        # System tab
        self.create_system_tab()
        
        # Real-time tab
        self.create_realtime_tab()
    
    def create_performance_tab(self):
        """Create performance monitoring tab."""
        perf_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(perf_frame, text="📊 Performance")
        
        # Current metrics frame
        current_frame = ttk.LabelFrame(perf_frame, text="Current Metrics", padding="10")
        current_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Metrics display
        metrics_grid = ttk.Frame(current_frame)
        metrics_grid.pack(fill=tk.X)
        
        # CPU Usage
        ttk.Label(metrics_grid, text="CPU Usage:", font=('Segoe UI', 9, 'bold')).grid(
            row=0, column=0, sticky=tk.W, pady=2)
        self.cpu_label = ttk.Label(metrics_grid, text="0.0%")
        self.cpu_label.grid(row=0, column=1, sticky=tk.W, padx=(10, 0), pady=2)
        
        self.cpu_progress = ttk.Progressbar(metrics_grid, length=200, mode='determinate')
        self.cpu_progress.grid(row=0, column=2, sticky=tk.W, padx=(10, 0), pady=2)
        
        # Memory Usage
        ttk.Label(metrics_grid, text="Memory Usage:", font=('Segoe UI', 9, 'bold')).grid(
            row=1, column=0, sticky=tk.W, pady=2)
        self.memory_label = ttk.Label(metrics_grid, text="0.0%")
        self.memory_label.grid(row=1, column=1, sticky=tk.W, padx=(10, 0), pady=2)
        
        self.memory_progress = ttk.Progressbar(metrics_grid, length=200, mode='determinate')
        self.memory_progress.grid(row=1, column=2, sticky=tk.W, padx=(10, 0), pady=2)
        
        # Active Processes
        ttk.Label(metrics_grid, text="Active Processes:", font=('Segoe UI', 9, 'bold')).grid(
            row=2, column=0, sticky=tk.W, pady=2)
        self.processes_label = ttk.Label(metrics_grid, text="0")
        self.processes_label.grid(row=2, column=1, sticky=tk.W, padx=(10, 0), pady=2)
        
        # File Changes
        ttk.Label(metrics_grid, text="File Changes:", font=('Segoe UI', 9, 'bold')).grid(
            row=3, column=0, sticky=tk.W, pady=2)
        self.file_changes_label = ttk.Label(metrics_grid, text="0")
        self.file_changes_label.grid(row=3, column=1, sticky=tk.W, padx=(10, 0), pady=2)
        
        # Response Time
        ttk.Label(metrics_grid, text="Response Time:", font=('Segoe UI', 9, 'bold')).grid(
            row=4, column=0, sticky=tk.W, pady=2)
        self.response_time_label = ttk.Label(metrics_grid, text="0.00s")
        self.response_time_label.grid(row=4, column=1, sticky=tk.W, padx=(10, 0), pady=2)
        
        # Session summary frame
        session_frame = ttk.LabelFrame(perf_frame, text="Session Summary", padding="10")
        session_frame.pack(fill=tk.BOTH, expand=True)
        
        self.session_text = tk.Text(session_frame, height=8, wrap=tk.WORD, font=('Consolas', 9))
        session_scrollbar = ttk.Scrollbar(session_frame, orient=tk.VERTICAL, 
                                         command=self.session_text.yview)
        self.session_text.configure(yscrollcommand=session_scrollbar.set)
        
        self.session_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        session_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def create_gamification_tab(self):
        """Create gamification tab."""
        game_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(game_frame, text="🏆 Achievements")
        
        # User progress frame
        progress_frame = ttk.LabelFrame(game_frame, text="Progress", padding="10")
        progress_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Level and experience
        level_frame = ttk.Frame(progress_frame)
        level_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(level_frame, text="Level:", font=('Segoe UI', 10, 'bold')).pack(side=tk.LEFT)
        self.level_label = ttk.Label(level_frame, text="1", font=('Segoe UI', 12, 'bold'))
        self.level_label.pack(side=tk.LEFT, padx=(5, 20))
        
        ttk.Label(level_frame, text="Experience:", font=('Segoe UI', 10, 'bold')).pack(side=tk.LEFT)
        self.experience_label = ttk.Label(level_frame, text="0", font=('Segoe UI', 12, 'bold'))
        self.experience_label.pack(side=tk.LEFT, padx=(5, 20))
        
        ttk.Label(level_frame, text="Points:", font=('Segoe UI', 10, 'bold')).pack(side=tk.LEFT)
        self.points_label = ttk.Label(level_frame, text="0", font=('Segoe UI', 12, 'bold'))
        self.points_label.pack(side=tk.LEFT, padx=(5, 0))
        
        # Progress bar for next level
        self.level_progress = ttk.Progressbar(progress_frame, length=400, mode='determinate')
        self.level_progress.pack(fill=tk.X, pady=(0, 5))
        
        self.progress_label = ttk.Label(progress_frame, text="Progress to next level")
        self.progress_label.pack()
        
        # Recent achievements
        achievements_frame = ttk.LabelFrame(game_frame, text="Recent Achievements", padding="10")
        achievements_frame.pack(fill=tk.BOTH, expand=True)
        
        # Achievements list
        columns = ('Icon', 'Name', 'Points', 'Date')
        self.achievements_tree = ttk.Treeview(achievements_frame, columns=columns, 
                                             show='headings', height=8)
        
        for col in columns:
            self.achievements_tree.heading(col, text=col)
            self.achievements_tree.column(col, width=80 if col == 'Icon' else 120)
        
        # Scrollbar for achievements
        achievements_scrollbar = ttk.Scrollbar(achievements_frame, orient=tk.VERTICAL, 
                                              command=self.achievements_tree.yview)
        self.achievements_tree.configure(yscrollcommand=achievements_scrollbar.set)
        
        self.achievements_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        achievements_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def create_system_tab(self):
        """Create system information tab."""
        system_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(system_frame, text="💻 System")
        
        # Quick stats frame
        stats_frame = ttk.LabelFrame(system_frame, text="Quick Stats", padding="10")
        stats_frame.pack(fill=tk.X, pady=(0, 10))
        
        stats_grid = ttk.Frame(stats_frame)
        stats_grid.pack(fill=tk.X)
        
        # Uptime
        ttk.Label(stats_grid, text="Session Uptime:", font=('Segoe UI', 9, 'bold')).grid(
            row=0, column=0, sticky=tk.W, pady=2)
        self.uptime_label = ttk.Label(stats_grid, text="0:00:00")
        self.uptime_label.grid(row=0, column=1, sticky=tk.W, padx=(10, 0), pady=2)
        
        # Scripts run
        ttk.Label(stats_grid, text="Scripts Run:", font=('Segoe UI', 9, 'bold')).grid(
            row=1, column=0, sticky=tk.W, pady=2)
        self.scripts_run_label = ttk.Label(stats_grid, text="0")
        self.scripts_run_label.grid(row=1, column=1, sticky=tk.W, padx=(10, 0), pady=2)
        
        # Restarts triggered
        ttk.Label(stats_grid, text="Restarts Triggered:", font=('Segoe UI', 9, 'bold')).grid(
            row=2, column=0, sticky=tk.W, pady=2)
        self.restarts_label = ttk.Label(stats_grid, text="0")
        self.restarts_label.grid(row=2, column=1, sticky=tk.W, padx=(10, 0), pady=2)
        
        # Theme
        ttk.Label(stats_grid, text="Current Theme:", font=('Segoe UI', 9, 'bold')).grid(
            row=3, column=0, sticky=tk.W, pady=2)
        self.theme_label = ttk.Label(stats_grid, text="light")
        self.theme_label.grid(row=3, column=1, sticky=tk.W, padx=(10, 0), pady=2)
        
        # System information text
        info_frame = ttk.LabelFrame(system_frame, text="System Information", padding="10")
        info_frame.pack(fill=tk.BOTH, expand=True)
        
        self.system_text = tk.Text(info_frame, height=10, wrap=tk.WORD, font=('Consolas', 9))
        system_scrollbar = ttk.Scrollbar(info_frame, orient=tk.VERTICAL, 
                                        command=self.system_text.yview)
        self.system_text.configure(yscrollcommand=system_scrollbar.set)
        
        self.system_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        system_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Load initial system info
        self.update_system_info()
    
    def create_realtime_tab(self):
        """Create real-time monitoring tab."""
        realtime_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(realtime_frame, text="⚡ Real-time")
        
        # Control frame
        control_frame = ttk.Frame(realtime_frame)
        control_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.monitoring_var = tk.BooleanVar(value=True)
        monitoring_check = ttk.Checkbutton(control_frame, text="Real-time Monitoring", 
                                          variable=self.monitoring_var,
                                          command=self.toggle_monitoring)
        monitoring_check.pack(side=tk.LEFT)
        
        update_interval_frame = ttk.Frame(control_frame)
        update_interval_frame.pack(side=tk.RIGHT)
        
        ttk.Label(update_interval_frame, text="Update Interval:").pack(side=tk.LEFT, padx=(0, 5))
        self.interval_var = tk.StringVar(value="1.0")
        interval_spin = ttk.Spinbox(update_interval_frame, from_=0.5, to=10.0, increment=0.5,
                                   textvariable=self.interval_var, width=8)
        interval_spin.pack(side=tk.LEFT, padx=(0, 5))
        ttk.Label(update_interval_frame, text="seconds").pack(side=tk.LEFT)
        
        # Real-time log
        log_frame = ttk.LabelFrame(realtime_frame, text="Activity Log", padding="10")
        log_frame.pack(fill=tk.BOTH, expand=True)
        
        self.realtime_text = tk.Text(log_frame, height=15, wrap=tk.WORD, font=('Consolas', 9))
        realtime_scrollbar = ttk.Scrollbar(log_frame, orient=tk.VERTICAL, 
                                          command=self.realtime_text.yview)
        self.realtime_text.configure(yscrollcommand=realtime_scrollbar.set)
        
        self.realtime_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        realtime_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Auto-scroll to bottom
        self.realtime_text.config(state=tk.DISABLED)
    
    def start_updates(self):
        """Start the update thread."""
        if not self.running:
            self.running = True
            self.update_thread = threading.Thread(target=self.update_loop, daemon=True)
            self.update_thread.start()
    
    def stop_updates(self):
        """Stop the update thread."""
        self.running = False
    
    def update_loop(self):
        """Main update loop running in separate thread."""
        while self.running:
            try:
                if self.monitoring_var.get():
                    # Schedule UI updates on main thread
                    self.after_idle(self.update_performance_data)
                    self.after_idle(self.update_gamification_data)
                    self.after_idle(self.update_system_data)
                
                # Wait for next update
                interval = float(self.interval_var.get())
                time.sleep(interval)
                
            except Exception as e:
                logger.error(f"Error in dashboard update loop: {e}")
                time.sleep(5.0)  # Wait longer on error
    
    def update_performance_data(self):
        """Update performance data."""
        if not (ADVANCED_FEATURES_AVAILABLE and self.performance_analytics):
            return
        
        try:
            current_metrics = self.performance_analytics.get_current_metrics()
            if current_metrics:
                # Update current metrics
                self.cpu_label.config(text=f"{current_metrics.cpu_usage:.1f}%")
                self.cpu_progress['value'] = current_metrics.cpu_usage
                
                self.memory_label.config(text=f"{current_metrics.memory_usage:.1f}%")
                self.memory_progress['value'] = current_metrics.memory_usage
                
                self.processes_label.config(text=str(current_metrics.active_processes))
                self.file_changes_label.config(text=str(current_metrics.file_changes))
                self.response_time_label.config(text=f"{current_metrics.response_time:.2f}s")
            
            # Update session summary
            session_summary = self.performance_analytics.get_session_summary()
            if session_summary:
                summary_text = "SESSION SUMMARY\\n\\n"
                for key, value in session_summary.items():
                    if isinstance(value, float):
                        summary_text += f"{key.replace('_', ' ').title()}: {value:.2f}\\n"
                    else:
                        summary_text += f"{key.replace('_', ' ').title()}: {value}\\n"
                
                self.session_text.config(state=tk.NORMAL)
                self.session_text.delete(1.0, tk.END)
                self.session_text.insert(1.0, summary_text)
                self.session_text.config(state=tk.DISABLED)
            
        except Exception as e:
            logger.error(f"Error updating performance data: {e}")
    
    def update_gamification_data(self):
        """Update gamification data."""
        if not (ADVANCED_FEATURES_AVAILABLE and self.gamification_system):
            return
        
        try:
            progress = self.gamification_system.get_progress_summary()
            
            # Update progress display
            self.level_label.config(text=str(progress['level']))
            self.experience_label.config(text=str(progress['experience']))
            self.points_label.config(text=str(progress['total_points']))
            
            # Update level progress bar
            next_level_exp = progress.get('next_level_exp', 0)
            if next_level_exp > 0:
                progress_percentage = (progress['experience'] / next_level_exp) * 100
                self.level_progress['value'] = min(progress_percentage, 100)
                self.progress_label.config(
                    text=f"Progress to Level {progress['level'] + 1}: "
                         f"{progress['experience']}/{next_level_exp} XP"
                )
            else:
                self.level_progress['value'] = 100
                self.progress_label.config(text="Max level reached!")
            
            # Update recent achievements
            achievements = self.gamification_system.get_achievements(include_locked=False)
            recent_achievements = [a for a in achievements if a.unlocked][-10:]  # Last 10
            
            # Clear and repopulate achievements tree
            for item in self.achievements_tree.get_children():
                self.achievements_tree.delete(item)
            
            for achievement in reversed(recent_achievements):  # Most recent first
                unlock_date = achievement.unlock_date or "Unknown"
                if unlock_date != "Unknown":
                    from datetime import datetime
                    try:
                        date_obj = datetime.fromisoformat(unlock_date.replace('Z', '+00:00'))
                        unlock_date = date_obj.strftime('%Y-%m-%d')
                    except:
                        pass
                
                self.achievements_tree.insert('', tk.END, values=(
                    achievement.icon,
                    achievement.name,
                    achievement.points,
                    unlock_date
                ))
            
        except Exception as e:
            logger.error(f"Error updating gamification data: {e}")
    
    def update_system_data(self):
        """Update system data."""
        try:
            if ADVANCED_FEATURES_AVAILABLE and self.gamification_system:
                stats = self.gamification_system.get_user_stats()
                
                # Calculate uptime
                if stats.session_start:
                    from datetime import datetime
                    start_time = datetime.fromisoformat(stats.session_start)
                    uptime = datetime.now() - start_time
                    hours, remainder = divmod(int(uptime.total_seconds()), 3600)
                    minutes, seconds = divmod(remainder, 60)
                    uptime_str = f"{hours}:{minutes:02d}:{seconds:02d}"
                    self.uptime_label.config(text=uptime_str)
                
                self.scripts_run_label.config(text=str(stats.scripts_run))
                self.restarts_label.config(text=str(stats.restarts_triggered))
            
            if ADVANCED_FEATURES_AVAILABLE and self.theme_manager:
                self.theme_label.config(text=self.theme_manager.current_theme)
            
        except Exception as e:
            logger.error(f"Error updating system data: {e}")
    
    def update_system_info(self):
        """Update system information."""
        try:
            import platform
            import sys
            
            system_info = f"""Operating System: {platform.system()} {platform.release()}
Machine: {platform.machine()}
Processor: {platform.processor()}
Python Version: {sys.version.split()[0]}
Python Executable: {sys.executable}

Advanced Features: {ADVANCED_FEATURES_AVAILABLE}
Theme Manager: {self.theme_manager is not None}
Performance Analytics: {self.performance_analytics is not None}
Gamification: {self.gamification_system is not None}
"""
            
            # Add psutil info if available
            try:
                import psutil
                system_info += f"""
System Resources:
CPU Cores: {psutil.cpu_count()}
Memory Total: {psutil.virtual_memory().total / (1024**3):.1f} GB
Memory Available: {psutil.virtual_memory().available / (1024**3):.1f} GB
"""
            except ImportError:
                system_info += "\\nSystem Resources: Not available (psutil not installed)"
            
            self.system_text.config(state=tk.NORMAL)
            self.system_text.delete(1.0, tk.END)
            self.system_text.insert(1.0, system_info)
            self.system_text.config(state=tk.DISABLED)
            
        except Exception as e:
            logger.error(f"Error updating system info: {e}")
    
    def toggle_monitoring(self):
        """Toggle real-time monitoring."""
        if self.monitoring_var.get():
            self.log_realtime_message("✅ Real-time monitoring enabled")
        else:
            self.log_realtime_message("⏸️ Real-time monitoring paused")
    
    def log_realtime_message(self, message: str):
        """Add a message to the real-time log."""
        try:
            from datetime import datetime
            timestamp = datetime.now().strftime('%H:%M:%S')
            log_message = f"[{timestamp}] {message}\\n"
            
            self.realtime_text.config(state=tk.NORMAL)
            self.realtime_text.insert(tk.END, log_message)
            
            # Keep only last 1000 lines
            lines = self.realtime_text.get(1.0, tk.END).split('\\n')
            if len(lines) > 1000:
                self.realtime_text.delete(1.0, f"{len(lines) - 1000}.0")
            
            # Auto-scroll to bottom
            self.realtime_text.see(tk.END)
            self.realtime_text.config(state=tk.DISABLED)
            
        except Exception as e:
            logger.error(f"Error logging realtime message: {e}")
    
    def refresh_data(self):
        """Manually refresh all data."""
        self.log_realtime_message("🔄 Manual refresh triggered")
        self.update_performance_data()
        self.update_gamification_data()
        self.update_system_data()
        self.update_system_info()
    
    def destroy(self):
        """Clean up when widget is destroyed."""
        self.stop_updates()
        super().destroy()
