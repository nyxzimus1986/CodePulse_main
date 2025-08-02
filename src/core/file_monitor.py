"""
File Monitor Module

Uses watchdog to monitor Python files for changes and trigger reloads.
"""

import os
import time
from pathlib import Path
from typing import List, Callable, Optional
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler, FileModifiedEvent

from utils.logger import get_logger

logger = get_logger(__name__)

class PythonFileHandler(FileSystemEventHandler):
    """Handler for Python file system events."""
    
    def __init__(self, callback: Callable[[str], None]):
        """
        Initialize the handler.
        
        Args:
            callback: Function to call when a Python file is modified
        """
        super().__init__()
        self.callback = callback
        self._last_modified = {}
        self._debounce_time = 1.0  # Seconds to wait before processing duplicate events
    
    def on_modified(self, event):
        """Handle file modification events."""
        if event.is_directory:
            return
            
        file_path = event.src_path
        
        # Only process Python files
        if not file_path.endswith('.py'):
            return
            
        # Debounce rapid file changes
        current_time = time.time()
        if file_path in self._last_modified:
            if current_time - self._last_modified[file_path] < self._debounce_time:
                return
                
        self._last_modified[file_path] = current_time
        
        logger.info(f"Python file modified: {file_path}")
        self.callback(file_path)

class FileMonitor:
    """Monitor Python files for changes."""
    
    def __init__(self, callback: Callable[[str], None]):
        """
        Initialize the file monitor.
        
        Args:
            callback: Function to call when a Python file is modified
        """
        self.callback = callback
        self.observer = Observer()
        self.watched_paths: List[str] = []
        self.handler = PythonFileHandler(callback)
        self._running = False
    
    def add_watch_path(self, path: str, recursive: bool = True) -> bool:
        """
        Add a path to monitor.
        
        Args:
            path: Directory or file path to monitor
            recursive: Whether to monitor subdirectories
            
        Returns:
            True if path was added successfully
        """
        try:
            path_obj = Path(path)
            
            if not path_obj.exists():
                logger.error(f"Path does not exist: {path}")
                return False
                
            if path_obj.is_file():
                # Monitor the parent directory for single files
                watch_path = str(path_obj.parent)
            else:
                watch_path = str(path_obj)
            
            if watch_path not in self.watched_paths:
                self.observer.schedule(
                    self.handler, 
                    watch_path, 
                    recursive=recursive
                )
                self.watched_paths.append(watch_path)
                logger.info(f"Added watch path: {watch_path} (recursive={recursive})")
                
            return True
            
        except Exception as e:
            logger.error(f"Failed to add watch path {path}: {str(e)}")
            return False
    
    def remove_watch_path(self, path: str) -> bool:
        """
        Remove a path from monitoring.
        
        Args:
            path: Path to stop monitoring
            
        Returns:
            True if path was removed successfully
        """
        try:
            if path in self.watched_paths:
                # Note: watchdog doesn't provide easy way to remove specific paths
                # We would need to track watch handles, for now just log
                self.watched_paths.remove(path)
                logger.info(f"Removed watch path: {path}")
                return True
            return False
            
        except Exception as e:
            logger.error(f"Failed to remove watch path {path}: {str(e)}")
            return False
    
    def start(self) -> bool:
        """
        Start monitoring files.
        
        Returns:
            True if monitoring started successfully
        """
        try:
            if not self._running:
                self.observer.start()
                self._running = True
                logger.info("File monitoring started")
                return True
            return False
            
        except Exception as e:
            logger.error(f"Failed to start file monitoring: {str(e)}")
            return False
    
    def stop(self) -> bool:
        """
        Stop monitoring files.
        
        Returns:
            True if monitoring stopped successfully
        """
        try:
            if self._running:
                self.observer.stop()
                self.observer.join()
                self._running = False
                logger.info("File monitoring stopped")
                return True
            return False
            
        except Exception as e:
            logger.error(f"Failed to stop file monitoring: {str(e)}")
            return False
    
    def is_running(self) -> bool:
        """Check if monitoring is currently running."""
        return self._running
    
    def get_watched_paths(self) -> List[str]:
        """Get list of currently watched paths."""
        return self.watched_paths.copy()
