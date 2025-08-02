"""
Process Manager Module

Manages the execution and reloading of Python scripts.
"""

import os
import sys
import subprocess
import signal
import time
from pathlib import Path
from typing import Optional, Dict, List
import psutil

from utils.logger import get_logger

logger = get_logger(__name__)

class ProcessManager:
    """Manages Python script processes and reloading."""
    
    def __init__(self):
        """Initialize the process manager."""
        self.processes: Dict[str, subprocess.Popen] = {}
        self.script_configs: Dict[str, Dict] = {}
    
    def add_script(self, script_path: str, args: List[str] = None, 
                   working_dir: str = None, env_vars: Dict[str, str] = None) -> bool:
        """
        Add a script to be managed.
        
        Args:
            script_path: Path to the Python script
            args: Command line arguments for the script
            working_dir: Working directory for the script
            env_vars: Environment variables for the script
            
        Returns:
            True if script was added successfully
        """
        try:
            script_path = os.path.abspath(script_path)
            
            if not os.path.exists(script_path):
                logger.error(f"Script does not exist: {script_path}")
                return False
            
            if not script_path.endswith('.py'):
                logger.error(f"Not a Python script: {script_path}")
                return False
            
            # Store script configuration
            self.script_configs[script_path] = {
                'args': args or [],
                'working_dir': working_dir or os.path.dirname(script_path),
                'env_vars': env_vars or {}
            }
            
            logger.info(f"Added script: {script_path}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to add script {script_path}: {str(e)}")
            return False
    
    def remove_script(self, script_path: str) -> bool:
        """
        Remove a script from management.
        
        Args:
            script_path: Path to the script to remove
            
        Returns:
            True if script was removed successfully
        """
        try:
            script_path = os.path.abspath(script_path)
            
            # Stop the process if running
            self.stop_script(script_path)
            
            # Remove from configurations
            if script_path in self.script_configs:
                del self.script_configs[script_path]
                logger.info(f"Removed script: {script_path}")
                return True
                
            return False
            
        except Exception as e:
            logger.error(f"Failed to remove script {script_path}: {str(e)}")
            return False
    
    def start_script(self, script_path: str, show_console: bool = True) -> bool:
        """
        Start a managed script.
        
        Args:
            script_path: Path to the script to start
            show_console: If True, allows console window to appear; if False, captures output
            
        Returns:
            True if script started successfully
        """
        try:
            script_path = os.path.abspath(script_path)
            
            if script_path not in self.script_configs:
                logger.error(f"Script not managed: {script_path}")
                return False
            
            # Stop existing process if running
            if script_path in self.processes:
                self.stop_script(script_path)
            
            # Get script configuration
            config = self.script_configs[script_path]
            
            # Find Python executable (handle PyInstaller case)
            python_exe = self._find_python_executable()
            if not python_exe:
                logger.error("Could not find Python executable to run scripts")
                return False
            
            # Build command
            cmd = [python_exe, script_path] + config['args']
            
            # Setup environment
            env = os.environ.copy()
            env.update(config['env_vars'])
            
            # Configure console visibility
            if show_console:
                # Allow console window to appear and don't capture output
                creation_flags = subprocess.CREATE_NEW_CONSOLE if sys.platform == 'win32' else 0
                process = subprocess.Popen(
                    cmd,
                    cwd=config['working_dir'],
                    env=env,
                    creationflags=creation_flags
                )
            else:
                # Capture output and explicitly prevent console window
                creation_flags = subprocess.CREATE_NO_WINDOW if sys.platform == 'win32' else 0
                process = subprocess.Popen(
                    cmd,
                    cwd=config['working_dir'],
                    env=env,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                    bufsize=1,
                    universal_newlines=True,
                    creationflags=creation_flags
                )
            
            self.processes[script_path] = process
            logger.info(f"Started script: {script_path} (PID: {process.pid}, Console: {'Visible' if show_console else 'Hidden'})")
            return True
            
        except Exception as e:
            logger.error(f"Failed to start script {script_path}: {str(e)}")
            return False
    
    def _find_python_executable(self) -> Optional[str]:
        """
        Find the Python executable to use for running scripts.
        Handles both development and PyInstaller executable environments.
        
        Returns:
            Path to Python executable, or None if not found
        """
        # If running from PyInstaller, sys.executable points to our .exe
        # We need to find the actual Python interpreter
        if hasattr(sys, '_MEIPASS'):
            # Running as PyInstaller executable - find Python in PATH or common locations
            import shutil
            
            # Try to find python in PATH first
            python_exe = shutil.which('python')
            if python_exe:
                return python_exe
            
            # Try common Python installation paths
            common_paths = [
                r'C:\Python\python.exe',
                r'C:\Python39\python.exe',
                r'C:\Python310\python.exe',
                r'C:\Python311\python.exe',
                r'C:\Python312\python.exe',
                r'C:\Python313\python.exe',
                os.path.expanduser(r'~\AppData\Local\Programs\Python\Python39\python.exe'),
                os.path.expanduser(r'~\AppData\Local\Programs\Python\Python310\python.exe'),
                os.path.expanduser(r'~\AppData\Local\Programs\Python\Python311\python.exe'),
                os.path.expanduser(r'~\AppData\Local\Programs\Python\Python312\python.exe'),
                os.path.expanduser(r'~\AppData\Local\Programs\Python\Python313\python.exe'),
            ]
            
            for path in common_paths:
                if os.path.exists(path):
                    return path
            
            # Last resort - try py launcher (Windows)
            py_exe = shutil.which('py')
            if py_exe:
                return py_exe
            
            return None
        else:
            # Running in development - use current Python
            return sys.executable
    
    def stop_script(self, script_path: str) -> bool:
        """
        Stop a running script.
        
        Args:
            script_path: Path to the script to stop
            
        Returns:
            True if script stopped successfully
        """
        try:
            script_path = os.path.abspath(script_path)
            
            if script_path not in self.processes:
                return True  # Already stopped
            
            process = self.processes[script_path]
            
            if process.poll() is None:  # Process is still running
                # Try graceful termination first
                try:
                    if sys.platform == "win32":
                        process.terminate()
                    else:
                        process.send_signal(signal.SIGTERM)
                    
                    # Wait for graceful shutdown
                    try:
                        process.wait(timeout=5)
                    except subprocess.TimeoutExpired:
                        # Force kill if graceful shutdown failed
                        process.kill()
                        process.wait()
                        
                except Exception:
                    # Force kill as fallback
                    process.kill()
                    process.wait()
            
            del self.processes[script_path]
            logger.info(f"Stopped script: {script_path}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to stop script {script_path}: {str(e)}")
            return False
    
    def restart_script(self, script_path: str, show_console: bool = True) -> bool:
        """
        Restart a managed script.
        
        Args:
            script_path: Path to the script to restart
            show_console: If True, allows console window to appear; if False, captures output
            
        Returns:
            True if script restarted successfully
        """
        logger.info(f"Restarting script: {script_path}")
        
        # Stop then start
        self.stop_script(script_path)
        time.sleep(0.5)  # Brief pause between stop and start
        return self.start_script(script_path, show_console)
    
    def is_script_running(self, script_path: str) -> bool:
        """
        Check if a script is currently running.
        
        Args:
            script_path: Path to the script to check
            
        Returns:
            True if script is running
        """
        script_path = os.path.abspath(script_path)
        
        if script_path not in self.processes:
            return False
        
        process = self.processes[script_path]
        return process.poll() is None
    
    def get_script_status(self, script_path: str) -> Dict:
        """
        Get status information for a script.
        
        Args:
            script_path: Path to the script
            
        Returns:
            Dictionary with status information
        """
        script_path = os.path.abspath(script_path)
        
        status = {
            'managed': script_path in self.script_configs,
            'running': False,
            'pid': None,
            'cpu_percent': 0.0,
            'memory_mb': 0.0
        }
        
        if script_path in self.processes:
            process = self.processes[script_path]
            status['running'] = process.poll() is None
            
            if status['running']:
                status['pid'] = process.pid
                
                try:
                    # Get process info using psutil
                    ps_process = psutil.Process(process.pid)
                    status['cpu_percent'] = ps_process.cpu_percent()
                    status['memory_mb'] = ps_process.memory_info().rss / 1024 / 1024
                except:
                    pass  # Process might have just terminated
        
        return status
    
    def get_managed_scripts(self) -> List[str]:
        """Get list of all managed scripts."""
        return list(self.script_configs.keys())
    
    def stop_all_scripts(self) -> bool:
        """
        Stop all running scripts.
        
        Returns:
            True if all scripts stopped successfully
        """
        success = True
        for script_path in list(self.processes.keys()):
            if not self.stop_script(script_path):
                success = False
        return success
    
    def get_process_info(self) -> Dict[str, Dict]:
        """
        Get information about all managed processes.
        
        Returns:
            Dictionary mapping script names to process info
        """
        process_info = {}
        
        for script_path, process in self.processes.items():
            script_name = os.path.basename(script_path)
            
            info = {
                'script_path': script_path,
                'process': process,
                'config': self.script_configs.get(script_path, {})
            }
            
            if process and process.poll() is None:
                try:
                    # Get process stats using psutil
                    ps_process = psutil.Process(process.pid)
                    info.update({
                        'pid': process.pid,
                        'status': 'running',
                        'cpu_percent': ps_process.cpu_percent(),
                        'memory_mb': ps_process.memory_info().rss / 1024 / 1024,
                        'create_time': ps_process.create_time()
                    })
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    info.update({
                        'pid': process.pid,
                        'status': 'unknown',
                        'cpu_percent': 0.0,
                        'memory_mb': 0.0
                    })
            else:
                info.update({
                    'pid': None,
                    'status': 'stopped',
                    'cpu_percent': 0.0,
                    'memory_mb': 0.0
                })
            
            process_info[script_name] = info
        
        return process_info
    
    def cleanup(self):
        """Clean up all processes and resources."""
        logger.info("Cleaning up process manager")
        self.stop_all_scripts()
