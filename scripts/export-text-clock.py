#!/usr/bin/env python3
"""Export a literary clock text catalogue."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from text_clock import *

if __name__ == "__main__":
    main()
