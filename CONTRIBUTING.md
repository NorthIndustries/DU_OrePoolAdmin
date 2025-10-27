# Contributing to DU_OrePoolAdmin

Thank you for your interest in contributing to DU_OrePoolAdmin! This document provides guidelines and information for contributors.

## How to Contribute

### Reporting Issues

If you find a bug or have a feature request:

1. Check if the issue already exists in the [Issues](https://github.com/NorthIndustries/DU_OrePoolAdmin/issues) section
2. Create a new issue with:
   - Clear, descriptive title
   - Detailed description of the problem or feature request
   - Steps to reproduce (for bugs)
   - Expected vs actual behavior
   - System information (OS, Python version)

### Submitting Pull Requests

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/amazing-feature`
3. **Make your changes**:
   - Follow the coding style guidelines
   - Add tests if applicable
   - Update documentation as needed
4. **Test your changes**: Ensure all existing functionality still works
5. **Commit your changes**: `git commit -m 'Add amazing feature'`
6. **Push to your branch**: `git push origin feature/amazing-feature`
7. **Open a Pull Request**

## Development Guidelines

### Code Style

- Follow PEP 8 Python style guidelines
- Use meaningful variable and function names
- Add docstrings to all functions and classes
- Keep functions focused and small
- Use type hints where appropriate

### Testing

- Test all new functionality thoroughly
- Ensure backward compatibility
- Test with various ore pool file sizes
- Verify error handling works correctly

### Documentation

- Update README.md for new features
- Add examples for new commands
- Update help text and docstrings
- Keep CHANGELOG.md updated

## Development Setup

### Prerequisites

- Python 3.6 or higher
- Git
- Text editor or IDE

### Setup

1. Clone your fork:

```bash
git clone https://github.com/NorthIndustries/DU_OrePoolAdmin.git
cd DU_OrePoolAdmin
```

2. Run the setup script:

```bash
python setup.py
```

3. Test the installation:

```bash
python OrePoolAdmin.py --help
python OrePoolAdmin_Examples.py
```

## Areas for Contribution

### High Priority

- **Performance Optimization**: Improve handling of large ore pool files
- **Error Handling**: Better error messages and recovery
- **Testing**: Add comprehensive test suite
- **Documentation**: Improve examples and tutorials

### Medium Priority

- **GUI Interface**: Create a graphical user interface
- **Batch Operations**: Support for modifying multiple tiles at once
- **Import/Export**: Support for different file formats
- **Configuration**: User-configurable settings

### Low Priority

- **Advanced Features**: Complex ore distribution algorithms
- **Plugins**: Extensible plugin system
- **Docker**: Containerization support
- **CI/CD**: Automated testing and deployment

## Bug Reports

When reporting bugs, please include:

- **Environment**: OS, Python version, file sizes
- **Steps to reproduce**: Exact commands and file contents
- **Expected behavior**: What should happen
- **Actual behavior**: What actually happens
- **Error messages**: Full error output
- **Sample files**: Minimal example that reproduces the issue

## Feature Requests

For feature requests, please include:

- **Use case**: Why is this feature needed?
- **Proposed solution**: How should it work?
- **Alternatives**: Other ways to solve the problem
- **Impact**: Who would benefit from this feature?

## Code Review Process

All submissions require review. We'll review:

- **Functionality**: Does it work as intended?
- **Code quality**: Is it readable and maintainable?
- **Performance**: Does it impact performance?
- **Documentation**: Is it properly documented?
- **Testing**: Are there appropriate tests?

## Commit Message Guidelines

Use clear, descriptive commit messages:

- **Format**: `type: description`
- **Types**: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`
- **Examples**:
  - `feat: add set-ore command for tile modification`
  - `fix: handle missing ore types gracefully`
  - `docs: update README with new examples`

## License

By contributing to DU_OrePoolAdmin, you agree that your contributions will be licensed under the MIT License.

## Recognition

Contributors will be recognized in:

- CONTRIBUTORS.md file
- Release notes
- Project documentation

## Getting Help

If you need help contributing:

1. Check existing [Issues](https://github.com/NorthIndustries/DU_OrePoolAdmin/issues)
2. Read the [README.md](README.md) and documentation
3. Open a new issue with the `question` label
4. Join the community discussions

Thank you for contributing to DU_OrePoolAdmin!
