#!/usr/bin/env python3
"""
Test script that creates a visible console window.
This script will run in a separate console window when launched from CodePulse Monitor.
"""

import time
import sys
import os

def main():
    """Main function that displays in console window."""
    print("=" * 50)
    print("  CONSOLE WINDOW TEST SCRIPT")
    print("=" * 50)
    print()
    print(f"Process ID: {os.getpid()}")
    print(f"Python executable: {sys.executable}")
    print(f"Script path: {__file__}")
    print()
    print("This script will run for 60 seconds.")
    print("You can test hiding/showing this console window.")
    print()
    
    # Run for 60 seconds, printing status every 5 seconds
    for i in range(12):  # 12 * 5 = 60 seconds
        remaining = 60 - (i * 5)
        print(f"[{time.strftime('%H:%M:%S')}] Running... {remaining} seconds remaining")
        
        # Print some activity
        for j in range(5):
            time.sleep(1)
            if j < 4:  # Don't print dot on last iteration
                print(".", end="", flush=True)
        print()  # New line after dots
    
    print()
    print("Test script completed!")
    print("Console window will close in 5 seconds...")
    time.sleep(5)

if __name__ == "__main__":
    main()
