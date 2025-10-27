#!/usr/bin/env python3
"""
OrePoolAdmin.py - Admin script for managing ore pools

This script provides administrative functionality for managing ore pools:
- Query what ore is on a specific tile
- Add new ore types to a planet file
- Remove ore types from a planet file
- Set ore amounts on specific tiles
- List available ore types and tiles

Usage:
    python OrePoolAdmin.py query <planet_id> <tile_id>
    python OrePoolAdmin.py add <planet_id> <ore_type>
    python OrePoolAdmin.py remove <planet_id> <ore_type>
    python OrePoolAdmin.py set-ore <planet_id> <tile_id> <ore_type> <amount>
    python OrePoolAdmin.py list-ores <planet_id>
    python OrePoolAdmin.py list-tiles <planet_id>
    python OrePoolAdmin.py info <planet_id>
"""

import json
import os
import sys
import argparse
from pathlib import Path
from typing import Dict, List, Optional, Tuple

class OrePoolAdmin:
    def __init__(self, pools_directory: str = None):
        """Initialize the OrePoolAdmin with the pools directory path"""
        if pools_directory is None:
            script_dir = Path(__file__).parent
            self.pools_dir = script_dir / "pools"
        else:
            self.pools_dir = Path(pools_directory)
        
        if not self.pools_dir.exists():
            raise FileNotFoundError(f"Pools directory '{self.pools_dir}' does not exist!")
    
    def get_planet_file_path(self, planet_id: int) -> Path:
        """Get the file path for a specific planet"""
        return self.pools_dir / f"orepools-{planet_id}.json"
    
    def load_planet_data(self, planet_id: int) -> Dict:
        """Load ore pool data for a specific planet"""
        file_path = self.get_planet_file_path(planet_id)
        
        if not file_path.exists():
            raise FileNotFoundError(f"Planet file 'orepools-{planet_id}.json' not found!")
        
        try:
            with open(file_path, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON in planet file: {e}")
        except Exception as e:
            raise RuntimeError(f"Error loading planet file: {e}")
    
    def save_planet_data(self, planet_id: int, data: Dict) -> None:
        """Save ore pool data for a specific planet"""
        file_path = self.get_planet_file_path(planet_id)
        
        # Create backup before saving
        backup_path = file_path.with_suffix('.json.backup')
        if file_path.exists() and not backup_path.exists():
            with open(backup_path, 'w') as f:
                with open(file_path, 'r') as original:
                    f.write(original.read())
            print(f"Created backup: {backup_path.name}")
        
        try:
            with open(file_path, 'w') as f:
                json.dump(data, f, indent=4)
            print(f"Successfully saved planet {planet_id} data")
        except Exception as e:
            raise RuntimeError(f"Error saving planet file: {e}")
    
    def get_tile_ore_info(self, planet_id: int, tile_id: int) -> Dict[str, int]:
        """Get all ore types and amounts for a specific tile"""
        data = self.load_planet_data(planet_id)
        
        tile_ores = {}
        for ore_type, territories in data.items():
            tile_ores[ore_type] = territories.get(str(tile_id), 0)
        
        return tile_ores
    
    def get_planet_info(self, planet_id: int) -> Dict:
        """Get comprehensive information about a planet"""
        data = self.load_planet_data(planet_id)
        
        # Get tile count from the first ore type
        first_ore = list(data.keys())[0] if data else None
        tile_count = len(data[first_ore]) if first_ore else 0
        
        # Get all ore types
        ore_types = list(data.keys())
        
        # Calculate statistics
        stats = {}
        for ore_type in ore_types:
            territories = data[ore_type]
            total_amount = sum(territories.values())
            tiles_with_ore = sum(1 for amount in territories.values() if amount > 0)
            stats[ore_type] = {
                'total_amount': total_amount,
                'tiles_with_ore': tiles_with_ore,
                'tiles_empty': tile_count - tiles_with_ore,
                'average_per_tile': total_amount / tile_count if tile_count > 0 else 0
            }
        
        return {
            'planet_id': planet_id,
            'tile_count': tile_count,
            'ore_types': ore_types,
            'ore_count': len(ore_types),
            'statistics': stats
        }
    
    def add_ore_type(self, planet_id: int, ore_type: str) -> None:
        """Add a new ore type to a planet with all tiles set to 0"""
        data = self.load_planet_data(planet_id)
        
        if ore_type in data:
            print(f"Warning: Ore type '{ore_type}' already exists on planet {planet_id}")
            return
        
        # Get tile count from existing ore types
        if not data:
            print(f"Error: Planet {planet_id} has no existing ore data")
            return
        
        first_ore = list(data.keys())[0]
        tile_count = len(data[first_ore])
        
        # Add new ore type with all tiles set to 0
        data[ore_type] = {str(i): 0 for i in range(tile_count)}
        
        self.save_planet_data(planet_id, data)
        print(f"Added ore type '{ore_type}' to planet {planet_id} with {tile_count} tiles (all set to 0)")
    
    def remove_ore_type(self, planet_id: int, ore_type: str) -> None:
        """Remove an ore type from a planet"""
        data = self.load_planet_data(planet_id)
        
        if ore_type not in data:
            print(f"Error: Ore type '{ore_type}' not found on planet {planet_id}")
            return
        
        # Confirm removal
        tile_count = len(data[ore_type])
        total_amount = sum(data[ore_type].values())
        
        print(f"Removing ore type '{ore_type}' from planet {planet_id}")
        print(f"  - Tiles affected: {tile_count}")
        print(f"  - Total amount being removed: {total_amount}")
        
        del data[ore_type]
        self.save_planet_data(planet_id, data)
        print(f"Successfully removed ore type '{ore_type}' from planet {planet_id}")
    
    def set_ore_amount(self, planet_id: int, tile_id: int, ore_type: str, amount: int) -> None:
        """Set the ore amount for a specific ore type on a specific tile"""
        data = self.load_planet_data(planet_id)
        
        if ore_type not in data:
            print(f"Error: Ore type '{ore_type}' not found on planet {planet_id}")
            return
        
        # Check if tile exists
        if str(tile_id) not in data[ore_type]:
            print(f"Error: Tile {tile_id} not found on planet {planet_id}")
            return
        
        # Get current amount
        current_amount = data[ore_type][str(tile_id)]
        
        # Set new amount
        data[ore_type][str(tile_id)] = amount
        
        self.save_planet_data(planet_id, data)
        
        print(f"Successfully updated {ore_type} on tile {tile_id}")
        print(f"  - Previous amount: {current_amount}")
        print(f"  - New amount: {amount}")
        print(f"  - Change: {amount - current_amount:+d}")
    
    def list_ore_types(self, planet_id: int) -> List[str]:
        """List all ore types on a planet"""
        data = self.load_planet_data(planet_id)
        return list(data.keys())
    
    def list_tiles_with_ore(self, planet_id: int, ore_type: str = None) -> List[int]:
        """List tiles that have ore (optionally filtered by ore type)"""
        data = self.load_planet_data(planet_id)
        
        if ore_type:
            if ore_type not in data:
                print(f"Error: Ore type '{ore_type}' not found on planet {planet_id}")
                return []
            
            territories = data[ore_type]
            return [int(tile_id) for tile_id, amount in territories.items() if amount > 0]
        else:
            # Get tiles that have any ore
            tiles_with_ore = set()
            for territories in data.values():
                for tile_id, amount in territories.items():
                    if amount > 0:
                        tiles_with_ore.add(int(tile_id))
            return sorted(list(tiles_with_ore))

def print_tile_info(planet_id: int, tile_id: int, tile_ores: Dict[str, int]):
    """Print formatted information about a tile"""
    print(f"\n📍 Tile {tile_id} on Planet {planet_id}")
    print("=" * 50)
    
    ores_with_amount = [(ore, amount) for ore, amount in tile_ores.items() if amount > 0]
    ores_empty = [ore for ore, amount in tile_ores.items() if amount == 0]
    
    if ores_with_amount:
        print("⛏️  Ores present:")
        for ore, amount in sorted(ores_with_amount, key=lambda x: x[1], reverse=True):
            print(f"   • {ore}: {amount:,}")
    else:
        print("⛏️  No ores present")
    
    if ores_empty:
        print(f"\n📭 Empty ore slots ({len(ores_empty)}):")
        for ore in sorted(ores_empty):
            print(f"   • {ore}: 0")

def print_planet_info(info: Dict):
    """Print formatted planet information"""
    print(f"\n🌍 Planet {info['planet_id']} Information")
    print("=" * 60)
    print(f"📊 Total tiles: {info['tile_count']:,}")
    print(f"⛏️  Ore types: {info['ore_count']}")
    print(f"📋 Ore types: {', '.join(sorted(info['ore_types']))}")
    
    print(f"\n📈 Ore Statistics:")
    for ore_type, stats in sorted(info['statistics'].items()):
        print(f"   • {ore_type}:")
        print(f"     - Total amount: {stats['total_amount']:,}")
        print(f"     - Tiles with ore: {stats['tiles_with_ore']:,}")
        print(f"     - Empty tiles: {stats['tiles_empty']:,}")
        print(f"     - Average per tile: {stats['average_per_tile']:.2f}")

def main():
    """Main function with command-line interface"""
    parser = argparse.ArgumentParser(
        description="OrePoolAdmin - Admin tool for managing ore pools",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python OrePoolAdmin.py query 77 1000          # Query tile 1000 on planet 77
  python OrePoolAdmin.py add 77 GoldOre         # Add GoldOre to planet 77
  python OrePoolAdmin.py remove 77 SilverOre    # Remove SilverOre from planet 77
  python OrePoolAdmin.py set-ore 77 1000 GoldOre 500  # Set GoldOre to 500 on tile 1000
  python OrePoolAdmin.py list-ores 77           # List all ore types on planet 77
  python OrePoolAdmin.py list-tiles 77          # List tiles with any ore
  python OrePoolAdmin.py info 77                # Show planet information
        """
    )
    
    parser.add_argument('command', choices=['query', 'add', 'remove', 'set-ore', 'list-ores', 'list-tiles', 'info'],
                       help='Command to execute')
    parser.add_argument('planet_id', type=int, help='Planet ID (e.g., 77)')
    parser.add_argument('arg', nargs='?', help='Additional argument (tile_id for query, ore_type for add/remove, tile_id for set-ore)')
    parser.add_argument('arg2', nargs='?', help='Second argument for set-ore (ore_type)')
    parser.add_argument('arg3', nargs='?', help='Third argument for set-ore (amount)')
    
    args = parser.parse_args()
    
    try:
        admin = OrePoolAdmin()
        
        if args.command == 'query':
            if not args.arg:
                print("Error: Tile ID required for query command")
                sys.exit(1)
            
            tile_id = int(args.arg)
            tile_ores = admin.get_tile_ore_info(args.planet_id, tile_id)
            print_tile_info(args.planet_id, tile_id, tile_ores)
        
        elif args.command == 'add':
            if not args.arg:
                print("Error: Ore type required for add command")
                sys.exit(1)
            
            ore_type = args.arg
            admin.add_ore_type(args.planet_id, ore_type)
        
        elif args.command == 'remove':
            if not args.arg:
                print("Error: Ore type required for remove command")
                sys.exit(1)
            
            ore_type = args.arg
            admin.remove_ore_type(args.planet_id, ore_type)
        
        elif args.command == 'set-ore':
            if not args.arg or not args.arg2 or not args.arg3:
                print("Error: set-ore requires tile_id, ore_type, and amount")
                print("Usage: python OrePoolAdmin.py set-ore <planet_id> <tile_id> <ore_type> <amount>")
                sys.exit(1)
            
            try:
                tile_id = int(args.arg)
                ore_type = args.arg2
                amount = int(args.arg3)
                admin.set_ore_amount(args.planet_id, tile_id, ore_type, amount)
            except ValueError:
                print("Error: tile_id and amount must be integers")
                sys.exit(1)
        
        elif args.command == 'list-ores':
            ore_types = admin.list_ore_types(args.planet_id)
            print(f"\n⛏️  Ore types on Planet {args.planet_id}:")
            print("=" * 40)
            for ore_type in sorted(ore_types):
                print(f"   • {ore_type}")
            print(f"\nTotal: {len(ore_types)} ore types")
        
        elif args.command == 'list-tiles':
            tiles = admin.list_tiles_with_ore(args.planet_id)
            print(f"\n📍 Tiles with ore on Planet {args.planet_id}:")
            print("=" * 50)
            if tiles:
                # Show first 20 tiles, then summary
                for tile_id in tiles[:20]:
                    print(f"   • Tile {tile_id}")
                if len(tiles) > 20:
                    print(f"   ... and {len(tiles) - 20} more tiles")
                print(f"\nTotal: {len(tiles)} tiles with ore")
            else:
                print("   No tiles with ore found")
        
        elif args.command == 'info':
            info = admin.get_planet_info(args.planet_id)
            print_planet_info(info)
    
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
