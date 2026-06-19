#!/usr/bin/env python3
"""
Setup and initialization script for Python Learning App
"""

import os
import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Check if Python version is 3.8 or higher"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required!")
        print(f"Current version: {sys.version}")
        sys.exit(1)
    print(f"✓ Python version OK: {sys.version_info.major}.{sys.version_info.minor}")

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = {
        'PyQt5': 'PyQt5',
        'pygments': 'Pygments',
    }
    
    missing_packages = []
    for package_name, pip_name in required_packages.items():
        try:
            __import__(package_name)
            print(f"✓ {package_name} is installed")
        except ImportError:
            print(f"❌ {package_name} is NOT installed")
            missing_packages.append(pip_name)
    
    if missing_packages:
        print(f"\n📦 Installing missing packages: {', '.join(missing_packages)}")
        try:
            subprocess.check_call([
                sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
            ])
            print("✓ Packages installed successfully")
        except subprocess.CalledProcessError:
            print("❌ Failed to install packages")
            sys.exit(1)

def initialize_directories():
    """Create necessary directories"""
    directories = ['content', 'exercises', 'modules', 'resources']
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✓ Directory '{directory}' ready")

def initialize_database():
    """Initialize the database"""
    try:
        from database import Database
        db = Database()
        db.close()
        print("✓ Database initialized successfully")
    except Exception as e:
        print(f"❌ Failed to initialize database: {e}")
        sys.exit(1)

def create_sample_user():
    """Create a sample user for testing"""
    try:
        from database import Database
        db = Database()
        user_id = db.get_or_create_user("demo_user")
        db.close()
        print(f"✓ Demo user created with ID: {user_id}")
    except Exception as e:
        print(f"❌ Failed to create demo user: {e}")
        sys.exit(1)

def main():
    print("=" * 50)
    print("🐍 Python Learning App - Setup")
    print("=" * 50 + "\n")

    # Check Python version
    print("1️⃣  Checking Python version...")
    check_python_version()
    print()

    # Check dependencies
    print("2️⃣  Checking dependencies...")
    check_dependencies()
    print()

    # Initialize directories
    print("3️⃣  Initializing directories...")
    initialize_directories()
    print()

    # Initialize database
    print("4️⃣  Initializing database...")
    initialize_database()
    print()

    # Create sample user
    print("5️⃣  Creating demo user...")
    create_sample_user()
    print()

    print("=" * 50)
    print("✅ Setup completed successfully!")
    print("=" * 50)
    print("\n🚀 To start the application, run:")
    print("   python main.py\n")

if __name__ == '__main__':
    main()
