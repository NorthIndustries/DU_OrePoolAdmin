# OrePoolAdmin.py - Ore Pool Administration Tool

This script provides administrative functionality for managing ore pools in MyDU server mods. It allows you to query tiles, add new ore types, remove ore types, and get comprehensive information about planets.

## Features

- **Query Tiles**: Check what ores are present on a specific tile
- **Add Ore Types**: Add new ore types to a planet with all tiles set to 0
- **Remove Ore Types**: Remove ore types from a planet
- **Set Ore Amounts**: Change the amount of a specific ore on a specific tile
- **List Operations**: List ore types, tiles with ore, and planet information
- **Automatic Backups**: Creates backups before making changes
- **Comprehensive Statistics**: Detailed information about ore distribution

## Usage

### Basic Commands

```bash
# Get help
python OrePoolAdmin.py --help

# Get planet information
python OrePoolAdmin.py info <planet_id>

# Query a specific tile
python OrePoolAdmin.py query <planet_id> <tile_id>

# List all ore types on a planet
python OrePoolAdmin.py list-ores <planet_id>

# List tiles that have ore
python OrePoolAdmin.py list-tiles <planet_id>

# Add a new ore type to a planet
python OrePoolAdmin.py add <planet_id> <ore_type>

# Remove an ore type from a planet
python OrePoolAdmin.py remove <planet_id> <ore_type>

# Set ore amount on a specific tile
python OrePoolAdmin.py set-ore <planet_id> <tile_id> <ore_type> <amount>
```

### Examples

```bash
# Get information about planet 77
python OrePoolAdmin.py info 77

# Check what ores are on tile 1000 of planet 77
python OrePoolAdmin.py query 77 1000

# Add GoldOre to planet 77 (all tiles set to 0)
python OrePoolAdmin.py add 77 GoldOre

# Remove SilverOre from planet 77
python OrePoolAdmin.py remove 77 SilverOre

# Set IronOre to 500 on tile 1000 of planet 77
python OrePoolAdmin.py set-ore 77 1000 IronOre 500

# List all ore types on planet 77
python OrePoolAdmin.py list-ores 77

# Show tiles that have any ore on planet 77
python OrePoolAdmin.py list-tiles 77
```

## Output Examples

### Planet Information

```
🌍 Planet 77 Information
============================================================
📊 Total tiles: 259,472
⛏️  Ore types: 6
📋 Ore types: AluminiumOre, CalciumOre, CarbonOre, IronOre, SiliconOre, SilverOre

📈 Ore Statistics:
   • AluminiumOre:
     - Total amount: 27,526,479
     - Tiles with ore: 259,060
     - Empty tiles: 412
     - Average per tile: 106.09
```

### Tile Query

```
📍 Tile 1000 on Planet 77
==================================================
⛏️  Ores present:
   • CarbonOre: 216
   • SiliconOre: 153
   • AluminiumOre: 45
   • IronOre: 13

📭 Empty ore slots (2):
   • CalciumOre: 0
   • SilverOre: 0
```

### Set Ore Amount

```
Successfully updated IronOre on tile 1000
  - Previous amount: 433
  - New amount: 500
  - Change: +67
```

## File Structure

The script expects ore pool files to be in the `pools/` directory with the naming convention:

- `orepools-{planet_id}.json`

Each file contains a JSON structure where:

- Keys are ore type names (e.g., "AluminiumOre", "GoldOre")
- Values are objects mapping tile IDs to ore amounts
- Tile IDs are strings representing tile numbers
- Ore amounts are integers

## Safety Features

- **Automatic Backups**: Before making any changes, the script creates a `.backup` file
- **Validation**: Checks for file existence and valid JSON before operations
- **Confirmation**: Shows what will be removed before deleting ore types
- **Error Handling**: Comprehensive error messages for common issues

## Integration with ChangeOrePools.py

This admin script works perfectly with the existing `ChangeOrePools.py` script:

1. Use `OrePoolAdmin.py` to add new ore types to planets
2. Use `ChangeOrePools.py` to distribute and shuffle the ore amounts
3. Use `OrePoolAdmin.py` to query and verify the results

## Common Ore Types

Based on the `ChangeOrePools.py` configuration, common ore types include:

**T1 Materials (Guaranteed):**

- AluminiumOre
- CarbonOre
- IronOre
- SiliconOre

**T2 Materials:**

- CalciumOre
- ChromiumOre
- CopperOre
- SodiumOre

**T3 Materials:**

- LithiumOre
- NickelOre
- SilverOre
- SulfurOre

**T4 Materials:**

- CobaltOre
- FluorineOre
- GoldOre
- ScandiumOre

**T5 Materials:**

- ManganeseOre
- NiobiumOre
- TitaniumOre
- VanadiumOre
- ThoramineOre

## Troubleshooting

### Common Issues

1. **File not found**: Ensure the planet file exists in the `pools/` directory
2. **Invalid JSON**: Check if the file is corrupted
3. **Permission errors**: Ensure write permissions for the pools directory
4. **Ore type not found**: Verify the ore type name is correct

### Getting Help

Run `python OrePoolAdmin.py --help` for detailed command-line options and examples.
