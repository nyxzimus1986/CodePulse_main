"""
Logging Utilities Module

Provides centralized logging configuration and utilities.
"""

import logging
import os
import sys
from pathlib import Path
from logging.handlers import RotatingFileHandler
from typing import Optional

def setup_logger(name: Optional[str] = None, level: str = "INFO") -> logging.Logger:
    """
    Setup and configure the main application logger.
    
    Args:
        name: Logger name (defaults to 'codepulse_monitor')
        level: Logging level
        
    Returns:
        Configured logger instance
    """
    logger_name = name or 'codepulse_monitor'
    logger = logging.getLogger(logger_name)
    
    # Avoid duplicate handlers
    if logger.handlers:
        return logger
    
    logger.setLevel(getattr(logging, level.upper(), logging.INFO))
    
    # Create formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    # File handler
    try:
        # Get logs directory
        current_dir = Path(__file__).parent.parent.parent
        logs_dir = current_dir / "logs"
        logs_dir.mkdir(exist_ok=True)
        
        log_file = logs_dir / "codepulse_monitor.log"
        
        file_handler = RotatingFileHandler(
            log_file,
            maxBytes=10 * 1024 * 1024,  # 10MB
            backupCount=5,
            encoding='utf-8'
        )
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
        
    except Exception as e:
        logger.warning(f"Failed to setup file logging: {str(e)}")
    
    return logger

def get_logger(name: str) -> logging.Logger:
    """
    Get a logger instance for a specific module.
    
    Args:
        name: Module name (usually __name__)
        
    Returns:
        Logger instance
    """
    # Ensure main logger is setup
    main_logger = logging.getLogger('codepulse_monitor')
    if not main_logger.handlers:
        setup_logger()
    
    # Create child logger
    logger = logging.getLogger(f'codepulse_monitor.{name}')
    return logger
