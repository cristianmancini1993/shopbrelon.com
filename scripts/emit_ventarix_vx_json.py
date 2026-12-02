#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Write ventarix_langs/*.py from vx/*.json + GlacierAir chrome fields."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from ventarix_lang_packs_builder import _load_ga, _ty_pack, build_base  # noqa: E402

VX = ROOT / "ventarix_langs" / "vx"
HEADER = '''# -*- coding: utf-8 -*-
from __future__ import annotations

from ventarix_langs._shared import with_prices

_BASE = {base!r}

TY: dict[str, str] = {ty!r}


def build(campaign: dict) -> dict:
    return with_prices(_BASE, campaign)
'''

GA_KEY = {
    "pl": "pl",
    "hu": "hu",
    "sk": "sk",
    "si": "si",
    "hr": "hr",
    "pt": "pt",
    "cz": "cz",
    "lv": "lv",
}


def main() -> None:
    ga_all = _load_ga()
    for mod, ga_key in GA_KEY.items():
        path = VX / f"{mod}.json"
        if not path.exists():
            raise SystemExit(f"missing {path}")
        vx = json.loads(path.read_text(encoding="utf-8"))
        ga = ga_all[ga_key]
        base = build_base(ga_key, ga, vx)
        ty = _ty_pack(ga)
        out = ROOT / "ventarix_langs" / f"{mod}.py"
        out.write_text(HEADER.format(base=base, ty=ty), encoding="utf-8")
        print("wrote", out.name)


if __name__ == "__main__":
    main()
