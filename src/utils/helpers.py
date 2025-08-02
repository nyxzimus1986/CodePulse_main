"""
Helper Functions Module

Utility functions and helpers for the application.
"""

import os
import sys
from pathlib import Path
from typing import List, Optional, Tuple

def get_project_root() -> Path:
    """Get the project root directory."""
    return Path(__file__).parent.parent.parent

def is_python_file(file_path: str) -> bool:
    """
    Check if a file is a Python file.
    
    Args:
        file_path: Path to check
        
    Returns:
        True if file is a Python file
    """
    return Path(file_path).suffix.lower() == '.py'

def get_python_files(directory: str, recursive: bool = True) -> List[str]:
    """
    Get all Python files in a directory.
    
    Args:
        directory: Directory to search
        recursive: Whether to search subdirectories
        
    Returns:
        List of Python file paths
    """
    python_files = []
    directory_path = Path(directory)
    
    if not directory_path.exists() or not directory_path.is_dir():
        return python_files
    
    try:
        if recursive:
            pattern = "**/*.py"
        else:
            pattern = "*.py"
        
        for file_path in directory_path.glob(pattern):
            if file_path.is_file():
                python_files.append(str(file_path.absolute()))
                
    except Exception:
        pass  # Ignore permission errors, etc.
    
    return python_files

def format_file_size(size_bytes: int) -> str:
    """
    Format file size in human readable format.
    
    Args:
        size_bytes: Size in bytes
        
    Returns:
        Formatted size string
    """
    if size_bytes == 0:
        return "0 B"
    
    size_names = ["B", "KB", "MB", "GB", "TB"]
    i = 0
    size = float(size_bytes)
    
    while size >= 1024.0 and i < len(size_names) - 1:
        size /= 1024.0
        i += 1
    
    return f"{size:.1f} {size_names[i]}"

def get_file_info(file_path: str) -> Optional[dict]:
    """
    Get file information.
    
    Args:
        file_path: Path to file
        
    Returns:
        Dictionary with file info or None if file doesn't exist
    """
    try:
        path = Path(file_path)
        if not path.exists():
            return None
        
        stat = path.stat()
        
        return {
            'name': path.name,
            'path': str(path.absolute()),
            'size': stat.st_size,
            'size_formatted': format_file_size(stat.st_size),
            'modified': stat.st_mtime,
            'is_file': path.is_file(),
            'is_dir': path.is_dir()
        }
        
    except Exception:
        return None

def validate_python_script(file_path: str) -> Tuple[bool, Optional[str]]:
    """
    Validate if a Python script can be executed.
    
    Args:
        file_path: Path to Python script
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    try:
        path = Path(file_path)
        
        if not path.exists():
            return False, "File does not exist"
        
        if not path.is_file():
            return False, "Path is not a file"
        
        if not is_python_file(str(path)):
            return False, "Not a Python file"
        
        # Try to compile the script
        with open(path, 'r', encoding='utf-8') as f:
            source = f.read()
        
        compile(source, str(path), 'exec')
        return True, None
        
    except SyntaxError as e:
        return False, f"Syntax error: {str(e)}"
    except Exception as e:
        return False, f"Error: {str(e)}"

def safe_path_join(*parts) -> str:
    """
    Safely join path parts and normalize the result.
    
    Args:
        *parts: Path parts to join
        
    Returns:
        Normalized path string
    """
    return str(Path(*parts).resolve())

def ensure_directory(directory: str) -> bool:
    """
    Ensure a directory exists, creating it if necessary.
    
    Args:
        directory: Directory path
        
    Returns:
        True if directory exists or was created successfully
    """
    try:
        Path(directory).mkdir(parents=True, exist_ok=True)
        return True
    except Exception:
        return False

def get_relative_path(file_path: str, base_path: str) -> str:
    """
    Get relative path from base path.
    
    Args:
        file_path: Full file path
        base_path: Base path to calculate relative to
        
    Returns:
        Relative path string
    """
    try:
        return str(Path(file_path).relative_to(Path(base_path)))
    except ValueError:
        # If paths are not relative, return the original path
        return file_path
