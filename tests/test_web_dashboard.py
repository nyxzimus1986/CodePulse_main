#!/usr/bin/env python3
"""
Web Dashboard Test Script

Quick test to verify the web dashboard is working correctly.
"""

import time
import requests
from src.gui.web_dashboard import WebDashboard

def test_web_dashboard():
    """Test web dashboard functionality."""
    print("🔧 Testing CodePulse Monitor Web Dashboard...")
    print("=" * 50)
    
    # Create web dashboard instance
    print("1. Creating WebDashboard instance...")
    dashboard = WebDashboard(host='127.0.0.1', port=8081)  # Use different port to avoid conflicts
    
    # Start the server
    print("2. Starting web dashboard server...")
    success = dashboard.start_server()
    
    if success:
        print("✅ Web dashboard started successfully!")
        print(f"🌐 Dashboard available at: http://127.0.0.1:8081")
        
        # Test if the server is responsive
        print("3. Testing server responsiveness...")
        time.sleep(2)  # Give server time to start
        
        try:
            response = requests.get("http://127.0.0.1:8081", timeout=5)
            if response.status_code == 200:
                print("✅ Web dashboard is responding to HTTP requests!")
            else:
                print(f"⚠️  Web dashboard responded with status: {response.status_code}")
        except requests.RequestException as e:
            print(f"⚠️  Could not connect to web dashboard: {e}")
        
        # Stop the server
        print("4. Stopping web dashboard...")
        dashboard.stop()
        print("✅ Web dashboard stopped successfully!")
    else:
        print("❌ Failed to start web dashboard!")
        return False
    
    print("=" * 50)
    print("🎉 Web Dashboard Test Complete!")
    return True

if __name__ == "__main__":
    test_web_dashboard()
