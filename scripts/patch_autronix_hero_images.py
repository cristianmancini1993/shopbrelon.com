#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Point each GEO landing hero (first product photo) to localized hero-{geo}.webp."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CACHE = "v=1"
GEOS = ("hu", "si", "cz", "es", "pt", "pl", "de", "sk", "lv")
OFFERS = {
    "hu": "1919",
    "si": "2765",
    "cz": "3283",
    "es": "3566",
    "pt": "3567",
    "pl": "3569",
    "de": "3694",
    "sk": "3695",
    "lv": "3696",
}


def patch(geo: str) -> None:
    slug = f"autronix-{OFFERS[geo]}"
    path = ROOT / geo / slug / "landing.html"
    hero = f"/assets/img/products/autronix/hero-{geo}.webp?{CACHE}"
    html = path.read_text(encoding="utf-8")
    html2, n = re.subn(
        r"/assets/img/products/autronix/hero\.webp\?v=\d+",
        hero,
        html,
    )
    if n != 3:
        raise RuntimeError(f"{path}: expected 3 hero refs, replaced {n}")
    path.write_text(html2, encoding="utf-8")
    print("OK", geo, hero)


def main() -> None:
    for geo in GEOS:
        patch(geo)


if __name__ == "__main__":
    main()