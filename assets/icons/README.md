# Icons Folder

This folder contains application icons and splash screen images.

## How to Add Custom Window Icon

### Method 1: Use the Icon Generator (Easiest)
1. Run `python create_icon.py` from the project root
2. This creates both `app.png` and `app.ico` with a sample design
3. Restart the application to see your icon

### Method 2: Use Your Own Icon
1. Place your icon file in this folder with one of these names:
   - `app.ico` (Windows ICO format - recommended)
   - `app.png` (PNG format)
   - `icon.ico` (alternative ICO name)
   - `icon.png` (alternative PNG name)

2. **Icon Requirements:**
   - **ICO files**: Should contain multiple sizes (16x16, 24x24, 32x32, 48x48, 64x64)
   - **PNG files**: Recommend 64x64 pixels for best quality
   - **Formats supported**: ICO, PNG, GIF

### Method 3: Convert Existing Images
If you have a PNG/JPG image you want to use:

```python
from PIL import Image

# Load your image
img = Image.open("your_image.png")

# Resize to 64x64
img_resized = img.resize((64, 64), Image.Resampling.LANCZOS)

# Save as PNG
img_resized.save("assets/icons/app.png")

# Or save as ICO with multiple sizes
sizes = [16, 24, 32, 48, 64]
img_resized.save("assets/icons/app.ico", format='ICO', 
                sizes=[(s, s) for s in sizes])
```

## Icon Priority Order
The application will look for icons in this order:
1. `app.ico` (highest priority)
2. `app.png`
3. `icon.ico`
4. `icon.png`

If no custom icon is found, the default tkinter icon is removed (no icon shown).

## Splash Screen Configuration
The splash screen supports three scaling modes for custom images:

### "stretch"
- Stretches image to exactly 500x350 pixels
- May distort aspect ratio if image proportions don't match

### "fit" (Default)
- Scales image to fit within 500x350 while preserving aspect ratio
- Adds space if needed

### "crop"
- Scales image to fill 500x350 and crops excess
- Preserves aspect ratio but may cut off parts

Change the scale mode in `src/main.py`:
```python
scale_mode="fit"    # or "stretch", "crop"
```

## Current Files
- `app.ico` - Application window icon (ICO format)
- `app.png` - Application window icon (PNG format)
- `splash.png` - Custom splash screen background image
