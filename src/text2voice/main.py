#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================================================
Project: Text2Voice (Text-to-Speech GUI with gTTS)
File: main.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-10-05
Updated: 2025-10-05
License: MIT License (see LICENSE file for details)
=====================================================================================================

Description:
CLI entry point that launches the Tkinter GUI application.

Usage:
python -m text2voice
# or, after install:
text2voice

Notes:
- Requires internet connectivity for gTTS synthesis.
"""

from .app import run_app


def main() -> None:
    run_app()


if __name__ == "__main__":
    main()
