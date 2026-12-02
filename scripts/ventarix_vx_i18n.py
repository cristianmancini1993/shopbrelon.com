# -*- coding: utf-8 -*-
"""Hand-maintained Ventarix™ product copy (VX) per geo."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from ventarix_langs.vx_native_data import PACKS

VX: dict[str, dict] = dict(PACKS)
