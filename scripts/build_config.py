"""
Build Configuration for CodePulse Monitor

Centralized build settings and utilities.
"""

import os
import sys
from pathlib import Path
from typing import List, Dict, Any

class BuildConfig:
    """Build configuration manager."""
    
    def __init__(self, project_root: Path = None):
        """Initialize build configuration."""
        self.project_root = project_root or Path(__file__).parent
        self.src_dir = self.project_root / "src"
        self.main_script = self.src_dir / "main.py"
        self.build_dir = self.project_root / "build"
        self.dist_dir = self.project_root / "dist"
        self.assets_dir = self.project_root / "assets"
        self.config_dir = self.project_root / "config"
    
    def get_base_args(self, name: str = "CodePulse_Monitor") -> List[str]:
        """Get base PyInstaller arguments."""
        return [
            str(self.main_script),
            f'--name={name}',
            '--onefile',
            '--windowed',
            '--add-data=config;config',
            '--add-data=assets;assets',
            f'--distpath={self.dist_dir}',
            f'--workpath={self.build_dir}',
            '--clean',
            '--noconfirm',
        ]
    
    def get_hidden_imports(self, include_optional: bool = True) -> List[str]:
        """Get hidden import arguments."""
        imports = [
            # Core imports
            '--hidden-import=watchdog',
            '--hidden-import=watchdog.observers',
            '--hidden-import=watchdog.events',
            # GUI imports
            '--hidden-import=tkinter',
            '--hidden-import=tkinter.ttk',
            '--hidden-import=tkinter.filedialog',
            '--hidden-import=tkinter.messagebox',
        ]
        
        if include_optional:
            imports.extend([
                # Optional feature imports
                '--hidden-import=psutil',
                '--hidden-import=pystray',
                '--hidden-import=PIL',
                '--hidden-import=PIL.Image',
                '--hidden-import=PIL.ImageDraw',
                '--hidden-import=PIL.ImageTk',
            ])
        
        return imports
    
    def get_icon_args(self) -> List[str]:
        """Get icon-related arguments."""
        args = []
        
        # App icon
        icon_path = self.assets_dir / "icons" / "app.ico"
        if icon_path.exists():
            args.append(f'--icon={icon_path}')
        
        # Splash screen
        splash_path = self.assets_dir / "icons" / "splash.png"
        if splash_path.exists():
            args.append(f'--splash={splash_path}')
        
        return args
    
    def get_full_args(self, name: str = "CodePulse_Monitor") -> List[str]:
        """Get complete PyInstaller arguments for full build."""
        args = self.get_base_args(name)
        args.extend(self.get_hidden_imports(include_optional=True))
        args.extend(self.get_icon_args())
        return args
    
    def get_minimal_args(self, name: str = "CodePulse_Monitor_Minimal") -> List[str]:
        """Get minimal PyInstaller arguments for quick build."""
        args = self.get_base_args(name)
        args.extend(self.get_hidden_imports(include_optional=False))
        args.extend(self.get_icon_args())
        return args
    
    def get_debug_args(self, name: str = "CodePulse_Monitor_Debug") -> List[str]:
        """Get debug PyInstaller arguments."""
        args = self.get_base_args(name)
        args.extend(self.get_hidden_imports(include_optional=True))
        args.extend(self.get_icon_args())
        
        # Debug-specific args
        args.extend([
            '--debug=all',
            '--console',  # Show console for debugging
        ])
        
        return args

# Build profiles
BUILD_PROFILES = {
    'full': {
        'name': 'CodePulse_Monitor',
        'description': 'Full build with all features',
        'method': 'get_full_args'
    },
    'minimal': {
        'name': 'CodePulse_Monitor_Minimal', 
        'description': 'Minimal build for quick testing',
        'method': 'get_minimal_args'
    },
    'debug': {
        'name': 'CodePulse_Monitor_Debug',
        'description': 'Debug build with console output',
        'method': 'get_debug_args'
    }
}

def get_build_profile(profile_name: str, config: BuildConfig) -> List[str]:
    """Get build arguments for a specific profile."""
    if profile_name not in BUILD_PROFILES:
        raise ValueError(f"Unknown build profile: {profile_name}")
    
    profile = BUILD_PROFILES[profile_name]
    method = getattr(config, profile['method'])
    return method(profile['name'])

if __name__ == "__main__":
    # Demo usage
    config = BuildConfig()
    
    print("Build Configuration Demo")
    print("=" * 30)
    
    for profile_name, profile_info in BUILD_PROFILES.items():
        print(f"\n{profile_name.upper()}: {profile_info['description']}")
        args = get_build_profile(profile_name, config)
        print(f"  Arguments: {len(args)} total")
        print(f"  Name: {profile_info['name']}")
