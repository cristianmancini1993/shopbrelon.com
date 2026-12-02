#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""One-shot: write si..lv.py VALS modules from bundle.py."""
from __future__ import annotations

from pathlib import Path

from autronix_langs.packs.locale_data.vals.bundle import ALL

ROOT = Path(__file__).resolve().parent
for geo, vals in ALL.items():
    (ROOT / f"{geo}.py").write_text(f"# -*- coding: utf-8 -*-\nVALS = {vals!r}\n", encoding="utf-8")
    print(geo, len(vals))