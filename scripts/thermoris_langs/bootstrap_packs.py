#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Materialize thermoris_langs/{geo}.py modules from PACKS corpus."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PACKS_FILE = ROOT / "packs.json"

MODULE_TEMPLATE = '''# -*- coding: utf-8 -*-
from __future__ import annotations

from thermoris_langs._shared import with_prices

_BASE = {landing!r}

TY: dict[str, str] = {ty!r}


def build(campaign: dict) -> dict:
    return with_prices(_BASE, campaign)
'''


def main() -> None:
    packs = json.loads(PACKS_FILE.read_text(encoding="utf-8"))
    for geo, data in packs.items():
        out = ROOT / f"{geo}.py"
        out.write_text(
            MODULE_TEMPLATE.format(landing=data["landing"], ty=data["ty"]),
            encoding="utf-8",
        )
        print("wrote", out.name)


if __name__ == "__main__":
    main()
