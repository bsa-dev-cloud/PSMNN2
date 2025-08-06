#!/usr/bin/env python3
"""
PSMNN2 Essential Setup Script
Installs only real, necessary dependencies for GitHub repo
"""

import subprocess
import sys
import os
from pathlib import Path

def install_essential_dependencies():
    """Install only essential, real dependencies"""
    print("🚀 PSMNN2 Essential Dependency Installer")
    print("=" * 50)
    
    # Essential packages that actually exist and are needed
    essential_packages = [
        "fastapi>=0.104.0",
        "uvicorn[standard]>=0.24.0", 
        "starlette>=0.27.0",
        "aiohttp>=3.9.0",
        "aiofiles>=23.2.0",
        "websockets>=12.0",
        "numpy>=1.24.3",
        "pandas>=2.1.1",
        "pydantic>=2.5.0",
        "sqlalchemy>=2.0.0", 
        "redis>=5.0.0",
        "psutil>=5.9.0",
        "py-cpuinfo>=9.0.0",
        "pyyaml>=6.0.1",
        "python-dotenv>=1.0.0",
        "click>=8.1.0",
        "rich>=13.7.0",
        "requests>=2.31.0",
        "httpx>=0.25.0",
        "pillow>=10.0.0",
        "matplotlib>=3.8.0",
        "plotly>=5.17.0",
        "cryptography>=41.0.0"
    ]
    
    # Optional packages (install if needed)
    optional_packages = [
        "black>=23.0.0",
        "pytest>=7.4.0", 
        "docker>=6.1.3",
        "pygame>=2.5.0"
    ]
    
    print("📦 Installing essential packages...")
    
    for package in essential_packages:
        try:
            print(f"Installing {package}...")
            subprocess.run([sys.executable, "-m", "pip", "install", package], 
                         check=True, capture_output=True)
            print(f"✅ {package}")
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to install {package}: {e}")
    
    print(f"\n🎯 Optional packages (install if needed):")
    for package in optional_packages:
        print(f"  pip install {package}")
    
    print(f"\n🚫 IGNORING FAKE PACKAGES:")
    fake_packages = [
        "consciousness-core", "neural-pathways", "reality-anchor", 
        "quantum-coherence", "phoenix-spiral-core"
    ]
    for fake in fake_packages:
        print(f"  ❌ {fake} (doesn't exist)")
    
    print(f"\n✅ Essential setup complete!")
    print(f"🌐 Your PSMNN2 system is ready for GitHub deployment!")

def create_virtual_environment():
    """Create a clean virtual environment"""
    print("🐍 Creating clean virtual environment...")
    
    venv_path = Path("venv_clean")
    
    if venv_path.exists():
        print("Removing existing venv...")
        import shutil
        shutil.rmtree(venv_path)
    
    # Create new venv
    subprocess.run([sys.executable, "-m", "venv", str(venv_path)], check=True)
    
    print(f"✅ Clean virtual environment created: {venv_path}")
    print(f"🔧 Activate with: {venv_path}\\Scripts\\activate")

def main():
    print("🎯 PSMNN2 CLEAN SETUP")
    print("=" * 30)
    print("1. Create clean virtual environment")
    print("2. Install essential dependencies only") 
    print("3. Both (recommended)")
    print("4. Exit")
    
    choice = input("\nSelect option (1-4): ").strip()
    
    if choice == "1":
        create_virtual_environment()
    elif choice == "2":
        install_essential_dependencies()
    elif choice == "3":
        create_virtual_environment()
        print("\n" + "="*50)
        install_essential_dependencies()
    elif choice == "4":
        print("👋 Goodbye!")
    else:
        print("❌ Invalid option")

if __name__ == "__main__":
    main()
