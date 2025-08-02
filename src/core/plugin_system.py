"""
Plugin System Module

Extensible plugin architecture for CodePulse Monitor.
"""

import os
import sys
import importlib
import importlib.util
import inspect
from abc import ABC, abstractmethod
from typing import Dict, List, Any, Optional, Callable, Type
from dataclasses import dataclass
from pathlib import Path
import json
import traceback

from utils.logger import get_logger

logger = get_logger(__name__)

@dataclass
class PluginInfo:
    """Plugin information metadata."""
    name: str
    version: str
    description: str
    author: str
    website: str = ""
    license: str = ""
    dependencies: List[str] = None
    api_version: str = "1.0"
    enabled: bool = True
    
    def __post_init__(self):
        if self.dependencies is None:
            self.dependencies = []

class PluginBase(ABC):
    """Base class for all plugins."""
    
    def __init__(self):
        self.info: PluginInfo = None
        self.manager: 'PluginManager' = None
        self.enabled = True
        self._event_handlers = {}
    
    @abstractmethod
    def initialize(self) -> bool:
        """Initialize the plugin. Return True on success."""
        pass
    
    @abstractmethod
    def cleanup(self):
        """Cleanup plugin resources."""
        pass
    
    def get_info(self) -> PluginInfo:
        """Get plugin information."""
        return self.info
    
    def on_event(self, event_name: str, handler: Callable):
        """Register an event handler."""
        if event_name not in self._event_handlers:
            self._event_handlers[event_name] = []
        self._event_handlers[event_name].append(handler)
    
    def emit_event(self, event_name: str, *args, **kwargs):
        """Emit an event to registered handlers."""
        if self.manager:
            self.manager.emit_event(event_name, *args, **kwargs)
    
    def get_config(self) -> Dict[str, Any]:
        """Get plugin configuration."""
        if self.manager:
            return self.manager.get_plugin_config(self.info.name)
        return {}
    
    def set_config(self, config: Dict[str, Any]):
        """Set plugin configuration."""
        if self.manager:
            self.manager.set_plugin_config(self.info.name, config)

class FileMonitorPlugin(PluginBase):
    """Base class for file monitoring plugins."""
    
    def on_file_changed(self, filepath: str, event_type: str):
        """Called when a file changes."""
        pass
    
    def on_file_created(self, filepath: str):
        """Called when a file is created."""
        pass
    
    def on_file_deleted(self, filepath: str):
        """Called when a file is deleted."""
        pass
    
    def on_file_moved(self, src_path: str, dest_path: str):
        """Called when a file is moved."""
        pass

class ProcessPlugin(PluginBase):
    """Base class for process management plugins."""
    
    def before_process_start(self, script_path: str, args: List[str]) -> bool:
        """Called before starting a process. Return False to cancel."""
        return True
    
    def after_process_start(self, process_id: int, script_path: str):
        """Called after starting a process."""
        pass
    
    def before_process_stop(self, process_id: int) -> bool:
        """Called before stopping a process. Return False to cancel."""
        return True
    
    def after_process_stop(self, process_id: int, exit_code: int):
        """Called after stopping a process."""
        pass

class UIPlugin(PluginBase):
    """Base class for UI enhancement plugins."""
    
    def create_menu_items(self) -> List[Dict[str, Any]]:
        """Return menu items to add to the application."""
        return []
    
    def create_toolbar_items(self) -> List[Dict[str, Any]]:
        """Return toolbar items to add to the application."""
        return []
    
    def create_status_widgets(self) -> List[Any]:
        """Return status bar widgets to add to the application."""
        return []
    
    def create_tabs(self) -> List[Dict[str, Any]]:
        """Return tabs to add to the main interface."""
        return []

class NotificationPlugin(PluginBase):
    """Base class for notification plugins."""
    
    def send_notification(self, title: str, message: str, severity: str = "info"):
        """Send a notification."""
        pass
    
    def on_script_restart(self, script_path: str):
        """Called when a script restarts."""
        pass
    
    def on_error(self, error_message: str, script_path: str = None):
        """Called when an error occurs."""
        pass

class PluginManager:
    """Plugin system manager."""
    
    def __init__(self, plugins_dir: str = None):
        """Initialize plugin manager."""
        if plugins_dir is None:
            plugins_dir = os.path.join(os.path.dirname(__file__), '..', '..', 'plugins')
        
        self.plugins_dir = Path(plugins_dir)
        self.plugins_dir.mkdir(parents=True, exist_ok=True)
        
        self.plugins: Dict[str, PluginBase] = {}
        self.plugin_configs: Dict[str, Dict[str, Any]] = {}
        self.event_handlers: Dict[str, List[Callable]] = {}
        
        self._load_plugin_configs()
        self._create_builtin_plugins()
    
    def _load_plugin_configs(self):
        """Load plugin configurations."""
        config_file = self.plugins_dir / 'plugin_configs.json'
        if config_file.exists():
            try:
                with open(config_file, 'r') as f:
                    self.plugin_configs = json.load(f)
            except Exception as e:
                logger.error(f"Failed to load plugin configs: {e}")
    
    def _save_plugin_configs(self):
        """Save plugin configurations."""
        config_file = self.plugins_dir / 'plugin_configs.json'
        try:
            with open(config_file, 'w') as f:
                json.dump(self.plugin_configs, f, indent=2)
        except Exception as e:
            logger.error(f"Failed to save plugin configs: {e}")
    
    def _create_builtin_plugins(self):
        """Create and register builtin plugins."""
        # Performance monitoring plugin
        try:
            performance_plugin = PerformanceMonitorPlugin()
            self.register_plugin('performance_monitor', performance_plugin)
        except Exception as e:
            logger.error(f"Failed to create performance monitor plugin: {e}")
        
        # Git integration plugin
        try:
            git_plugin = GitIntegrationPlugin()
            self.register_plugin('git_integration', git_plugin)
        except Exception as e:
            logger.error(f"Failed to create git integration plugin: {e}")
        
        # Auto-backup plugin
        try:
            backup_plugin = AutoBackupPlugin()
            self.register_plugin('auto_backup', backup_plugin)
        except Exception as e:
            logger.error(f"Failed to create auto backup plugin: {e}")
    
    def discover_plugins(self):
        """Discover and load plugins from the plugins directory."""
        for plugin_dir in self.plugins_dir.iterdir():
            if plugin_dir.is_dir() and not plugin_dir.name.startswith('.'):
                self._load_plugin_from_directory(plugin_dir)
    
    def _load_plugin_from_directory(self, plugin_dir: Path):
        """Load a plugin from a directory."""
        plugin_file = plugin_dir / 'plugin.py'
        manifest_file = plugin_dir / 'manifest.json'
        
        if not plugin_file.exists():
            logger.warning(f"No plugin.py found in {plugin_dir}")
            return
        
        try:
            # Load manifest
            plugin_info = None
            if manifest_file.exists():
                with open(manifest_file, 'r') as f:
                    manifest_data = json.load(f)
                plugin_info = PluginInfo(**manifest_data)
            
            # Load plugin module
            spec = importlib.util.spec_from_file_location(
                f"plugin_{plugin_dir.name}", plugin_file
            )
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            
            # Find plugin class
            plugin_class = None
            for name, obj in inspect.getmembers(module, inspect.isclass):
                if (issubclass(obj, PluginBase) and 
                    obj != PluginBase and 
                    not inspect.isabstract(obj)):
                    plugin_class = obj
                    break
            
            if plugin_class is None:
                logger.error(f"No plugin class found in {plugin_file}")
                return
            
            # Create plugin instance
            plugin = plugin_class()
            if plugin_info:
                plugin.info = plugin_info
            
            # Register plugin
            plugin_id = plugin_dir.name
            self.register_plugin(plugin_id, plugin)
            
            logger.info(f"Loaded plugin: {plugin_id}")
            
        except Exception as e:
            logger.error(f"Failed to load plugin from {plugin_dir}: {e}")
            logger.debug(traceback.format_exc())
    
    def register_plugin(self, plugin_id: str, plugin: PluginBase):
        """Register a plugin."""
        try:
            plugin.manager = self
            
            # Initialize plugin
            if plugin.initialize():
                self.plugins[plugin_id] = plugin
                logger.info(f"Registered plugin: {plugin_id}")
            else:
                logger.error(f"Failed to initialize plugin: {plugin_id}")
                
        except Exception as e:
            logger.error(f"Failed to register plugin {plugin_id}: {e}")
    
    def unregister_plugin(self, plugin_id: str):
        """Unregister a plugin."""
        if plugin_id in self.plugins:
            try:
                self.plugins[plugin_id].cleanup()
                del self.plugins[plugin_id]
                logger.info(f"Unregistered plugin: {plugin_id}")
            except Exception as e:
                logger.error(f"Error unregistering plugin {plugin_id}: {e}")
    
    def get_plugin(self, plugin_id: str) -> Optional[PluginBase]:
        """Get a plugin by ID."""
        return self.plugins.get(plugin_id)
    
    def get_plugins_by_type(self, plugin_type: Type[PluginBase]) -> List[PluginBase]:
        """Get all plugins of a specific type."""
        return [plugin for plugin in self.plugins.values() 
                if isinstance(plugin, plugin_type)]
    
    def enable_plugin(self, plugin_id: str):
        """Enable a plugin."""
        if plugin_id in self.plugins:
            self.plugins[plugin_id].enabled = True
            logger.info(f"Enabled plugin: {plugin_id}")
    
    def disable_plugin(self, plugin_id: str):
        """Disable a plugin."""
        if plugin_id in self.plugins:
            self.plugins[plugin_id].enabled = False
            logger.info(f"Disabled plugin: {plugin_id}")
    
    def emit_event(self, event_name: str, *args, **kwargs):
        """Emit an event to all registered handlers."""
        # Call plugin event handlers
        for plugin in self.plugins.values():
            if not plugin.enabled:
                continue
                
            try:
                handlers = plugin._event_handlers.get(event_name, [])
                for handler in handlers:
                    handler(*args, **kwargs)
            except Exception as e:
                logger.error(f"Error in plugin event handler: {e}")
        
        # Call global event handlers
        handlers = self.event_handlers.get(event_name, [])
        for handler in handlers:
            try:
                handler(*args, **kwargs)
            except Exception as e:
                logger.error(f"Error in global event handler: {e}")
    
    def register_event_handler(self, event_name: str, handler: Callable):
        """Register a global event handler."""
        if event_name not in self.event_handlers:
            self.event_handlers[event_name] = []
        self.event_handlers[event_name].append(handler)
    
    def get_plugin_config(self, plugin_name: str) -> Dict[str, Any]:
        """Get configuration for a plugin."""
        return self.plugin_configs.get(plugin_name, {})
    
    def set_plugin_config(self, plugin_name: str, config: Dict[str, Any]):
        """Set configuration for a plugin."""
        self.plugin_configs[plugin_name] = config
        self._save_plugin_configs()
    
    def get_plugin_list(self) -> List[Dict[str, Any]]:
        """Get list of all plugins with their info."""
        plugin_list = []
        for plugin_id, plugin in self.plugins.items():
            info = plugin.get_info()
            plugin_list.append({
                'id': plugin_id,
                'name': info.name if info else plugin_id,
                'version': info.version if info else 'Unknown',
                'description': info.description if info else '',
                'author': info.author if info else 'Unknown',
                'enabled': plugin.enabled,
                'type': type(plugin).__name__
            })
        return plugin_list
    
    def shutdown(self):
        """Shutdown all plugins."""
        for plugin_id in list(self.plugins.keys()):
            self.unregister_plugin(plugin_id)

# Builtin Plugins

class PerformanceMonitorPlugin(ProcessPlugin):
    """Builtin performance monitoring plugin."""
    
    def __init__(self):
        super().__init__()
        self.info = PluginInfo(
            name="Performance Monitor",
            version="1.0.0",
            description="Monitors application performance metrics",
            author="CodePulse Team"
        )
    
    def initialize(self) -> bool:
        try:
            from utils.performance_analytics import get_performance_analytics
            self.analytics = get_performance_analytics()
            self.analytics.start_monitoring()
            return True
        except Exception as e:
            logger.error(f"Failed to initialize performance monitor: {e}")
            return False
    
    def cleanup(self):
        if hasattr(self, 'analytics'):
            self.analytics.stop_monitoring()
    
    def after_process_start(self, process_id: int, script_path: str):
        if hasattr(self, 'analytics'):
            self.analytics.record_script_restart()

class GitIntegrationPlugin(FileMonitorPlugin):
    """Builtin Git integration plugin."""
    
    def __init__(self):
        super().__init__()
        self.info = PluginInfo(
            name="Git Integration",
            version="1.0.0",
            description="Provides Git repository integration",
            author="CodePulse Team"
        )
    
    def initialize(self) -> bool:
        return True
    
    def cleanup(self):
        pass
    
    def on_file_changed(self, filepath: str, event_type: str):
        # Could implement auto-commit or status notifications
        pass

class AutoBackupPlugin(FileMonitorPlugin):
    """Builtin auto-backup plugin."""
    
    def __init__(self):
        super().__init__()
        self.info = PluginInfo(
            name="Auto Backup",
            version="1.0.0",
            description="Automatically backs up modified files",
            author="CodePulse Team"
        )
        self.backup_dir = None
    
    def initialize(self) -> bool:
        config = self.get_config()
        self.backup_dir = Path(config.get('backup_dir', 'backups'))
        self.backup_dir.mkdir(parents=True, exist_ok=True)
        return True
    
    def cleanup(self):
        pass
    
    def on_file_changed(self, filepath: str, event_type: str):
        if event_type == 'modified':
            self._backup_file(filepath)
    
    def _backup_file(self, filepath: str):
        try:
            source = Path(filepath)
            if source.exists():
                # Create backup filename with timestamp
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                backup_name = f"{source.stem}_{timestamp}{source.suffix}"
                backup_path = self.backup_dir / backup_name
                
                # Copy file
                import shutil
                shutil.copy2(source, backup_path)
                logger.debug(f"Backed up {filepath} to {backup_path}")
                
        except Exception as e:
            logger.error(f"Failed to backup {filepath}: {e}")

# Global plugin manager instance
_plugin_manager = None

def get_plugin_manager() -> PluginManager:
    """Get the global plugin manager instance."""
    global _plugin_manager
    if _plugin_manager is None:
        _plugin_manager = PluginManager()
    return _plugin_manager
