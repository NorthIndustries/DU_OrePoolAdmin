# DU_OrePoolAdmin

A comprehensive administrative tool for managing ore pools in Dual Universe (MyDU) server modifications. This tool provides precise control over ore distribution, allowing you to query tiles, add/remove ore types, and set specific ore amounts on individual tiles.

## Features

- ** Tile Query**: Check what ores are present on any specific tile
- ** Add Ore Types**: Add new ore types to planets with all tiles initialized to 0
- ** Remove Ore Types**: Remove ore types from planets with confirmation
- ** Set Ore Amounts**: Change the amount of a specific ore on a specific tile
- ** List Operations**: List ore types, tiles with ore, and comprehensive planet information
- ** Safety Features**: Automatic backups and comprehensive error handling
- ** Statistics**: Detailed information about ore distribution across planets

## Installation

1. Clone this repository:

```bash
git clone https://github.com/NorthIndustries/DU_OrePoolAdmin.git
cd DU_OrePoolAdmin
```

2. Ensure you have Python 3.6+ installed:

```bash
python --version
```

3. No additional dependencies required - uses only Python standard library!

## Quick Start

### Basic Usage

```bash
# Get help
python OrePoolAdmin.py --help

# Get planet information
python OrePoolAdmin.py info 77

# Check what ores are on tile 1000 of planet 77
python OrePoolAdmin.py query 77 1000

# Add GoldOre to planet 77 (all tiles set to 0)
python OrePoolAdmin.py add 77 GoldOre

# Set IronOre to 500 on tile 1000 of planet 77
python OrePoolAdmin.py set-ore 77 1000 IronOre 500

# Remove SilverOre from planet 77
python OrePoolAdmin.py remove 77 SilverOre
```

### Complete Command Reference

| Command      | Description                     | Usage                                                                      |
| ------------ | ------------------------------- | -------------------------------------------------------------------------- |
| `query`      | Check ores on a specific tile   | `python OrePoolAdmin.py query <planet_id> <tile_id>`                       |
| `add`        | Add new ore type to planet      | `python OrePoolAdmin.py add <planet_id> <ore_type>`                        |
| `remove`     | Remove ore type from planet     | `python OrePoolAdmin.py remove <planet_id> <ore_type>`                     |
| `set-ore`    | Set ore amount on specific tile | `python OrePoolAdmin.py set-ore <planet_id> <tile_id> <ore_type> <amount>` |
| `list-ores`  | List all ore types on planet    | `python OrePoolAdmin.py list-ores <planet_id>`                             |
| `list-tiles` | List tiles with any ore         | `python OrePoolAdmin.py list-tiles <planet_id>`                            |
| `info`       | Get comprehensive planet info   | `python OrePoolAdmin.py info <planet_id>`                                  |

## Project Structure

```
DU_OrePoolAdmin/
├── OrePoolAdmin.py              # Main admin script
├── OrePoolAdmin_Examples.py     # Example usage demonstrations
├── ChangeOrePools.py            # Original ore pool modification script
├── OrePoolGenerator.py          # Ore pool generator utility
├── README.md                    # This file
├── README_OrePoolAdmin.md       # Detailed documentation
├── OrePoolGenerator.md          # Generator documentation
├── LICENSE                      # MIT License
├── .gitignore                  # Git ignore rules
└── examples/                   # Example files and data
    ├── orepools-1.json         # Sample ore pool file
    └── pools/                  # Sample pool directory
```

## File Structure Requirements

The script expects ore pool files to be in a `pools/` directory with the naming convention:

- `orepools-{planet_id}.json`

Each file contains a JSON structure where:

- **Keys**: Ore type names (e.g., "AluminiumOre", "GoldOre")
- **Values**: Objects mapping tile IDs to ore amounts
- **Tile IDs**: Strings representing tile numbers
- **Ore amounts**: Integers representing ore quantities

### Example File Structure:

```json
{
    "AluminiumOre": {
        "0": 150,
        "1": 0,
        "2": 300,
        ...
    },
    "GoldOre": {
        "0": 0,
        "1": 50,
        "2": 0,
        ...
    }
}
```

## Usage Examples

### Example 1: Complete Workflow

```bash
# 1. Check current state of tile 1000
python OrePoolAdmin.py query 77 1000

# 2. Add a new ore type
python OrePoolAdmin.py add 77 GoldOre

# 3. Set specific amounts
python OrePoolAdmin.py set-ore 77 1000 GoldOre 500
python OrePoolAdmin.py set-ore 77 1001 GoldOre 750

# 4. Verify changes
python OrePoolAdmin.py query 77 1000
python OrePoolAdmin.py query 77 1001

# 5. Get planet statistics
python OrePoolAdmin.py info 77
```

### Example 2: Bulk Operations

```bash
# Add multiple ore types
python OrePoolAdmin.py add 77 TitaniumOre
python OrePoolAdmin.py add 77 VanadiumOre
python OrePoolAdmin.py add 77 ThoramineOre

# Check what was added
python OrePoolAdmin.py list-ores 77
```

### Example 3: Fine-tuning Ore Distribution

```bash
# Remove ore from a tile
python OrePoolAdmin.py set-ore 77 1000 IronOre 0

# Increase ore on another tile
python OrePoolAdmin.py set-ore 77 1001 IronOre 1000

# Check the changes
python OrePoolAdmin.py query 77 1000
python OrePoolAdmin.py query 77 1001
```

## Safety Features

- **Automatic Backups**: Creates `.backup` files before any modifications
- **Validation**: Checks for file existence and valid JSON before operations
- **Error Handling**: Comprehensive error messages for common issues
- **Confirmation**: Shows what will be removed before deleting ore types
- **Change Tracking**: Displays previous and new amounts when modifying ore

## Integration with ChangeOrePools.py

This admin tool works perfectly with the existing `ChangeOrePools.py` script:

1. **Setup**: Use `OrePoolAdmin.py` to add new ore types to planets
2. **Distribution**: Use `ChangeOrePools.py` to distribute and shuffle ore amounts
3. **Fine-tuning**: Use `OrePoolAdmin.py` to query and adjust specific tiles
4. **Verification**: Use `OrePoolAdmin.py` to verify the final results

### Recommended Workflow:

```bash
# 1. Add new ore types
python OrePoolAdmin.py add 77 GoldOre
python OrePoolAdmin.py add 77 TitaniumOre

# 2. Run the ore pool modifier
python ChangeOrePools.py

# 3. Fine-tune specific tiles
python OrePoolAdmin.py set-ore 77 1000 GoldOre 1000

# 4. Verify results
python OrePoolAdmin.py query 77 1000
python OrePoolAdmin.py info 77
```

## Common Ore Types

Based on Dual Universe's ore hierarchy:

### T1 Materials (Guaranteed)

- `AluminiumOre`
- `CarbonOre`
- `IronOre`
- `SiliconOre`

### T2 Materials

- `CalciumOre`
- `ChromiumOre`
- `CopperOre`
- `SodiumOre`

### T3 Materials

- `LithiumOre`
- `NickelOre`
- `SilverOre`
- `SulfurOre`

### T4 Materials

- `CobaltOre`
- `FluorineOre`
- `GoldOre`
- `ScandiumOre`

### T5 Materials (Rare)

- `ManganeseOre`
- `NiobiumOre`
- `TitaniumOre`
- `VanadiumOre`
- `ThoramineOre`

## Troubleshooting

### Common Issues

| Issue              | Solution                                                     |
| ------------------ | ------------------------------------------------------------ |
| File not found     | Ensure the planet file exists in the `pools/` directory      |
| Invalid JSON       | Check if the file is corrupted or has syntax errors          |
| Permission errors  | Ensure write permissions for the pools directory             |
| Ore type not found | Verify the ore type name is correct and exists on the planet |
| Tile not found     | Check that the tile ID is within the planet's tile range     |

### Getting Help

```bash
# Get detailed help
python OrePoolAdmin.py --help

# Run examples
python OrePoolAdmin_Examples.py
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Built for Dual Universe server modifications
- Integrates with existing `ChangeOrePools.py` functionality
- Designed for MyDU server mods community

## Support

If you encounter any issues or have questions:

1. Check the [troubleshooting section](#-troubleshooting)
2. Review the [detailed documentation](README_OrePoolAdmin.md)
3. Open an [issue](https://github.com/NorthIndustries/DU_OrePoolAdmin/issues)
4. Run the examples: `python OrePoolAdmin_Examples.py`

---

**Happy Mining!**
