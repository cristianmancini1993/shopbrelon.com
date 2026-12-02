#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Write ventarix_langs/*.py from hand-maintained VX packs + GA chrome."""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

DIR = Path(__file__).resolve().parent
SCRIPTS = DIR.parent
sys.path.insert(0, str(SCRIPTS))

from ventarix_lang_packs_builder import _load_ga, _ty_pack, build_base

HEADER = '''# -*- coding: utf-8 -*-
from __future__ import annotations

from ventarix_langs._shared import with_prices

_BASE = {base!r}

TY: dict[str, str] = {ty!r}


def build(campaign: dict) -> dict:
    return with_prices(_BASE, campaign)
'''

GA_KEYS = {
    "pl": "pl",
    "hu": "hu",
    "sk": "sk",
    "si": "si",
    "hr": "hr",
    "pt": "pt",
    "cz": "cz",
    "lv": "lv",
}


def load_vx():
    spec = importlib.util.spec_from_file_location(
        "ventarix_vx_i18n", SCRIPTS / "ventarix_vx_i18n.py"
    )
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod.VX


def main() -> None:
    ga_all = _load_ga()
    vx_all = load_vx()
    for mod, ga_key in GA_KEYS.items():
        if mod not in vx_all:
            raise KeyError(mod)
        ga = ga_all[ga_key]
        base = build_base(ga_key, ga, vx_all[mod])
        ty = _ty_pack(ga)
        path = DIR / f"{mod}.py"
        path.write_text(HEADER.format(base=base, ty=ty), encoding="utf-8")
        print("wrote", path.name)


if __name__ == "__main__":
    main()
