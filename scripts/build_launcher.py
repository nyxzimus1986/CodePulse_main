#!/usr/bin/env python3
"""
Universal Build Launcher for CodePulse Monitor

Provides multiple build options and profiles.
"""

import sys
import argparse
import shutil
import subprocess
from pathlib import Path

from build_config import BuildConfig, BUILD_PROFILES, get_build_profile

def check_pyinstaller():
    """Ensure PyInstaller is available."""
    try:
        import PyInstaller.__main__
        return PyInstaller.__main__
    except ImportError:
        print("📦 Installing PyInstaller...")
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'pyinstaller'])
        import PyInstaller.__main__
        return PyInstaller.__main__

def clean_build(config: BuildConfig, verbose: bool = False):
    """Clean previous build artifacts."""
    if verbose:
        print("🧹 Cleaning build artifacts...")
    
    for directory in [config.build_dir, config.dist_dir]:
        if directory.exists():
            try:
                shutil.rmtree(directory)
                if verbose:
                    print(f"   ✅ Removed {directory}")
            except PermissionError:
                if verbose:
                    print(f"   ⚠️  Could not remove {directory} (in use)")

def build_executable(profile: str, config: BuildConfig, verbose: bool = False):
    """Build executable using specified profile."""
    PyInstaller = check_pyinstaller()
    
    # Get build arguments
    args = get_build_profile(profile, config)
    profile_info = BUILD_PROFILES[profile]
    
    if verbose:
        print(f"🔨 Building with profile: {profile}")
        print(f"   Description: {profile_info['description']}")
        print(f"   Name: {profile_info['name']}")
        print(f"   Arguments: {len(args)} total")
    
    try:
        # Run PyInstaller
        PyInstaller.run(args)
        
        # Check result
        exe_name = f"{profile_info['name']}.exe"
        exe_path = config.dist_dir / exe_name
        
        if exe_path.exists():
            size_mb = exe_path.stat().st_size / (1024 * 1024)
            print(f"✅ Build successful!")
            print(f"📁 Executable: {exe_path}")
            print(f"📏 Size: {size_mb:.1f} MB")
            return True
        else:
            print("❌ Build completed but executable not found")
            return False
            
    except Exception as e:
        print(f"❌ Build failed: {e}")
        return False

def copy_assets(config: BuildConfig, verbose: bool = False):
    """Copy additional assets to distribution."""
    if verbose:
        print("📂 Copying additional assets...")
    
    # Files to copy
    files_to_copy = [
        'README.md',
        'requirements.txt', 
        'CHANGELOG.md',
        'LICENSE'
    ]
    
    copied_count = 0
    for file_name in files_to_copy:
        src_path = config.project_root / file_name
        if src_path.exists():
            dst_path = config.dist_dir / file_name
            shutil.copy2(src_path, dst_path)
            if verbose:
                print(f"   ✅ Copied {file_name}")
            copied_count += 1
    
    if verbose and copied_count > 0:
        print(f"   📄 Copied {copied_count} additional files")

def main():
    """Main build launcher."""
    parser = argparse.ArgumentParser(
        description="Build CodePulse Monitor executable",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=f"""
Available build profiles:
{chr(10).join(f'  {name}: {info["description"]}' for name, info in BUILD_PROFILES.items())}

Examples:
  python build_launcher.py                    # Interactive mode
  python build_launcher.py --profile full    # Full build
  python build_launcher.py --profile minimal # Quick build
  python build_launcher.py --profile debug   # Debug build
        """
    )
    
    parser.add_argument(
        '--profile', 
        choices=list(BUILD_PROFILES.keys()),
        help='Build profile to use'
    )
    parser.add_argument(
        '--no-clean', 
        action='store_true',
        help='Skip cleaning previous builds'
    )
    parser.add_argument(
        '--no-assets',
        action='store_true', 
        help='Skip copying additional assets'
    )
    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Verbose output'
    )
    
    args = parser.parse_args()
    
    # Initialize configuration
    config = BuildConfig()
    
    # Header
    print("🚀 CodePulse Monitor Build Launcher")
    print("=" * 50)
    
    # Interactive profile selection if not specified
    if not args.profile:
        print("\nAvailable build profiles:")
        for i, (name, info) in enumerate(BUILD_PROFILES.items(), 1):
            print(f"  {i}. {name}: {info['description']}")
        
        while True:
            try:
                choice = input(f"\nSelect profile (1-{len(BUILD_PROFILES)}) or 'full' by name: ").strip()
                
                # Try number first
                if choice.isdigit():
                    idx = int(choice) - 1
                    if 0 <= idx < len(BUILD_PROFILES):
                        args.profile = list(BUILD_PROFILES.keys())[idx]
                        break
                
                # Try name
                if choice in BUILD_PROFILES:
                    args.profile = choice
                    break
                
                print("Invalid selection. Please try again.")
                
            except KeyboardInterrupt:
                print("\n\nBuild cancelled.")
                return
    
    # Clean previous builds
    if not args.no_clean:
        clean_build(config, args.verbose)
    
    # Build executable
    success = build_executable(args.profile, config, args.verbose)
    
    if success and not args.no_assets:
        copy_assets(config, args.verbose)
    
    # Summary
    if success:
        print(f"\n🎉 Build completed successfully!")
        exe_name = BUILD_PROFILES[args.profile]['name']
        print(f"   Ready to distribute: dist/{exe_name}.exe")
    else:
        print(f"\n❌ Build failed!")
        sys.exit(1)

if __name__ == "__main__":
    main()
