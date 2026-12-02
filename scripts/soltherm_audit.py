#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Compare Soltherm GEO landing structure vs IT and grep Italian markers."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from soltherm_i18n import CAMPAIGNS, slug_for

IT_PATH = ROOT / "it" / "soltherm-alt" / "landing.html"

ITALIAN_MARKERS = [
    "Solo Oggi",
    "SOLO OGGI",
    "Completa il tuo ordine",
    "Domande frequenti",
    "Nessun anticipo",
    "ORDINA ORA",
    "Paghi solo",
    "Cliente verificata",
    "Inserisci nome",
    "Numero di Telefono",
    "Condizionatore tradizionale",
    "Confronto diretto",
    "Utilizziamo cookie",
    "SPEDIZIONE GRATUITA — PAGAMENTO",
    "Riscalda fino a 90",
]

MIXED_LANG_MARKERS = [
    "Spartex",
    "Thermoris",
    "Autronix",
    "Orbimix™",
]

WRONG_BRAND_RE = re.compile(
    r"\b(?:Spartex|Thermoris|Autronix|Orbimix)(?!-landing)\b",
    re.I,
)


def structure_counts(html: str) -> dict[str, int]:
    return {
        "h1": len(re.findall(r"<h1\b", html)),
        "h2": len(re.findall(r"<h2\b", html)),
        "h3": len(re.findall(r"<h3\b", html)),
        "h4": len(re.findall(r"<h4\b", html)),
        "p": len(re.findall(r"<p\b", html)),
        "faq-item": len(re.findall(r'class="faq-item"', html)),
        "testimonial": len(re.findall(r'class="testimonial"', html)),
        "why-block": len(re.findall(r'class="why-block', html)),
        "feature-item": len(re.findall(r'class="feature-item"', html)),
        "table_tr": len(re.findall(r"<tr>", html)),
        "li": len(re.findall(r"<li>", html)),
    }


def main() -> int:
    it_html = IT_PATH.read_text(encoding="utf-8")
    it_struct = structure_counts(it_html)
    fail = False

    print("IT structure:", it_struct)
    print()

    for c in CAMPAIGNS:
        geo = c["geo"]
        slug = slug_for(c)
        path = ROOT / geo / slug / "landing.html"
        if not path.exists():
            print(f"{geo}: MISSING {path}")
            fail = True
            continue

        html = path.read_text(encoding="utf-8")
        st = structure_counts(html)
        diff = {k: st[k] - it_struct[k] for k in it_struct if st[k] != it_struct[k]}
        markers = [] if geo == "it" else [m for m in ITALIAN_MARKERS if m in html]
        mixed = [m for m in MIXED_LANG_MARKERS if m in html]
        brand_hits = WRONG_BRAND_RE.findall(html)

        status = "OK"
        if diff or markers or mixed or brand_hits:
            status = "WARN"
            if diff or mixed or brand_hits or markers:
                fail = True
        print(f"{status} {geo}/{slug}")
        if diff:
            print(f"  structure diff vs IT: {diff}")
        else:
            print("  structure: match IT")
        if markers:
            print(f"  Italian markers ({len(markers)}): {', '.join(markers[:8])}")
        else:
            print("  Italian markers: none")
        if mixed:
            print(f"  mixed-language ({len(mixed)}): {', '.join(mixed)}")
        if brand_hits:
            print(f"  wrong brand: {', '.join(sorted(set(brand_hits)))}")

        if 'class="soltherm-landing"' not in html and geo != "it":
            print("  missing body class soltherm-landing")
            fail = True
        if "soltherm-hero-mobile.css" not in html:
            print("  missing soltherm-hero-mobile.css")
            fail = True

        offer_id = str(c["offer_id"])
        canon = re.search(r'<link rel="canonical" href="([^"]+)"', html)
        if canon:
            href = canon.group(1)
            if f"offer_id={offer_id}" not in href or "?offer_id=" in href.split(f"offer_id={offer_id}", 1)[-1]:
                print(f"  bad canonical: {href}")
                fail = True
        if f"OFFER_NAME: 'Soltherm {offer_id}'" not in html:
            print(f"  wrong OFFER_NAME (expected Soltherm {offer_id})")
            fail = True
        if geo != "it" and WRONG_BRAND_RE.search(html):
            print(f"  wrong brand in HTML text: {WRONG_BRAND_RE.findall(html)}")

    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())