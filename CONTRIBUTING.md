# Cyanox - Project Structure Guide

## Directory Structure

```
Cyanox/
├── cyanox/                          # Python package
│   ├── __init__.py                 # Package initialization
│   ├── cli.py                      # Command-line interface
│   └── interpretor.py              # Language interpreter core
├── cyanox_highlight/                # VS Code extension
│   ├── extension.js                # Extension entry point
│   ├── package.json                # Extension manifest
│   ├── language-configuration.json # Language configuration
│   ├── themes/
│   │   └── cyanox-color-theme.json # Color theme
│   ├── syntaxes/
│   │   └── cyanox.tmLanguage.json  # Syntax grammar
│   └── resources/                   # Extension resources
├── setup.py                         # Python package setup
├── README.md                        # User documentation
├── LICENSE                          # MIT License
├── .gitignore                       # Git ignore file
├── day6.cn                          # Example file
├── test_comprehensive.cn            # Comprehensive test suite
└── devlog.txt                       # Development log
```

## How to Release

### PyPI Release (Python Package)

1. Update version in `setup.py`
2. Build distribution:
   ```bash
   python setup.py sdist bdist_wheel
   ```
3. Upload to PyPI:
   ```bash
   pip install twine
   twine upload dist/*
   ```

### VS Code Marketplace Release (Extension)

1. Update version in `cyanox_highlight/package.json`
2. Build extension:
   ```bash
   cd cyanox_highlight
   npm install -g @vscode/vsce
   vsce package
   ```
3. Publish:
   ```bash
   vsce publish
   ```

## For Contributors

1. Fork the repository
2. Create a feature branch
3. Make changes
4. Test thoroughly with `test_comprehensive.cn`
5. Submit a pull request

## Testing

Run the comprehensive test suite:
```bash
cyanox test_comprehensive.cn
```

## Support

- Report issues on GitHub
- Suggest features via discussions
- Join the community!
