"""
Configuration Management Module

Handles application configuration and settings.
"""

import json
import os
from pathlib import Path
from typing import Dict, Any, Optional

from utils.logger import get_logger

logger = get_logger(__name__)

class Config:
    """Application configuration manager."""
    
    DEFAULT_CONFIG = {
        "monitoring": {
            "debounce_time": 1.0,
            "recursive_watch": True,
            "file_extensions": [".py"]
        },
        "process": {
            "restart_delay": 0.5,
            "shutdown_timeout": 5.0,
            "default_console_mode": "hidden"
        },
        "gui": {
            "window_width": 800,
            "window_height": 600,
            "theme": "default",
            "auto_scroll_default": True,
            "console_on_restart": True
        },
        "logging": {
            "level": "INFO",
            "max_log_files": 5,
            "max_log_size_mb": 10
        }
    }
    
    def __init__(self, config_path: Optional[str] = None):
        """
        Initialize configuration manager.
        
        Args:
            config_path: Path to configuration file
        """
        self.config_path = config_path or self._get_default_config_path()
        self._config = self.DEFAULT_CONFIG.copy()
        self.load()
    
    def _get_default_config_path(self) -> str:
        """Get the default configuration file path."""
        # Get the project root directory
        current_dir = Path(__file__).parent.parent.parent
        config_dir = current_dir / "config"
        return str(config_dir / "config.json")
    
    def load(self) -> bool:
        """
        Load configuration from file.
        
        Returns:
            True if configuration loaded successfully
        """
        try:
            if os.path.exists(self.config_path):
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    file_config = json.load(f)
                
                # Merge with default config
                self._merge_config(self._config, file_config)
                logger.info(f"Configuration loaded from: {self.config_path}")
            else:
                # Create default config file
                self.save()
                logger.info(f"Created default configuration: {self.config_path}")
            
            return True
            
        except Exception as e:
            logger.error(f"Failed to load configuration: {str(e)}")
            return False
    
    def save(self) -> bool:
        """
        Save current configuration to file.
        
        Returns:
            True if configuration saved successfully
        """
        try:
            # Ensure config directory exists
            config_dir = os.path.dirname(self.config_path)
            os.makedirs(config_dir, exist_ok=True)
            
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(self._config, f, indent=2, ensure_ascii=False)
            
            logger.info(f"Configuration saved to: {self.config_path}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to save configuration: {str(e)}")
            return False
    
    def get(self, key_path: str, default: Any = None) -> Any:
        """
        Get configuration value by dot-separated key path.
        
        Args:
            key_path: Dot-separated key path (e.g., "monitoring.debounce_time")
            default: Default value if key not found
            
        Returns:
            Configuration value or default
        """
        try:
            keys = key_path.split('.')
            value = self._config
            
            for key in keys:
                value = value[key]
            
            return value
            
        except (KeyError, TypeError):
            return default
    
    def set(self, key_path: str, value: Any) -> bool:
        """
        Set configuration value by dot-separated key path.
        
        Args:
            key_path: Dot-separated key path
            value: Value to set
            
        Returns:
            True if value was set successfully
        """
        try:
            keys = key_path.split('.')
            config_ref = self._config
            
            # Navigate to parent of target key
            for key in keys[:-1]:
                if key not in config_ref:
                    config_ref[key] = {}
                config_ref = config_ref[key]
            
            # Set the value
            config_ref[keys[-1]] = value
            logger.debug(f"Configuration updated: {key_path} = {value}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to set configuration {key_path}: {str(e)}")
            return False
    
    def _merge_config(self, base: Dict[str, Any], update: Dict[str, Any]):
        """
        Recursively merge configuration dictionaries.
        
        Args:
            base: Base configuration dictionary
            update: Configuration updates to merge
        """
        for key, value in update.items():
            if key in base and isinstance(base[key], dict) and isinstance(value, dict):
                self._merge_config(base[key], value)
            else:
                base[key] = value
    
    def get_all(self) -> Dict[str, Any]:
        """Get a copy of the entire configuration."""
        return self._config.copy()
    
    def reset_to_defaults(self) -> bool:
        """
        Reset configuration to defaults.
        
        Returns:
            True if reset was successful
        """
        try:
            self._config = self.DEFAULT_CONFIG.copy()
            logger.info("Configuration reset to defaults")
            return True
            
        except Exception as e:
            logger.error(f"Failed to reset configuration: {str(e)}")
            return False

# Global configuration instance
_global_config: Optional[Config] = None

def get_config() -> Config:
    """Get the global configuration instance."""
    global _global_config
    if _global_config is None:
        _global_config = Config()
    return _global_config

def init_config(config_path: Optional[str] = None) -> Config:
    """
    Initialize the global configuration instance.
    
    Args:
        config_path: Path to configuration file
        
    Returns:
        Configuration instance
    """
    global _global_config
    _global_config = Config(config_path)
    return _global_config
