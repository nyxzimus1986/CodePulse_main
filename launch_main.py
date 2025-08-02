"""
Launch the main CodePulse application.
This is called by the splash screen after it completes.
"""
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# Import and run main application
from main import start_main_application

if __name__ == "__main__":
    print("🚀 Starting CodePulse Monitor main application...")
    start_main_application()
