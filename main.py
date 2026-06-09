#!/usr/bin/env python3
"""
Kingdom of Shadows - Medieval Dark Fantasy Adventure Game
Inspired by Terraria with Pixel Art Dark Fantasy Aesthetics
"""

import sys
import os

# Adicionar o diretório raiz ao path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.game import main

if __name__ == "__main__":
    main()
