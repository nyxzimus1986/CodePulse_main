#!/usr/bin/env python3
"""
Simple test script for CodePulse Monitor
This script will print messages every few seconds to test monitoring.
"""

import time
import datetime

def main():
    print("🚀 Test script started!")
    print(f"⏰ Start time: {datetime.datetime.now()}")
    
    counter = 0
    try:
        while True:
            counter += 1
            current_time = datetime.datetime.now().strftime("%H:%M:%S")
            print(f"[{current_time}] Message #{counter} - Script is running!")
            time.sleep(3)  # Wait 3 seconds between messages
            
    except KeyboardInterrupt:
        print("\n🛑 Script stopped by user")
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        print(f"📋 Final count: {counter} messages sent")
        print("👋 Test script finished!")

if __name__ == "__main__":
    main()
