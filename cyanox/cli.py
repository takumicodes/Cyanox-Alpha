#!/usr/bin/env python3
"""Cyanox Language CLI Runner"""

import sys
import os
from . import __version__
from .interpretor import CyanoxInterpreter, CyanoxRuntimeError


def show_help():
    """Display help message"""
    print(f"""Cyanox v{__version__} - A simple programming language

Usage:
  cyanox <file.cn>      Run a Cyanox file
  cyanox --version      Show version
  cyanox --help         Show this help message

Examples:
  cyanox hello.cn
  cyanox script.cn

For more information, visit: https://github.com/yourusername/cyanox
""")


def show_version():
    """Display version"""
    print(f"Cyanox v{__version__}")


def main():
    """Main CLI entry point"""
    if len(sys.argv) < 2:
        show_help()
        sys.exit(1)
    
    arg = sys.argv[1]
    
    if arg in ('--help', '-h'):
        show_help()
        sys.exit(0)
    
    if arg in ('--version', '-v'):
        show_version()
        sys.exit(0)
    
    file_path = arg
    
    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' not found", file=sys.stderr)
        sys.exit(1)
    
    if not file_path.endswith('.cn'):
        print(f"Error: File must have .cn extension, got '{os.path.splitext(file_path)[1]}'", file=sys.stderr)
        sys.exit(1)
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            code = f.read()
    except Exception as e:
        print(f"Error reading file: {e}", file=sys.stderr)
        sys.exit(1)
    
    interpreter = CyanoxInterpreter()
    lines = code.split('\n')
    
    try:
        interpreter.execute(lines)
    except CyanoxRuntimeError as e:
        print(f"Runtime Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
