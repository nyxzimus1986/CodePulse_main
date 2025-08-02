#!/usr/bin/env python3
"""
Test script to show all windows for debugging console management.
"""

import sys
import os

def test_all_windows():
    """Test to show all windows for debugging."""
    try:
        import win32gui
        import psutil
        
        print("=== All Windows Debug Test ===")
        print(f"Current process PID: {os.getpid()}")
        
        # Get current process info
        current_proc = psutil.Process(os.getpid())
        print(f"Current process name: {current_proc.name()}")
        print(f"Current process exe: {current_proc.exe()}")
        
        # Find ALL windows
        all_windows = []
        
        def enum_all_windows(hwnd, param):
            try:
                if win32gui.IsWindow(hwnd):
                    class_name = win32gui.GetClassName(hwnd)
                    window_text = win32gui.GetWindowText(hwnd)
                    _, window_pid = win32gui.GetWindowThreadProcessId(hwnd)
                    visible = win32gui.IsWindowVisible(hwnd)
                    
                    # Only show windows with text or interesting class names
                    if (window_text.strip() or 
                        any(term in class_name.lower() for term in ["console", "terminal", "cmd", "powershell"]) or
                        window_pid == os.getpid()):
                        
                        all_windows.append({
                            'hwnd': hwnd,
                            'class': class_name,
                            'text': window_text,
                            'pid': window_pid,
                            'visible': visible,
                            'is_current': window_pid == os.getpid()
                        })
            except:
                pass
            return True
        
        win32gui.EnumWindows(enum_all_windows, None)
        
        # Sort by relevance (current process first, then visible, then by text)
        all_windows.sort(key=lambda w: (
            not w['is_current'],
            not w['visible'],
            not bool(w['text']),
            w['class']
        ))
        
        print(f"\nFound {len(all_windows)} relevant windows:")
        for i, window in enumerate(all_windows[:20]):  # Show top 20
            current_marker = " <-- CURRENT PROCESS" if window['is_current'] else ""
            visible = "Visible" if window['visible'] else "Hidden"
            text_display = window['text'][:50] + "..." if len(window['text']) > 50 else window['text']
            print(f"  {i+1:2d}. PID:{window['pid']:5d} | {visible:7s} | {window['class']:20s} | '{text_display}'{current_marker}")
        
        if len(all_windows) > 20:
            print(f"  ... and {len(all_windows) - 20} more windows")
        
        # Show processes related to Python
        print(f"\nPython-related processes:")
        for proc in psutil.process_iter(['pid', 'name', 'exe']):
            try:
                if proc.info['name'] and 'python' in proc.info['name'].lower():
                    print(f"  - {proc.info['name']} (PID: {proc.info['pid']}) - {proc.info['exe']}")
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass
        
        print("\n=== Debug Complete ===")
        
    except ImportError:
        print("ERROR: pywin32 package not available")
        print("Install with: pip install pywin32")
    except Exception as e:
        print(f"ERROR: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_all_windows()
