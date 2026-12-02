#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Write native ventarix vx/*.json packs (no machine translation)."""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCRIPTS = ROOT.parent
VX = ROOT / "vx"
sys.path.insert(0, str(SCRIPTS))

spec = importlib.util.spec_from_file_location("packs", ROOT / "vx_native_data.py")
packs_mod = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(packs_mod)

for code, pack in packs_mod.PACKS.items():
    path = VX / f"{code}.json"
    path.write_text(json.dumps(pack, ensure_ascii=False, indent=2), encoding="utf-8")
    print("wrote", path.name)
