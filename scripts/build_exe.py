#!/usr/bin/env python3
"""
Enhanced Build Script for CodePulse Monitor

Creates a standalone executable using PyInstaller with all features included.
Includes optimizations for splash screen animation in exe environment.
"""

import os
import sys
import shutil
import subprocess
import importlib.util
from pathlib import Path

def check_dependency(package_name):
    """Check if a package is installed."""
    try:
        importlib.import_module(package_name)
        return True
    except ImportError:
        return False

def install_dependencies():
    """Install required and optional dependencies."""
    print("🔍 Checking dependencies...")
    
    # Core dependencies
    core_deps = ['watchdog']
    missing_core = [dep for dep in core_deps if not check_dependency(dep)]
    
    if missing_core:
        print(f"❌ Missing core dependencies: {', '.join(missing_core)}")
        print("Installing core dependencies...")
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install'] + missing_core)
            print("✅ Core dependencies installed")
        except subprocess.CalledProcessError:
            print("❌ Failed to install core dependencies")
            return False
    else:
        print("✅ Core dependencies OK")
    
    # Optional dependencies for enhanced features
    optional_deps = ['psutil', 'pystray', 'Pillow']
    missing_optional = []
    available_optional = []
    
    for dep in optional_deps:
        dep_check = dep.replace('Pillow', 'PIL')  # PIL check for Pillow
        if check_dependency(dep_check):
            available_optional.append(dep)
        else:
            missing_optional.append(dep)
    
    if available_optional:
        print(f"✅ Optional features available: {', '.join(available_optional)}")
    
    if missing_optional:
        print(f"⚠️  Optional features missing: {', '.join(missing_optional)}")
        response = input("Install optional dependencies for full features? (y/n): ").lower().strip()
        
        if response in ['y', 'yes']:
            try:
                subprocess.check_call([sys.executable, '-m', 'pip', 'install'] + missing_optional)
                print("✅ Optional dependencies installed")
            except subprocess.CalledProcessError:
                print("⚠️  Some optional dependencies failed to install (continuing anyway)")
    
    return True

def main():
    """Main build function."""
    print("🚀 CodePulse Monitor Enhanced Build Script")
    print("=" * 50)
    
    # Install dependencies
    if not install_dependencies():
        print("❌ Dependency installation failed")
        return False
    
    # Import PyInstaller after ensuring it's available
    try:
        import PyInstaller.__main__
    except ImportError:
        print("Installing PyInstaller...")
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'pyinstaller'])
        import PyInstaller.__main__
    
    # Get project paths
    project_root = Path(__file__).parent
    src_dir = project_root / "src"
    main_script = src_dir / "main.py"
    build_dir = project_root / "build"
    dist_dir = project_root / "dist"
    
    # Clean previous builds
    print("\n🧹 Cleaning previous builds...")
    if build_dir.exists():
        shutil.rmtree(build_dir)
        print("✅ Removed build directory")
    
    # Try to remove dist directory, but continue if it fails (exe might be running)
    if dist_dir.exists():
        try:
            shutil.rmtree(dist_dir)
            print("✅ Removed dist directory")
        except PermissionError:
            print("⚠️  Could not remove dist directory (executable may be running)")
            print("   Please close any running instances and try again, or delete manually")
    
    print("\n🔨 Building CodePulse Monitor executable...")
    
    # Enhanced PyInstaller arguments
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
        # Hidden imports for optional dependencies
        '--hidden-import=psutil',
        '--hidden-import=pystray',
        '--hidden-import=PIL',
        '--hidden-import=PIL.Image',
        '--hidden-import=PIL.ImageDraw',
        '--hidden-import=PIL.ImageTk',
        # Core hidden imports
        '--hidden-import=watchdog',
        '--hidden-import=watchdog.observers',
        '--hidden-import=watchdog.events',
        # GUI hidden imports
        '--hidden-import=tkinter',
        '--hidden-import=tkinter.ttk',
        '--hidden-import=tkinter.filedialog',
        '--hidden-import=tkinter.messagebox',
    ]
    
    # Add icon if available
    icon_path = project_root / "assets" / "icons" / "app.ico"
    if icon_path.exists():
        args.append(f'--icon={icon_path}')
        print(f"✅ Using custom icon: {icon_path}")
    else:
        print("ℹ️  No custom icon found - using default")
    
    # Add splash screen if available
    splash_path = project_root / "assets" / "icons" / "splash.png"
    if splash_path.exists():
        args.extend([
            f'--splash={splash_path}',
        ])
        print(f"✅ Using custom splash screen: {splash_path}")
    
    try:
        print("\n⚙️  Running PyInstaller...")
        print("   This may take several minutes...")
        
        # Run PyInstaller
        PyInstaller.__main__.run(args)
        
        print(f"\n🎉 Build completed successfully!")
        exe_path = dist_dir / 'CodePulse_Monitor.exe'
        print(f"📁 Executable location: {exe_path}")
        
        # Copy additional files to dist
        print("\n📂 Copying additional files...")
        
        # Copy config files
        config_src = project_root / "config"
        config_dst = dist_dir / "config"
        if config_src.exists():
            shutil.copytree(config_src, config_dst, dirs_exist_ok=True)
            print(f"✅ Copied config files to: {config_dst}")
        
        # Copy assets folder (includes custom splash screen and icons)
        assets_src = project_root / "assets"
        assets_dst = dist_dir / "assets"
        if assets_src.exists():
            shutil.copytree(assets_src, assets_dst, dirs_exist_ok=True)
            print(f"✅ Copied assets to: {assets_dst}")
            
            # Check if custom splash screen exists
            splash_file = assets_dst / "icons" / "splash.png"
            if splash_file.exists():
                print(f"✅ Custom splash screen included: {splash_file}")
            else:
                print("ℹ️  No custom splash screen found - using default")
        
        # Copy documentation
        docs_to_copy = ['README.md', 'requirements.txt', 'CHANGELOG.md']
        for doc in docs_to_copy:
            doc_src = project_root / doc
            if doc_src.exists():
                shutil.copy2(doc_src, dist_dir)
                print(f"✅ Copied: {doc}")
        
        # Create launch scripts
        create_launch_scripts(dist_dir)
        
        # Display build summary
        print_build_summary(exe_path, dist_dir)
        
        return True
        
    except Exception as e:
        print(f"❌ Build failed: {str(e)}")
        return False

def create_launch_scripts(dist_dir):
    """Create convenient launch scripts."""
    print("\n📝 Creating launch scripts...")
    
    # Windows batch file
    batch_content = """@echo off
echo Starting CodePulse Monitor...
echo.
"%~dp0CodePulse_Monitor.exe"
if errorlevel 1 (
    echo.
    echo Application encountered an error.
    pause
)
"""
    
    batch_path = dist_dir / "Launch_CodePulse_Monitor.bat"
    with open(batch_path, 'w') as f:
        f.write(batch_content)
    print(f"✅ Created: {batch_path}")
    
    # PowerShell script  
    ps_content = """# CodePulse Monitor Launcher
Write-Host "Starting CodePulse Monitor..." -ForegroundColor Green
Write-Host ""

$exePath = Join-Path $PSScriptRoot "CodePulse_Monitor.exe"

if (Test-Path $exePath) {
    try {
        & $exePath
    }
    catch {
        Write-Host "Error starting application: $_" -ForegroundColor Red
        Read-Host "Press Enter to continue..."
    }
} else {
    Write-Host "CodePulse_Monitor.exe not found!" -ForegroundColor Red
    Read-Host "Press Enter to continue..."
}
"""
    
    ps_path = dist_dir / "Launch_CodePulse_Monitor.ps1"
    with open(ps_path, 'w') as f:
        f.write(ps_content)
    print(f"✅ Created: {ps_path}")

def print_build_summary(exe_path, dist_dir):
    """Print build summary information."""
    print("\n" + "="*60)
    print("🎯 BUILD SUMMARY")
    print("="*60)
    
    if exe_path.exists():
        exe_size = exe_path.stat().st_size / (1024 * 1024)  # MB
        print(f"📦 Executable: {exe_path}")
        print(f"📏 Size: {exe_size:.1f} MB")
    
    # Check for optional features
    features = []
    
    # Check if dependencies were included
    try:
        import psutil
        features.append("✅ Process Monitor")
    except ImportError:
        features.append("❌ Process Monitor (psutil missing)")
    
    try:
        import pystray
        features.append("✅ System Tray")
    except ImportError:
        features.append("❌ System Tray (pystray missing)")
    
    try:
        from PIL import Image
        features.append("✅ Icon Support")
    except ImportError:
        features.append("❌ Icon Support (Pillow missing)")
    
    print(f"\n🔧 Features included:")
    for feature in features:
        print(f"   {feature}")
    
    print(f"\n📁 Distribution folder: {dist_dir}")
    print(f"\n🚀 Ready to distribute!")
    print("   • Run CodePulse_Monitor.exe directly")
    print("   • Or use Launch_CodePulse_Monitor.bat")
    print("   • Or use Launch_CodePulse_Monitor.ps1")
    
    print("\n💡 Installation Tips:")
    print("   • Copy entire dist folder to target location")
    print("   • Ensure assets/ and config/ folders are included")
    print("   • No Python installation required on target machine")

if __name__ == "__main__":
    success = main()
    
    if success:
        print("\n🎉 Build process completed successfully!")
        input("\nPress Enter to exit...")
    else:
        print("\n❌ Build process failed!")
        input("\nPress Enter to exit...")
        sys.exit(1)
