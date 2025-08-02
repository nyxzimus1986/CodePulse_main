"""
Simple test to verify splash screen closes properly in exe environment.
"""
import sys
import os
import time

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_callback():
    """Callback function that should be called when splash closes."""
    print("✅ CALLBACK EXECUTED! Splash closed successfully!")
    # Exit after callback to prevent hanging
    time.sleep(1)  # Give time to see message
    os._exit(0)

def main():
    print("🚀 Testing splash screen closing...")
    
    try:
        from gui.splash_screen import SplashScreen
        
        # Create splash with short animation
        splash = SplashScreen(animation_steps=[
            ("Initializing...", 25),
            ("Loading components...", 50),  
            ("Almost ready...", 75),
            ("Complete!", 100)
        ])
        
        print("📱 Starting splash animation...")
        splash.show_with_callback(test_callback)
        
        # Don't use mainloop, just keep window alive with updates
        import time
        start_time = time.time()
        while splash.splash and splash.splash.winfo_exists():
            try:
                splash.splash.update()
                time.sleep(0.01)  # Small delay to prevent excessive CPU usage
                
                # Timeout after 10 seconds
                if time.time() - start_time > 10:
                    print("❌ TIMEOUT! Splash didn't close properly")
                    break
                    
            except Exception as e:
                print(f"Update error: {e}")
                break
        
        print("🏁 Test completed")
        
    except Exception as e:
        print(f"❌ Error during test: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
