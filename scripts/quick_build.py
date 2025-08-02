#!/usr/bin/env python3
"""
Quick Build Script for CodePulse Monitor

Fast development build without full feature checking.
"""

import os
import sys
import shutil
from pathlib import Path

def main():
    """Quick build function."""
    print("⚡ CodePulse Monitor Quick Build")
    print("=" * 40)
    
    # Import PyInstaller
    try:
        import PyInstaller.__main__
    except ImportError:
        print("Installing PyInstaller...")
        import subprocess
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'pyinstaller'])
        import PyInstaller.__main__
    
    # Get project paths
    project_root = Path(__file__).parent
    src_dir = project_root / "src"
    main_script = src_dir / "main.py"
    build_dir = project_root / "build"
    dist_dir = project_root / "dist"
    
    # Clean previous builds
    print("🧹 Cleaning...")
    if build_dir.exists():
        shutil.rmtree(build_dir)
    if dist_dir.exists():
        try:
            shutil.rmtree(dist_dir)
        except PermissionError:
            print("⚠️  Dist directory in use - continuing anyway")
    
    print("🔨 Building (quick)...")
    
    # Quick build arguments - minimal
    args = [
        str(main_script),
        '--name=CodePulse_Monitor_Dev',
        '--onefile',
        '--windowed',
        '--add-data=config;config', 
        '--add-data=assets;assets',
        f'--distpath={dist_dir}',
        f'--workpath={build_dir}',
        '--clean',
        '--noconfirm',
        # Only essential hidden imports
        '--hidden-import=watchdog.observers',
        '--hidden-import=watchdog.events',
    ]
    
    # Add icon if available
    icon_path = project_root / "assets" / "icons" / "app.ico"
    if icon_path.exists():
        args.append(f'--icon={icon_path}')
    
    try:
        PyInstaller.__main__.run(args)
        
        exe_path = dist_dir / 'CodePulse_Monitor_Dev.exe'
        print(f"\n✅ Quick build complete!")
        print(f"📁 Executable: {exe_path}")
        
        if exe_path.exists():
            size_mb = exe_path.stat().st_size / (1024 * 1024)
            print(f"📏 Size: {size_mb:.1f} MB")
        
        return True
        
    except Exception as e:
        print(f"❌ Quick build failed: {e}")
        return False

if __name__ == "__main__":
    success = main()
    if not success:
        sys.exit(1)
