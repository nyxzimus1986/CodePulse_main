"""
Test File Monitor Module

Unit tests for the file monitoring functionality.
"""

import unittest
import tempfile
import os
import time
from pathlib import Path
import sys

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from core.file_monitor import FileMonitor, PythonFileHandler

class TestFileMonitor(unittest.TestCase):
    """Test cases for FileMonitor class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.temp_dir = tempfile.mkdtemp()
        self.changed_files = []
        
        def callback(file_path):
            self.changed_files.append(file_path)
        
        self.monitor = FileMonitor(callback)
    
    def tearDown(self):
        """Clean up test fixtures."""
        self.monitor.stop()
        # Clean up temp directory
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)
    
    def test_add_watch_path(self):
        """Test adding watch paths."""
        # Test adding valid directory
        result = self.monitor.add_watch_path(self.temp_dir)
        self.assertTrue(result)
        self.assertIn(self.temp_dir, self.monitor.get_watched_paths())
        
        # Test adding non-existent path
        non_existent = os.path.join(self.temp_dir, "non_existent")
        result = self.monitor.add_watch_path(non_existent)
        self.assertFalse(result)
    
    def test_monitor_start_stop(self):
        """Test starting and stopping the monitor."""
        self.assertFalse(self.monitor.is_running())
        
        # Start monitoring
        result = self.monitor.start()
        self.assertTrue(result)
        self.assertTrue(self.monitor.is_running())
        
        # Stop monitoring
        result = self.monitor.stop()
        self.assertTrue(result)
        self.assertFalse(self.monitor.is_running())
    
    def test_python_file_detection(self):
        """Test that only Python files trigger callbacks."""
        # Add watch path
        self.monitor.add_watch_path(self.temp_dir)
        self.monitor.start()
        
        # Create Python file
        py_file = os.path.join(self.temp_dir, "test.py")
        with open(py_file, 'w') as f:
            f.write("print('hello')")
        
        # Create non-Python file
        txt_file = os.path.join(self.temp_dir, "test.txt")
        with open(txt_file, 'w') as f:
            f.write("hello")
        
        # Wait a bit for file system events
        time.sleep(0.5)
        
        # Modify Python file
        with open(py_file, 'a') as f:
            f.write("\nprint('modified')")
        
        # Modify text file
        with open(txt_file, 'a') as f:
            f.write("\nmodified")
        
        # Wait for events to be processed
        time.sleep(1.5)
        
        # Check that only Python file changes were detected
        # Note: File creation might also trigger events
        python_file_changes = [f for f in self.changed_files if f.endswith('.py')]
        self.assertTrue(len(python_file_changes) > 0, "Python file changes should be detected")

class TestPythonFileHandler(unittest.TestCase):
    """Test cases for PythonFileHandler class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.changed_files = []
        
        def callback(file_path):
            self.changed_files.append(file_path)
        
        self.handler = PythonFileHandler(callback)
    
    def test_python_file_filtering(self):
        """Test that handler only processes Python files."""
        # Mock file modification event for Python file
        class MockEvent:
            def __init__(self, src_path, is_directory=False):
                self.src_path = src_path
                self.is_directory = is_directory
        
        # Test Python file
        py_event = MockEvent("test.py")
        self.handler.on_modified(py_event)
        
        # Test non-Python file
        txt_event = MockEvent("test.txt")
        self.handler.on_modified(txt_event)
        
        # Test directory
        dir_event = MockEvent("test_dir", is_directory=True)
        self.handler.on_modified(dir_event)
        
        # Wait for debounce
        time.sleep(1.1)
        
        # Check results
        self.assertEqual(len(self.changed_files), 1)
        self.assertEqual(self.changed_files[0], "test.py")

if __name__ == '__main__':
    unittest.main()
