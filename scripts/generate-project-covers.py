#!/usr/bin/env python3
"""Compatibility entry point; the full generator is generate-profile-assets.py."""
from pathlib import Path
import runpy

if __name__ == '__main__':
    runpy.run_path(str(Path(__file__).with_name('generate-profile-assets.py')), run_name='__main__')
