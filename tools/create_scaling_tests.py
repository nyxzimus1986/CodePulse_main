#!/usr/bin/env python3
"""
Test Different Scaling Modes

Creates test images and demonstrates all three scaling modes.
"""

try:
    from PIL import Image, ImageDraw, ImageFont
    import os
    
    def create_test_images():
        """Create test images with different aspect ratios."""
        
        # Create a wide image (16:9 aspect ratio)
        wide_img = Image.new('RGB', (1600, 900), (255, 100, 100))  # Red background
        draw = ImageDraw.Draw(wide_img)
        draw.text((50, 50), "WIDE IMAGE (16:9)", fill=(255, 255, 255), font=None)
        draw.text((50, 100), "1600x900 pixels", fill=(255, 255, 255), font=None)
        
        # Add some geometric shapes to see distortion
        draw.ellipse([200, 200, 400, 400], fill=(255, 255, 0))  # Circle
        draw.rectangle([600, 300, 800, 500], fill=(0, 255, 0))  # Square
        
        wide_img.save("assets/icons/test_wide.png")
        
        # Create a tall image (9:16 aspect ratio)
        tall_img = Image.new('RGB', (900, 1600), (100, 100, 255))  # Blue background
        draw = ImageDraw.Draw(tall_img)
        draw.text((50, 50), "TALL IMAGE (9:16)", fill=(255, 255, 255), font=None)
        draw.text((50, 100), "900x1600 pixels", fill=(255, 255, 255), font=None)
        
        # Add geometric shapes
        draw.ellipse([200, 300, 400, 500], fill=(255, 255, 0))  # Circle
        draw.rectangle([300, 700, 500, 900], fill=(0, 255, 0))  # Square
        
        tall_img.save("assets/icons/test_tall.png")
        
        # Create a square image (1:1 aspect ratio)
        square_img = Image.new('RGB', (1000, 1000), (100, 255, 100))  # Green background
        draw = ImageDraw.Draw(square_img)
        draw.text((50, 50), "SQUARE IMAGE (1:1)", fill=(0, 0, 0), font=None)
        draw.text((50, 100), "1000x1000 pixels", fill=(0, 0, 0), font=None)
        
        # Add geometric shapes
        draw.ellipse([300, 300, 700, 700], fill=(255, 255, 0))  # Circle
        draw.rectangle([200, 200, 400, 400], fill=(255, 0, 0))  # Square
        
        square_img.save("assets/icons/test_square.png")
        
        print("Created test images:")
        print("- test_wide.png (1600x900 - wide)")
        print("- test_tall.png (900x1600 - tall)")
        print("- test_square.png (1000x1000 - square)")
    
    def create_demo_script():
        """Create a script to test different scaling modes."""
        demo_code = '''#!/usr/bin/env python3
"""
Demo: Test Scaling Modes

Run this to see how different scaling modes work.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

import tkinter as tk
from gui.splash_screen import show_splash_screen

def test_scaling_mode(image_path, mode):
    """Test a specific scaling mode."""
    print(f"Testing {mode} mode with {os.path.basename(image_path)}")
    
    root = tk.Tk()
    root.withdraw()
    
    def finish():
        root.destroy()
        print(f"Finished testing {mode} mode")
    
    show_splash_screen(
        duration=3.0,
        callback=finish,
        splash_image_path=image_path,
        scale_mode=mode
    )
    
    root.mainloop()

def main():
    """Test all scaling modes with different images."""
    test_images = [
        "assets/icons/test_wide.png",
        "assets/icons/test_tall.png", 
        "assets/icons/test_square.png"
    ]
    
    modes = ["stretch", "fit", "crop"]
    
    print("Testing different scaling modes...")
    print("Close each splash screen to continue to the next test.\\n")
    
    for image in test_images:
        if os.path.exists(image):
            for mode in modes:
                test_scaling_mode(image, mode)
        else:
            print(f"Test image not found: {image}")
    
    print("\\nDemo complete!")
    print("\\nScaling Mode Summary:")
    print("- stretch: Fills screen but may distort")
    print("- fit: Preserves aspect ratio with letterboxing")
    print("- crop: Preserves aspect ratio by cropping")

if __name__ == "__main__":
    main()
'''
        
        with open("test_scaling_demo.py", "w") as f:
            f.write(demo_code)
        
        print("Created test_scaling_demo.py")
    
    def main():
        """Create test images and demo script."""
        print("Creating scaling mode test files...")
        
        # Ensure icons directory exists
        os.makedirs("assets/icons", exist_ok=True)
        
        create_test_images()
        create_demo_script()
        
        print("\\nTo test the scaling modes:")
        print("1. Run: python test_scaling_demo.py")
        print("2. Or manually copy one of the test images to assets/icons/splash.png")
        print("3. Change scale_mode in src/main.py to 'fit', 'crop', or 'stretch'")
        print("4. Run: python src/main.py")
    
    if __name__ == "__main__":
        main()
        
except ImportError:
    print("PIL (Pillow) is required. Install with: pip install Pillow")
except Exception as e:
    print(f"Error: {e}")
