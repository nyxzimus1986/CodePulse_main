#!/usr/bin/env python3
"""
Build Script for CodePulse Monitor

Creates a standalone executable using PyInstaller.
"""

import os
import sys
import shutil
from pathlib import Path
import PyInstaller.__main__

def main():
    """Main build function."""
    # Get project paths
    project_root = Path(__file__).parent
    src_dir = project_root / "src"
    main_script = src_dir / "main.py"
    build_dir = project_root / "build"
    dist_dir = project_root / "dist"
    
    # Clean previous builds
    if build_dir.exists():
        shutil.rmtree(build_dir)
    
    # Try to remove dist directory, but continue if it fails (exe might be running)
    if dist_dir.exists():
        try:
            shutil.rmtree(dist_dir)
        except PermissionError:
            print("Warning: Could not remove dist directory (executable may be running)")
            print("Please close any running instances and try again, or delete manually")
    
    print("Building CodePulse Monitor executable...")
    
    # PyInstaller arguments
    args = [
        str(main_script),
        '--name=CodePulse_Monitor',
        '--onefile',
        '--windowed',  # No console window
        '--add-data=config;config',
        '--add-data=assets;assets',
        f'--distpath={dist_dir}',
        f'--workpath={build_dir}',
        '--clean',
        '--noconfirm',
    ]
    
    # Add icon if available
    icon_path = project_root / "assets" / "icons" / "app.ico"
    if icon_path.exists():
        args.append(f'--icon={icon_path}')
    
    try:
        # Run PyInstaller
        PyInstaller.__main__.run(args)
        
        print(f"\nBuild completed successfully!")
        print(f"Executable location: {dist_dir / 'CodePulse_Monitor.exe'}")
        
        # Copy additional files to dist
        config_src = project_root / "config"
        config_dst = dist_dir / "config"
        if config_src.exists():
            shutil.copytree(config_src, config_dst, dirs_exist_ok=True)
            print(f"Copied config files to: {config_dst}")
        
        # Copy assets folder (includes custom splash screen and icons)
        assets_src = project_root / "assets"
        assets_dst = dist_dir / "assets"
        if assets_src.exists():
            shutil.copytree(assets_src, assets_dst, dirs_exist_ok=True)
            print(f"Copied assets to: {assets_dst}")
            
            # Check if custom splash screen exists
            splash_file = assets_dst / "icons" / "splash.png"
            if splash_file.exists():
                print(f"✅ Custom splash screen included: {splash_file}")
            else:
                print("ℹ️  No custom splash screen found - using default")
        
    except Exception as e:
        print(f"Build failed: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
