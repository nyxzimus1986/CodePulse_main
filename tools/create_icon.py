#!/usr/bin/env python3
"""
Create a sample window icon for CodePulse Monitor
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_sample_icon():
    """Create a sample icon for the application."""
    
    # Create a 64x64 icon (good for window icon)
    size = 64
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))  # Transparent background
    draw = ImageDraw.Draw(img)
    
    # Draw a circular background
    circle_color = (46, 125, 50, 255)  # Green color
    draw.ellipse([4, 4, size-4, size-4], fill=circle_color)
    
    # Draw a pulse/wave pattern
    wave_color = (255, 255, 255, 255)  # White
    
    # Draw pulse lines
    center_y = size // 2
    for i in range(3):
        y_offset = (i - 1) * 8
        # Horizontal baseline
        draw.line([12, center_y + y_offset, size-12, center_y + y_offset], 
                 fill=wave_color, width=2)
        # Pulse peaks
        if i == 1:  # Middle line gets the pulse
            points = [
                (16, center_y + y_offset),
                (20, center_y + y_offset - 8),
                (24, center_y + y_offset + 12),
                (28, center_y + y_offset - 16),
                (32, center_y + y_offset + 16),
                (36, center_y + y_offset - 12),
                (40, center_y + y_offset + 8),
                (44, center_y + y_offset),
                (size-16, center_y + y_offset)
            ]
            for j in range(len(points) - 1):
                draw.line([points[j], points[j+1]], fill=wave_color, width=2)
    
    # Save as PNG (for PhotoImage)
    png_path = os.path.join("assets", "icons", "app.png")
    img.save(png_path, "PNG")
    print(f"Created PNG icon: {png_path}")
    
    # Also create different sizes for ICO file
    icon_sizes = [16, 24, 32, 48, 64]
    icon_images = []
    
    for icon_size in icon_sizes:
        # Resize the image for this size
        resized = img.resize((icon_size, icon_size), Image.Resampling.LANCZOS)
        icon_images.append(resized)
    
    # Save as ICO file (best for Windows)
    ico_path = os.path.join("assets", "icons", "app.ico")
    icon_images[0].save(ico_path, format='ICO', sizes=[(s, s) for s in icon_sizes])
    print(f"Created ICO icon: {ico_path}")
    
    print("\nIcon files created successfully!")
    print("The application will now use your custom icon.")
    
    return png_path, ico_path

if __name__ == "__main__":
    # Ensure icons directory exists
    os.makedirs(os.path.join("assets", "icons"), exist_ok=True)
    
    try:
        png_path, ico_path = create_sample_icon()
        print(f"\n✅ Custom icon created!")
        print(f"   PNG: {png_path}")
        print(f"   ICO: {ico_path}")
        print(f"\n🔄 Run the application to see your custom icon!")
    except ImportError:
        print("❌ PIL/Pillow is required to create icons")
        print("   Install with: pip install Pillow")
    except Exception as e:
        print(f"❌ Error creating icon: {e}")
