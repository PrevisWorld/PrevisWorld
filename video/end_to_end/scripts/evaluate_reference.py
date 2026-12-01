#!/usr/bin/env python3
"""I2C/V2C source-reference evaluation command-line entry point."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ivref.runner import main

if __name__ == '__main__':
    main()
