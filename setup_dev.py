#!/usr/bin/env python3
"""
Development setup script for AI 300 Pharmacy Study App
Run this script to set up the development environment
"""

import os
import subprocess
import sys

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e.stderr}")
        return False

def main():
    print("🎵 Setting up AI 300 Pharmacy Study App development environment...")
    print("=" * 60)
    
    # Check if Python is available
    if not run_command("python --version", "Checking Python version"):
        print("❌ Python is not installed or not in PATH")
        sys.exit(1)
    
    # Create virtual environment
    if not os.path.exists("venv"):
        if not run_command("python -m venv venv", "Creating virtual environment"):
            sys.exit(1)
    else:
        print("✅ Virtual environment already exists")
    
    # Activate virtual environment and install dependencies
    if os.name == 'nt':  # Windows
        activate_cmd = "venv\\Scripts\\activate"
        pip_cmd = "venv\\Scripts\\pip"
    else:  # Unix/Linux/macOS
        activate_cmd = "source venv/bin/activate"
        pip_cmd = "venv/bin/pip"
    
    # Install requirements
    if not run_command(f"{pip_cmd} install -r requirements.txt", "Installing dependencies"):
        sys.exit(1)
    
    # Install development dependencies
    dev_deps = [
        "pytest",
        "pytest-cov",
        "flake8",
        "black",
        "isort"
    ]
    
    for dep in dev_deps:
        if not run_command(f"{pip_cmd} install {dep}", f"Installing {dep}"):
            print(f"⚠️  Warning: Failed to install {dep}")
    
    print("\n" + "=" * 60)
    print("🎉 Development environment setup complete!")
    print("\n📋 Next steps:")
    print("1. Activate the virtual environment:")
    if os.name == 'nt':
        print("   venv\\Scripts\\activate")
    else:
        print("   source venv/bin/activate")
    print("2. Run the app:")
    print("   streamlit run app.py --server.headless true")
    print("3. Open http://localhost:8501 in your browser")
    print("\n🤝 Happy coding!")

if __name__ == "__main__":
    main()

