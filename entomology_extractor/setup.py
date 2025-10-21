#!/usr/bin/env python3
"""
Setup script for Entomological Data Extractor
Helps users configure the environment and verify installation
"""

import os
import sys
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def check_dependencies():
    """Check if required dependencies are installed"""
    required_packages = [
        'google.generativeai',
        'dotenv', 
        'pandas',
        'pathlib'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package}")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
        print("Run: pip install -r requirements.txt")
        return False
    
    return True

def setup_environment():
    """Setup the environment configuration"""
    base_dir = Path(__file__).parent
    config_dir = base_dir / "config"
    env_file = config_dir / ".env"
    template_file = config_dir / "env_template.txt"
    
    print("\n🔧 Setting up environment...")
    
    # Create config directory if it doesn't exist
    config_dir.mkdir(exist_ok=True)
    
    # Check if .env file exists
    if env_file.exists():
        print("✅ .env file already exists")
        return True
    
    # Create .env file from template
    if template_file.exists():
        print("📝 Creating .env file from template...")
        with open(template_file, 'r') as f:
            template_content = f.read()
        
        with open(env_file, 'w') as f:
            f.write(template_content)
        
        print("✅ .env file created")
        print("⚠️  Please edit config/.env and add your Gemini API key")
        return True
    else:
        print("❌ Template file not found")
        return False

def check_directories():
    """Check if required directories exist"""
    base_dir = Path(__file__).parent
    required_dirs = ['input', 'output', 'logs', 'logs/gemini_responses', 'logs/extraction_history']
    
    print("\n📁 Checking directories...")
    
    for dir_name in required_dirs:
        dir_path = base_dir / dir_name
        if dir_path.exists():
            print(f"✅ {dir_name}/")
        else:
            print(f"❌ {dir_name}/ - creating...")
            dir_path.mkdir(parents=True, exist_ok=True)
            print(f"✅ {dir_name}/ created")

def check_api_key():
    """Check if API key is configured"""
    print("\n🔑 Checking API key configuration...")
    
    try:
        from dotenv import load_dotenv
        base_dir = Path(__file__).parent
        env_file = base_dir / "config" / ".env"
        
        if not env_file.exists():
            print("❌ .env file not found")
            return False
        
        load_dotenv(env_file)
        api_key = os.getenv('GEMINI_API_KEY')
        
        if not api_key or api_key == 'your_api_key_here':
            print("❌ API key not configured")
            print("Please edit config/.env and set your GEMINI_API_KEY")
            return False
        
        print("✅ API key configured")
        return True
        
    except Exception as e:
        print(f"❌ Error checking API key: {str(e)}")
        return False

def main():
    """Main setup function"""
    print("🐝 Entomological Data Extractor - Setup")
    print("=" * 45)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Check dependencies
    print("\n📦 Checking dependencies...")
    if not check_dependencies():
        print("\n❌ Please install missing dependencies first")
        sys.exit(1)
    
    # Setup environment
    if not setup_environment():
        print("\n❌ Failed to setup environment")
        sys.exit(1)
    
    # Check directories
    check_directories()
    
    # Check API key
    api_configured = check_api_key()
    
    print("\n" + "=" * 45)
    if api_configured:
        print("🎉 Setup completed successfully!")
        print("\nNext steps:")
        print("1. Add PDF files to the input/ directory")
        print("2. Run: python main.py")
        print("3. Check output/ directory for results")
    else:
        print("⚠️  Setup completed with warnings")
        print("\nPlease:")
        print("1. Edit config/.env and add your Gemini API key")
        print("2. Add PDF files to the input/ directory")
        print("3. Run: python main.py")
    
    print("\nFor help, run: python main.py --help")

if __name__ == "__main__":
    main()

