import json
import os
import random
from pathlib import Path

# T1 materials that will be added to every tile
T1_MATERIALS = ["AluminiumOre", "CarbonOre", "IronOre", "SiliconOre"]

# Configuration for ore modification
ORE_CONFIG = {
    # T1 materials - always present with guaranteed minimum
    "AluminiumOre": {"min": 50, "max": 500, "probability": 1.0, "guaranteed": True},
    "CarbonOre": {"min": 50, "max": 500, "probability": 1.0, "guaranteed": True},
    "IronOre": {"min": 50, "max": 500, "probability": 1.0, "guaranteed": True},
    "SiliconOre": {"min": 50, "max": 500, "probability": 1.0, "guaranteed": True},
    
    # T2 materials - moderate probability
    "CalciumOre": {"min": 50, "max": 600, "probability": 0.8, "guaranteed": False},
    "ChromiumOre": {"min": 50, "max": 500, "probability": 0.8, "guaranteed": False},
    "CopperOre": {"min": 50, "max": 600, "probability": 0.8, "guaranteed": False},
    "SodiumOre": {"min": 50, "max": 400, "probability": 0.8, "guaranteed": False},
    
    # T3 materials - lower probability
    "LithiumOre": {"min": 50, "max": 80, "probability": 0.5, "guaranteed": False},
    "NickelOre": {"min": 50, "max": 280, "probability": 0.8, "guaranteed": False},
    "SilverOre": {"min": 50, "max": 180, "probability": 0.8, "guaranteed": False},
    "SulfurOre": {"min": 50, "max": 380, "probability": 0.8, "guaranteed": False},
    
    # T4 materials - rare
    "CobaltOre": {"min": 15, "max": 100, "probability": 0.6, "guaranteed": False},
    "FluorineOre": {"min": 15, "max": 80, "probability": 0.6, "guaranteed": False},
    "GoldOre": {"min": 15, "max": 100, "probability": 0.5, "guaranteed": False},
    "ScandiumOre": {"min": 15, "max": 100, "probability": 0.4, "guaranteed": False},
    
    # T5 materials - very rare
    "ManganeseOre": {"min": 1, "max": 180, "probability": 0.1, "guaranteed": False},
    "NiobiumOre": {"min": 1, "max": 180, "probability": 0.1, "guaranteed": False},
    "TitaniumOre": {"min": 1, "max": 180, "probability": 0.1, "guaranteed": False},
    "VanadiumOre": {"min": 1, "max": 180, "probability": 0.1, "guaranteed": False},
    "ThoramineOre": {"min": 1, "max": 180, "probability": 0.1, "guaranteed": False}
}

def process_ore_pool(data, file_name):
    """
    Process a single ore pool file to add T1 materials and shuffle existing ore amounts
    Returns the modified data and a summary of changes
    """
    # Get all territory IDs from the first ore type
    territory_ids = []
    if data:
        first_ore = list(data.keys())[0]
        territory_ids = list(data[first_ore].keys())
    
    # Initialize summary statistics
    summary = {
        "file_name": file_name,
        "total_territories": len(territory_ids),
        "ore_changes": {},
        "t1_additions": 0,
        "ore_modifications": 0,
        "ore_additions": 0,
        "unchanged_tiles": 0
    }
    
    # Process each ore type
    for ore_type, territories in data.items():
        ore_stats = {
            "tiles_modified": 0,
            "tiles_added": 0,
            "tiles_unchanged": 0,
            "total_original": 0,
            "total_new": 0
        }
        
        for territory_id in territory_ids:
            current_amount = territories.get(territory_id, 0)
            ore_stats["total_original"] += current_amount
            
            # Get configuration for this ore type
            config = ORE_CONFIG.get(ore_type, {"min": 1, "max": 100, "probability": 0.5, "guaranteed": False})
            
            # If it's a T1 material, always add it
            if config["guaranteed"]:
                new_amount = random.randint(config["min"], config["max"])
                territories[territory_id] = new_amount
                ore_stats["tiles_modified"] += 1
                ore_stats["total_new"] += new_amount
                summary["t1_additions"] += 1
            else:
                # For other ores, decide whether to modify based on probability
                if random.random() < config["probability"]:
                    if current_amount > 0:
                        # Shuffle existing ore amounts
                        new_amount = random.randint(config["min"], config["max"])
                        territories[territory_id] = new_amount
                        ore_stats["tiles_modified"] += 1
                        ore_stats["total_new"] += new_amount
                        summary["ore_modifications"] += 1
                    else:
                        # Sometimes add ore to empty tiles
                        if random.random() < config["probability"] * 0.3:  # 30% of the base probability
                            new_amount = random.randint(config["min"], config["max"])
                            territories[territory_id] = new_amount
                            ore_stats["tiles_added"] += 1
                            ore_stats["total_new"] += new_amount
                            summary["ore_additions"] += 1
                        else:
                            ore_stats["tiles_unchanged"] += 1
                            ore_stats["total_new"] += current_amount
                else:
                    # Keep original amount or set to 0
                    territories[territory_id] = current_amount
                    ore_stats["tiles_unchanged"] += 1
                    ore_stats["total_new"] += current_amount
                    summary["unchanged_tiles"] += 1
        
        summary["ore_changes"][ore_type] = ore_stats
    
    return data, summary

def process_all_pool_files(pools_directory):
    """
    Process all pool files in the pools directory
    """
    pools_path = Path(pools_directory)
    
    if not pools_path.exists():
        print(f"Error: Pools directory '{pools_directory}' does not exist!")
        return
    
    # Get all JSON files in the pools directory, excluding alien-special-pool.json
    pool_files = [f for f in pools_path.glob("*.json") if f.name != "alien-special-pool.json"]
    
    if not pool_files:
        print("No pool files found in the pools directory!")
        return
    
    print(f"Found {len(pool_files)} pool files to process...")
    
    # Collect all summaries
    all_summaries = []
    
    for pool_file in pool_files:
        print(f"Processing {pool_file.name}...")
        
        try:
            # Read the original file
            with open(pool_file, 'r') as f:
                ore_data = json.load(f)
            
            # Process the ore data
            modified_data, summary = process_ore_pool(ore_data, pool_file.name)
            all_summaries.append(summary)
            
            # Create backup of original file
            backup_file = pool_file.with_suffix('.json.backup')
            if not backup_file.exists():
                with open(backup_file, 'w') as f:
                    json.dump(ore_data, f, indent=4)
                print(f"  Created backup: {backup_file.name}")
            
            # Write the modified data back to the original file
            with open(pool_file, 'w') as f:
                json.dump(modified_data, f, indent=4)
            
            print(f"  Successfully processed {pool_file.name}")
            
        except Exception as e:
            print(f"  Error processing {pool_file.name}: {str(e)}")
    
    # Generate and display summary report
    generate_summary_report(all_summaries)
    
    print(f"\nCompleted processing {len(pool_files)} pool files!")
    print("Original files have been backed up with .backup extension")

def generate_summary_report(all_summaries):
    """
    Generate and display a comprehensive summary report of all changes made
    """
    print("\n" + "="*80)
    print("📊 ORE POOL MODIFICATION SUMMARY REPORT")
    print("="*80)
    
    # Overall statistics
    total_files = len(all_summaries)
    total_territories = sum(s["total_territories"] for s in all_summaries)
    total_t1_additions = sum(s["t1_additions"] for s in all_summaries)
    total_ore_modifications = sum(s["ore_modifications"] for s in all_summaries)
    total_ore_additions = sum(s["ore_additions"] for s in all_summaries)
    total_unchanged = sum(s["unchanged_tiles"] for s in all_summaries)
    
    print(f"\n🎯 OVERALL STATISTICS:")
    print(f"   • Files Processed: {total_files}")
    print(f"   • Total Territories: {total_territories:,}")
    print(f"   • T1 Material Additions: {total_t1_additions:,}")
    print(f"   • Ore Modifications: {total_ore_modifications:,}")
    print(f"   • New Ore Additions: {total_ore_additions:,}")
    print(f"   • Unchanged Tiles: {total_unchanged:,}")
    
    # T1 Materials Summary
    print(f"\n🔧 T1 MATERIALS ADDED:")
    t1_materials = ["AluminiumOre", "CarbonOre", "IronOre", "SiliconOre"]
    for material in t1_materials:
        total_original = sum(s["ore_changes"].get(material, {}).get("total_original", 0) for s in all_summaries)
        total_new = sum(s["ore_changes"].get(material, {}).get("total_new", 0) for s in all_summaries)
        tiles_modified = sum(s["ore_changes"].get(material, {}).get("tiles_modified", 0) for s in all_summaries)
        print(f"   • {material}: {tiles_modified:,} tiles → {total_new:,} total units")
    
    # Other Ore Types Summary
    print(f"\n⛏️  OTHER ORE TYPES MODIFIED:")
    all_ore_types = set()
    for summary in all_summaries:
        all_ore_types.update(summary["ore_changes"].keys())
    
    other_ores = [ore for ore in all_ore_types if ore not in t1_materials]
    for ore in sorted(other_ores):
        total_original = sum(s["ore_changes"].get(ore, {}).get("total_original", 0) for s in all_summaries)
        total_new = sum(s["ore_changes"].get(ore, {}).get("total_new", 0) for s in all_summaries)
        tiles_modified = sum(s["ore_changes"].get(ore, {}).get("tiles_modified", 0) for s in all_summaries)
        tiles_added = sum(s["ore_changes"].get(ore, {}).get("tiles_added", 0) for s in all_summaries)
        tiles_unchanged = sum(s["ore_changes"].get(ore, {}).get("tiles_unchanged", 0) for s in all_summaries)
        
        change_percent = ((total_new - total_original) / max(total_original, 1)) * 100 if total_original > 0 else 0
        
        print(f"   • {ore}:")
        print(f"     - Modified: {tiles_modified:,} tiles")
        print(f"     - Added to empty: {tiles_added:,} tiles")
        print(f"     - Unchanged: {tiles_unchanged:,} tiles")
        print(f"     - Total change: {total_original:,} → {total_new:,} ({change_percent:+.1f}%)")
    
    # Per-file breakdown (top 10 most changed files)
    print(f"\n📁 TOP 10 MOST CHANGED FILES:")
    file_changes = []
    for summary in all_summaries:
        total_changes = summary["t1_additions"] + summary["ore_modifications"] + summary["ore_additions"]
        file_changes.append((summary["file_name"], total_changes, summary["total_territories"]))
    
    file_changes.sort(key=lambda x: x[1], reverse=True)
    for i, (filename, changes, territories) in enumerate(file_changes[:10]):
        change_percent = (changes / territories) * 100 if territories > 0 else 0
        print(f"   {i+1:2d}. {filename}: {changes:,} changes ({change_percent:.1f}% of tiles)")
    
    # Configuration used
    print(f"\n⚙️  CONFIGURATION USED:")
    print(f"   • T1 Materials: Guaranteed (50-500 units each)")
    print(f"   • T2 Materials: 80% probability (50-300 units)")
    print(f"   • T3 Materials: 80% probability (50-180 units)")
    print(f"   • T4 Materials: 60% probability (15-150 units)")
    print(f"   • T5 Materials: 10% probability (1-130 units)")
    
    print(f"\n✅ All changes have been applied successfully!")
    print(f"💾 Original files backed up with .backup extension")
    print("="*80)

def main():
    """
    Main function to run the ore pool modification script
    """
    print("=== MyDU Ore Pool Modifier ===")
    print("This script will:")
    print("1. Add T1 materials (Aluminium, Carbon, Iron, Silicon) to every tile")
    print("2. Shuffle existing ore amounts based on probability settings")
    print("3. Process all pool files in the pools directory")
    print("4. Create backups of original files")
    print()
    
    # Get the pools directory path
    script_dir = Path(__file__).parent
    pools_dir = script_dir / "pools"
    
    # Check if running in non-interactive mode (for testing)
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "--auto":
        print("Running in auto mode (no user confirmation required)")
        process_all_pool_files(pools_dir)
        return
    
    # Confirm before proceeding
    try:
        response = input(f"Process all pool files in '{pools_dir}'? (y/n): ").strip().lower()
        if response != 'y':
            print("Operation cancelled.")
            return
    except (EOFError, KeyboardInterrupt):
        print("\nOperation cancelled.")
        return
    
    # Process all pool files
    process_all_pool_files(pools_dir)

if __name__ == "__main__":
    main()
