"""
Launch Script for CodePulse Monitor

Handles dependency checking and application startup.
"""

import sys
import subprocess
import importlib.util
from pathlib import Path

def check_dependency(package_name, install_name=None):
    """Check if a package is installed."""
    if install_name is None:
        install_name = package_name
    
    try:
        importlib.import_module(package_name)
        return True
    except ImportError:
        return False

def main():
    """Main launch function."""
    print("🚀 CodePulse Monitor Launcher")
    print("=" * 40)
    
    # Check core dependencies
    missing_core = []
    if not check_dependency('watchdog'):
        missing_core.append('watchdog')
    
    if missing_core:
        print("❌ Missing core dependencies:")
        for dep in missing_core:
            print(f"   • {dep}")
        print(f"\nInstall with: pip install {' '.join(missing_core)}")
        return False
    
    # Check optional dependencies
    optional_deps = {
        'psutil': 'Process monitoring',
        'pystray': 'System tray support', 
        'PIL': 'Icon rendering (Pillow)'
    }
    
    print("✅ Core dependencies OK")
    print("\n🔍 Optional Dependencies:")
    
    available_features = []
    missing_optional = []
    
    for dep, description in optional_deps.items():
        if check_dependency(dep):
            print(f"   ✅ {dep} - {description}")
            available_features.append(description)
        else:
            print(f"   ❌ {dep} - {description}")
            missing_optional.append(dep)
    
    if missing_optional:
        print(f"\n💡 Install optional features with:")
        install_cmd = "pip install " + " ".join(missing_optional)
        if 'PIL' in missing_optional:
            install_cmd = install_cmd.replace('PIL', 'Pillow')
        print(f"   {install_cmd}")
    
    print(f"\n🎯 Available Features: {len(available_features)}/{len(optional_deps)}")
    
    # Launch the application
    print("\n🚀 Starting CodePulse Monitor...")
    script_path = Path(__file__).parent / "src" / "main.py"
    
    try:
        subprocess.run([sys.executable, str(script_path)], check=False)
    except Exception as e:
        print(f"❌ Failed to start application: {e}")
        return False
    
    return True

if __name__ == "__main__":
    main()
