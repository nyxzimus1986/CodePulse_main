#!/usr/bin/env python3
"""
Sample Test Script for CodePulse Monitor

This is a simple script that you can use to test the monitoring functionality.
Add this script to CodePulse Monitor, start it, then modify this file to see
the automatic reloading in action.
"""

import time
import datetime
import random

def main():
    """Main function that runs continuously."""
    print("=" * 50)
    print("Sample Test Script Started")
    print(f"Start time: {datetime.datetime.now()}")
    print("=" * 50)
    
    counter = 0
    
    try:
        while True:
            counter += 1
            current_time = datetime.datetime.now().strftime("%H:%M:%S")
            random_number = random.randint(1, 100)
            
            print(f"[{current_time}] Iteration {counter} - Random number: {random_number}")
            
            # Do some work
            time.sleep(2)
            
            # You can modify this message to test reloading
            if counter % 10 == 0:
                print(f"    → Completed {counter} iterations!")
                
    except KeyboardInterrupt:
        print("\nScript interrupted by user")
    except Exception as e:
        print(f"Error occurred: {str(e)}")
    finally:
        print("Script ending...")

if __name__ == "__main__":
    main()
