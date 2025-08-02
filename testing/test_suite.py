"""
Core Test Suite

Essential tests for CodePulse Monitor functionality.
"""

import unittest
import sys
import os
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from core.file_monitor import FileMonitor
from core.process_manager import ProcessManager
from core.config import get_config

class TestFileMonitor(unittest.TestCase):
    """Test file monitoring functionality."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.monitor = FileMonitor(lambda x: None)
    
    def test_file_monitor_creation(self):
        """Test file monitor can be created."""
        self.assertIsNotNone(self.monitor)
    
    def test_add_path(self):
        """Test adding paths to monitor."""
        test_path = Path(__file__).parent / "sample_test_script.py"
        if test_path.exists():
            self.monitor.add_path(str(test_path))
            self.assertIn(str(test_path), self.monitor.watched_paths)

class TestProcessManager(unittest.TestCase):
    """Test process management functionality."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.manager = ProcessManager()
    
    def test_process_manager_creation(self):
        """Test process manager can be created."""
        self.assertIsNotNone(self.manager)
    
    def test_get_process_info(self):
        """Test getting process information."""
        info = self.manager.get_process_info()
        self.assertIsInstance(info, dict)

class TestConfig(unittest.TestCase):
    """Test configuration system."""
    
    def test_config_creation(self):
        """Test config can be created."""
        config = get_config()
        self.assertIsNotNone(config)
    
    def test_config_get_default(self):
        """Test getting default values."""
        config = get_config()
        window_width = config.get('gui.window_width', 800)
        self.assertIsInstance(window_width, int)
        self.assertGreater(window_width, 0)

if __name__ == '__main__':
    unittest.main()
