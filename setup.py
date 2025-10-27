#!/usr/bin/env python3
"""
setup.py - Setup script for DU_OrePoolAdmin

This script helps set up the DU_OrePoolAdmin tool for first-time users.
"""

import os
import sys
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 6):
        print("❌ Error: Python 3.6 or higher is required")
        print(f"   Current version: {sys.version}")
        return False
    
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def check_files():
    """Check if all required files are present"""
    required_files = [
        "OrePoolAdmin.py",
        "ChangeOrePools.py",
        "OrePoolGenerator.py",
        "README.md",
        "LICENSE"
    ]
    
    missing_files = []
    for file in required_files:
        if not Path(file).exists():
            missing_files.append(file)
    
    if missing_files:
        print(f"❌ Missing files: {', '.join(missing_files)}")
        return False
    
    print("✅ All required files present")
    return True

def create_pools_directory():
    """Create pools directory if it doesn't exist"""
    pools_dir = Path("pools")
    if not pools_dir.exists():
        pools_dir.mkdir()
        print("✅ Created pools directory")
        
        # Create a sample file
        sample_file = pools_dir / "orepools-sample.json"
        sample_content = '''{
    "AluminiumOre": {
        "0": 100,
        "1": 0,
        "2": 150
    },
    "IronOre": {
        "0": 0,
        "1": 200,
        "2": 50
    }
}'''
        with open(sample_file, 'w') as f:
            f.write(sample_content)
        print("✅ Created sample ore pool file")
    else:
        print("✅ Pools directory already exists")

def test_script():
    """Test if the main script works"""
    try:
        import subprocess
        result = subprocess.run([sys.executable, "OrePoolAdmin.py", "--help"], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("✅ OrePoolAdmin.py script is working")
            return True
        else:
            print(f"❌ Script test failed: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ Script test failed: {e}")
        return False

def main():
    """Main setup function"""
    print("🚀 DU_OrePoolAdmin Setup")
    print("=" * 40)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Check required files
    if not check_files():
        sys.exit(1)
    
    # Create pools directory
    create_pools_directory()
    
    # Test script
    if not test_script():
        print("⚠️  Script test failed, but setup continues...")
    
    print("\n🎉 Setup completed successfully!")
    print("\n📖 Next steps:")
    print("1. Read the README.md for detailed usage instructions")
    print("2. Try running: python OrePoolAdmin.py --help")
    print("3. Run examples: python OrePoolAdmin_Examples.py")
    print("4. Place your ore pool files in the 'pools/' directory")
    
    print("\n💡 Quick start:")
    print("   python OrePoolAdmin.py info 0  # Check sample planet")
    print("   python OrePoolAdmin.py query 0 0  # Query tile 0")

if __name__ == "__main__":
    main()
