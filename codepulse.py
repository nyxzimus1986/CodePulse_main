#!/usr/bin/env python3
"""
CodePulse Monitor - Main Entry Point

A NASA-grade file monitoring and process management system with advanced features.
"""

import sys
import os
from pathlib import Path

# Add src directory to Python path
project_root = Path(__file__).parent
src_path = project_root / "src"
sys.path.insert(0, str(src_path))

def main():
    """Main entry point for CodePulse Monitor."""
    try:
        from main import main as src_main
        src_main()
    except ImportError as e:
        print(f"Error importing main module: {e}")
        print("Make sure all dependencies are installed.")
        print("Run: pip install -r requirements.txt")
        sys.exit(1)
    except Exception as e:
        print(f"Error starting CodePulse Monitor: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
