"""
Enhanced Test Script

Tests all the new features in CodePulse Monitor.
"""

import time
import random
import sys
import os
from datetime import datetime

def main():
    """Enhanced test script for CodePulse Monitor."""
    print(f"Enhanced CodePulse Test Script Started - {datetime.now()}")
    print(f"Python Version: {sys.version}")
    print(f"Working Directory: {os.getcwd()}")
    print("-" * 50)
    
    # Simulate different types of output
    counter = 0
    
    try:
        while True:
            counter += 1
            
            # Different message types
            if counter % 10 == 0:
                print(f"🚀 Milestone reached: {counter} iterations")
            elif counter % 5 == 0:
                print(f"⚡ Processing batch #{counter//5}")
            elif counter % 3 == 0:
                print(f"📊 Stats: Memory OK, CPU {random.randint(10, 50)}%")
            else:
                print(f"⏱️  [{datetime.now().strftime('%H:%M:%S')}] Iteration {counter}")
            
            # Occasional status messages
            if counter % 15 == 0:
                print("🔄 System status: All processes running normally")
                
            if counter % 20 == 0:
                print("💾 Auto-save checkpoint created")
                
            # Random delay between 0.5 and 2 seconds
            time.sleep(random.uniform(0.5, 2.0))
            
    except KeyboardInterrupt:
        print(f"\n🛑 Test script stopped after {counter} iterations")
        print("Script executed successfully!")

if __name__ == "__main__":
    main()
