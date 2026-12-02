#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fix Soltherm landing canonical, og:url, and SITE_CONFIG OFFER_NAME per GEO offer."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

DOMAIN = "https://shopbrelon.com"


def patch_landing(path: Path, geo: str, slug: str, offer_id: str) -> None:
    url = f"{DOMAIN}/{geo}/{slug}/landing.html?offer_id={offer_id}"
    html = path.read_text(encoding="utf-8")
    html, n1 = re.subn(
        r'<link rel="canonical" href="[^"]*">',
        f'<link rel="canonical" href="{url}">',
        html,
        count=1,
    )
    html, n2 = re.subn(
        r'<meta property="og:url" content="[^"]*">',
        f'<meta property="og:url" content="{url}">',
        html,
        count=1,
    )
    html, n3 = re.subn(
        r"OFFER_NAME: '[^']*'",
        f"OFFER_NAME: 'Soltherm {offer_id}'",
        html,
        count=1,
    )
    if min(n1, n2, n3) != 1:
        raise RuntimeError(f"meta patch failed {path}: canonical={n1} og={n2} offer={n3}")
    path.write_text(html, encoding="utf-8")


def main() -> None:
    from soltherm_i18n import CAMPAIGNS, slug_for

    for c in CAMPAIGNS:
        geo = c["geo"]
        slug = slug_for(c)
        offer_id = str(c["offer_id"])
        p = ROOT / geo / slug / "landing.html"
        patch_landing(p, geo, slug, offer_id)
        print("OK", geo, offer_id)


if __name__ == "__main__":
    main()