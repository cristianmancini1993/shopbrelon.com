#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""One-shot emitter: writes scripts/ventarix_langs/*.py from ventarix_lang_packs.json."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "ventarix_langs"
PACKS = Path(__file__).with_name("ventarix_lang_packs.json")


def py_module(mod_name: str, base: dict, ty: dict[str, str]) -> str:
    return f'''# -*- coding: utf-8 -*-
from __future__ import annotations

from ventarix_langs._shared import with_prices

_BASE = {json.dumps(base, ensure_ascii=False, indent=4)}

TY: dict[str, str] = {json.dumps(ty, ensure_ascii=False, indent=4)}


def build(campaign: dict) -> dict:
    return with_prices(_BASE, campaign)
'''


def main() -> None:
    data = json.loads(PACKS.read_text(encoding="utf-8"))
    ROOT.mkdir(parents=True, exist_ok=True)
    for mod, pack in data.items():
        path = ROOT / f"{mod}.py"
        path.write_text(py_module(mod, pack["base"], pack["ty"]), encoding="utf-8")
        print("wrote", path.name)


if __name__ == "__main__":
    main()
