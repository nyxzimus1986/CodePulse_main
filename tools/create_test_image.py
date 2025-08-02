#!/usr/bin/env python3
"""
Quick Test Image Creator

Creates a simple colorful test image to verify the splash screen works.
"""

try:
    from PIL import Image, ImageDraw
    import os
    
    def create_test_image():
        """Create a simple test image."""
        # Create a 500x350 image with a gradient
        img = Image.new('RGB', (500, 350), (255, 0, 0))  # Start with red
        draw = ImageDraw.Draw(img)
        
        # Create a gradient from red to blue
        for y in range(350):
            ratio = y / 350
            r = int(255 * (1 - ratio))
            g = int(100 * ratio)
            b = int(255 * ratio)
            color = (r, g, b)
            draw.line([(0, y), (500, y)], fill=color)
        
        # Add some simple shapes
        # Yellow circle
        draw.ellipse([50, 50, 150, 150], fill=(255, 255, 0))
        
        # Green rectangle
        draw.rectangle([350, 200, 450, 300], fill=(0, 255, 0))
        
        # White text area backgrounds (where text will appear)
        # Top area for title
        draw.rectangle([0, 0, 500, 50], fill=(0, 0, 0, 128))  # Semi-transparent black
        
        # Bottom area for progress
        draw.rectangle([0, 270, 500, 350], fill=(0, 0, 0, 128))
        
        return img
    
    def main():
        """Create and save test image."""
        print("Creating test splash screen image...")
        
        # Create the image
        test_img = create_test_image()
        
        # Save it
        img_path = os.path.join("assets", "icons", "splash.png")
        test_img.save(img_path, "PNG")
        
        print(f"Test image saved: {img_path}")
        print("Run the application to test: python src/main.py")
    
    if __name__ == "__main__":
        main()
        
except ImportError:
    print("PIL (Pillow) is required. Install with: pip install Pillow")
except Exception as e:
    print(f"Error: {e}")
