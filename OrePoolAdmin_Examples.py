#!/usr/bin/env python3
"""
OrePoolAdmin_Examples.py - Example usage of the OrePoolAdmin script

This script demonstrates how to use the OrePoolAdmin.py script for various tasks.
"""

import subprocess
import sys
from pathlib import Path

def run_command(cmd):
    """Run a command and display the output"""
    print(f"\n🔧 Running: {' '.join(cmd)}")
    print("=" * 60)
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        print(result.stdout)
        if result.stderr:
            print("STDERR:", result.stderr)
    except subprocess.CalledProcessError as e:
        print(f"Error: {e}")
        print(f"STDOUT: {e.stdout}")
        print(f"STDERR: {e.stderr}")

def main():
    """Demonstrate various OrePoolAdmin operations"""
    script_dir = Path(__file__).parent
    admin_script = script_dir / "OrePoolAdmin.py"
    
    if not admin_script.exists():
        print(f"Error: {admin_script} not found!")
        sys.exit(1)
    
    print("🚀 OrePoolAdmin Examples")
    print("=" * 60)
    
    # Example 1: Get planet information
    print("\n📊 Example 1: Get planet information")
    run_command([sys.executable, str(admin_script), "info", "77"])
    
    # Example 2: Query a specific tile
    print("\n🔍 Example 2: Query tile 1000")
    run_command([sys.executable, str(admin_script), "query", "77", "1000"])
    
    # Example 3: List all ore types
    print("\n📋 Example 3: List all ore types")
    run_command([sys.executable, str(admin_script), "list-ores", "77"])
    
    # Example 4: Add a new ore type
    print("\n➕ Example 4: Add GoldOre")
    run_command([sys.executable, str(admin_script), "add", "77", "GoldOre"])
    
    # Example 5: Query the same tile again to see the new ore type
    print("\n🔍 Example 5: Query tile 1000 again (with new ore type)")
    run_command([sys.executable, str(admin_script), "query", "77", "1000"])
    
    # Example 6: Set ore amount on a specific tile
    print("\n🔧 Example 6: Set IronOre to 500 on tile 1000")
    run_command([sys.executable, str(admin_script), "set-ore", "77", "1000", "IronOre", "500"])
    
    # Example 7: Query the tile to see the change
    print("\n🔍 Example 7: Query tile 1000 to see the change")
    run_command([sys.executable, str(admin_script), "query", "77", "1000"])
    
    # Example 8: Remove the ore type
    print("\n➖ Example 8: Remove GoldOre")
    run_command([sys.executable, str(admin_script), "remove", "77", "GoldOre"])
    
    # Example 9: Show tiles with ore
    print("\n📍 Example 9: Show first 20 tiles with ore")
    run_command([sys.executable, str(admin_script), "list-tiles", "77"])
    
    print("\n✅ All examples completed!")
    print("\n💡 You can now use the OrePoolAdmin.py script directly:")
    print("   python OrePoolAdmin.py --help")

if __name__ == "__main__":
    main()
