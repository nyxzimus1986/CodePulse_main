#!/usr/bin/env python3
"""
Test script for console management functionality.
"""

import sys
import os
import time

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_console_detection():
    """Test console window detection without GUI."""
    try:
        import win32gui
        import win32con
        import psutil
        
        print("=== Console Management Test ===")
        print(f"Current process PID: {os.getpid()}")
        
        # Find all console-related windows
        console_windows = []
        
        def enum_all_windows(hwnd, param):
            try:
                if win32gui.IsWindow(hwnd) and win32gui.IsWindowVisible(hwnd):
                    class_name = win32gui.GetClassName(hwnd)
                    window_text = win32gui.GetWindowText(hwnd)
                    _, window_pid = win32gui.GetWindowThreadProcessId(hwnd)
                    
                    # Check if it looks like a console window
                    is_console_like = (
                        class_name in ["ConsoleWindowClass", "CascadiaHostWindow"] or
                        any(term in window_text.lower() for term in ["python", "cmd", "powershell", "terminal"]) or
                        any(term in class_name.lower() for term in ["console", "terminal", "cmd"])
                    )
                    
                    if is_console_like:
                        console_windows.append({
                            'hwnd': hwnd,
                            'class': class_name,
                            'text': window_text,
                            'pid': window_pid,
                            'visible': win32gui.IsWindowVisible(hwnd),
                            'is_current': window_pid == os.getpid()
                        })
            except:
                pass
            return True
        
        win32gui.EnumWindows(enum_all_windows, None)
        
        print(f"\nFound {len(console_windows)} console-like windows:")
        for i, window in enumerate(console_windows):
            current_marker = " <-- CURRENT" if window['is_current'] else ""
            visible = "Visible" if window['visible'] else "Hidden"
            print(f"  {i+1}. '{window['text']}' (Class: {window['class']}, PID: {window['pid']}, {visible}){current_marker}")
        
        # Test hiding this console window
        current_console = None
        for window in console_windows:
            if window['is_current']:
                current_console = window
                break
        
        if current_console:
            print(f"\nFound current console window: '{current_console['text']}'")
            print("Testing hide/show functionality...")
            
            # Hide for 3 seconds
            print("Hiding console in 2 seconds...")
            time.sleep(2)
            win32gui.ShowWindow(current_console['hwnd'], win32con.SW_HIDE)
            print("Console should be hidden now (sleeping 3 seconds)...")
            time.sleep(3)
            
            # Show again
            win32gui.ShowWindow(current_console['hwnd'], win32con.SW_SHOW)
            win32gui.ShowWindow(current_console['hwnd'], win32con.SW_RESTORE)
            print("Console should be visible again!")
        else:
            print("\nCould not find current console window for testing")
        
        print("\n=== Test Complete ===")
        
    except ImportError:
        print("ERROR: pywin32 package not available")
        print("Install with: pip install pywin32")
    except Exception as e:
        print(f"ERROR: {str(e)}")

if __name__ == "__main__":
    test_console_detection()
