# DU_OrePoolAdmin - Project Summary

## Project Overview

**DU_OrePoolAdmin** is a comprehensive administrative tool for managing ore pools in Dual Universe (MyDU) server modifications. It provides precise control over ore distribution, allowing administrators to query tiles, add/remove ore types, and set specific ore amounts on individual tiles.

## Repository Structure

```
DU_OrePoolAdmin/
├── Core Scripts
│   ├── OrePoolAdmin.py              # Main admin script
│   ├── ChangeOrePools.py            # Original ore pool modification script
│   ├── OrePoolGenerator.py          # Ore pool generator utility
│   └── OrePoolAdmin_Examples.py     # Example usage demonstrations
│
├── Documentation
│   ├── README.md                    # Main project documentation
│   ├── README_OrePoolAdmin.md       # Detailed admin tool documentation
│   ├── OrePoolGenerator.md          # Generator documentation
│   ├── CHANGELOG.md                 # Version history
│   └── CONTRIBUTING.md               # Contribution guidelines
│
├── Setup & Configuration
│   ├── setup.py                     # Setup script for new users
│   ├── requirements.txt             # Dependencies (none required!)
│   ├── LICENSE                      # MIT License
│   └── .gitignore                   # Git ignore rules
│
└── Examples & Data
    └── examples/
        └── pools/
            └── orepools-sample.json # Sample ore pool file
```

## Key Features

### Core Functionality

- ** Tile Query**: Check what ores are present on any specific tile
- ** Add Ore Types**: Add new ore types to planets with all tiles initialized to 0
- ** Remove Ore Types**: Remove ore types from planets with confirmation
- ** Set Ore Amounts**: Change the amount of a specific ore on a specific tile
- ** List Operations**: List ore types, tiles with ore, and comprehensive planet information
- ** Safety Features**: Automatic backups and comprehensive error handling

### Technical Features

- **Python 3.6+ Compatible**: No external dependencies required
- **Command-Line Interface**: Easy-to-use CLI with comprehensive help
- **JSON-Based**: Works with standard ore pool file format
- **Error Handling**: Robust validation and error messages
- **Integration**: Works seamlessly with existing ChangeOrePools.py

## Usage Examples

### Basic Commands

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

### Complete Workflow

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

## Installation & Setup

### Quick Start

```bash
# Clone the repository
git clone https://github.com/NorthIndustries/DU_OrePoolAdmin.git
cd DU_OrePoolAdmin

# Run setup script
python setup.py

# Test installation
python OrePoolAdmin.py --help
```

### Requirements

- Python 3.6 or higher
- No external dependencies (uses only standard library)
- Write permissions for ore pool files

## Supported Ore Types

### T1 Materials (Guaranteed)

- AluminiumOre, CarbonOre, IronOre, SiliconOre

### T2 Materials

- CalciumOre, ChromiumOre, CopperOre, SodiumOre

### T3 Materials

- LithiumOre, NickelOre, SilverOre, SulfurOre

### T4 Materials

- CobaltOre, FluorineOre, GoldOre, ScandiumOre

### T5 Materials (Rare)

- ManganeseOre, NiobiumOre, TitaniumOre, VanadiumOre, ThoramineOre

## Integration

### With ChangeOrePools.py

1. Use `OrePoolAdmin.py` to add new ore types
2. Use `ChangeOrePools.py` to distribute and shuffle amounts
3. Use `OrePoolAdmin.py` to fine-tune specific tiles

### With MyDU Server Mods

- Compatible with existing ore pool file format
- Works with all planet files (orepools-\*.json)
- Maintains backup files for safety

## Safety Features

- **Automatic Backups**: Creates `.backup` files before modifications
- **Validation**: Checks file existence and JSON validity
- **Error Handling**: Comprehensive error messages
- **Change Tracking**: Shows before/after amounts
- **Confirmation**: Displays what will be removed

## Performance

- **Fast**: Optimized for large ore pool files (250k+ tiles)
- **Memory Efficient**: Processes files without loading everything into memory
- **Scalable**: Works with any number of ore types and tiles

## Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Areas for Contribution

- Performance optimization
- Additional features
- Better error handling
- GUI interface
- Testing improvements

## License

This project is licensed under the MIT License - see [LICENSE](LICENSE) for details.

---

**Happy Mining!**
