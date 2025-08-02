#!/usr/bin/env python3
"""
Quick test to verify console visibility functionality.
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from core.process_manager import ProcessManager

def test_console_visibility():
    """Test the console visibility functionality."""
    print("Testing Console Visibility Functionality")
    print("=" * 40)
    
    # Create process manager
    pm = ProcessManager()
    
    # Add test script
    test_script = os.path.abspath("gui_test_script.py")
    if os.path.exists(test_script):
        print(f"Adding test script: {test_script}")
        
        if pm.add_script(test_script):
            print("✓ Script added successfully")
            
            # Test starting without console
            print("\n1. Testing start without console window...")
            if pm.start_script(test_script, show_console=False):
                print("✓ Started without console window")
                status = pm.get_script_status(test_script)
                print(f"  Status: {status}")
                
                # Stop script
                print("  Stopping script...")
                pm.stop_script(test_script)
                print("✓ Script stopped")
            
            # Test starting with console
            print("\n2. Testing start with console window...")
            if pm.start_script(test_script, show_console=True):
                print("✓ Started with console window")
                status = pm.get_script_status(test_script)
                print(f"  Status: {status}")
                
                # Stop script
                print("  Stopping script...")
                pm.stop_script(test_script)
                print("✓ Script stopped")
            
            print("\n✓ Console visibility test completed!")
        else:
            print("✗ Failed to add script")
    else:
        print(f"✗ Test script not found: {test_script}")
    
    # Cleanup
    pm.cleanup()

if __name__ == "__main__":
    test_console_visibility()
