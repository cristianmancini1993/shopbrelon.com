#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Compare GEO landing against Italian source strings still present."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from autronix_i18n import get_landing_replacements, _campaign
from autronix_all_pairs import locale_strings

IT_PATH = ROOT / "it" / "autronix-alt" / "landing.html"
GEOS = ["hu", "si", "cz", "es", "pt", "pl", "de", "sk", "lv"]


def italian_needles() -> list[str]:
    """Long Italian fragments that must not appear in GEO pages."""
    needles: set[str] = set()
    for geo in GEOS:
        c = _campaign(geo)
        L = locale_strings(geo, c)
        for old, _new in get_landing_replacements(geo, L):
            if len(old) >= 12 and re.search(r"[àèéìòù']|^[A-ZÀÈ].* (la |il |di |per |che )", old, re.I):
                needles.add(old)
            elif any(
                w in old
                for w in (
                    "Solo Oggi",
                    "Nessun",
                    "ORDINA",
                    "Domande",
                    "Completa",
                    "Inserisci",
                    "Nome e",
                    "Numero di",
                    "Indirizzo",
                    "Cliente verificato",
                    "Paghi solo",
                    "Contatti",
                    "Informazioni",
                    "Tutti i diritti",
                    "SOLO OGGI",
                )
            ):
                needles.add(old)
    # always check core IT blocks
    it = IT_PATH.read_text(encoding="utf-8")
    for pat in [
        r"<h1[^>]*>([^<]{20,})</h1>",
        r"<h2[^>]*>([^<]{10,})</h2>",
        r"<h3[^>]*>([^<]{10,})</h3>",
        r"<p[^>]*>([^<]{30,})</p>",
    ]:
        for m in re.finditer(pat, it):
            s = m.group(1).strip()
            if "Autronix" in s or any(c in s for c in "àèéìòù"):
                needles.add(s)
    return sorted(needles, key=len, reverse=True)


def main() -> int:
    needles = italian_needles()
    fail = False
    for geo in GEOS:
        c = _campaign(geo)
        slug = f"autronix-{c['offer_id']}"
        path = ROOT / geo / slug / "landing.html"
        html = path.read_text(encoding="utf-8")
        found: list[str] = []
        for n in needles:
            if n in html:
                found.append(n[:80] + ("…" if len(n) > 80 else ""))
        if found:
            fail = True
            print(f"{geo}: {len(found)} untranslated IT fragment(s)")
            for f in found[:15]:
                print(f"  · {f}")
        else:
            print(f"OK {geo}")
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())