#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Write thermoris_langs/{geo}.py from pack definitions."""
from __future__ import annotations

from pathlib import Path

from thermoris_langs.pack_defs._factory import make_pack

ROOT = Path(__file__).resolve().parent

GEOS: list[tuple[str, str]] = [
    ("ro", "ro"),
    ("cz", "cs"),
    ("si", "sl"),
    ("sk", "sk"),
    ("pl", "pl"),
    ("pt", "pt"),
    ("gr", "el"),
    ("hr", "hr"),
    ("es", "es"),
    ("de", "de"),
    ("hu", "hu"),
    ("lt", "lt"),
    ("lv", "lv"),
]

MODULE = '''# -*- coding: utf-8 -*-
from __future__ import annotations

from thermoris_langs._shared import with_prices

_BASE = {landing!r}

TY: dict[str, str] = {ty!r}


def build(campaign: dict) -> dict:
    return with_prices(_BASE, campaign)
'''


def main() -> None:
    for geo, lang in GEOS:
        pack = make_pack(geo, lang)
        path = ROOT / f"{geo}.py"
        path.write_text(
            MODULE.format(landing=pack["landing"], ty=pack["ty"]),
            encoding="utf-8",
        )
        print("wrote", path.name)


if __name__ == "__main__":
    main()
