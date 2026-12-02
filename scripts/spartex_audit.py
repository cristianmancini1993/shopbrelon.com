#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Compare Spartex GEO landing structure vs IT and grep Italian markers."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from spartex_i18n import CAMPAIGNS

IT_PATH = ROOT / "it" / "spartex-alt" / "landing.html"

ITALIAN_MARKERS = [
    "Solo Oggi",
    "SOLO OGGI",
    "Completa l'ordine",
    "Domande frequenti",
    "Nessun anticipo",
    "ORDINA ADESSO",
    "Paghi solo",
    "cliente verificato",
    "Inserisci nome",
    "Numero di Telefono",
    "Attrezzatura tradizionale",
    "Confronto diretto",
    "Utilizziamo cookie",
    "Spedizione gratuita — PAGAMENTO",
]

MIXED_LANG_MARKERS = [
    "Stock promocyjny",
    "Livrare express",
    "Recensione Spartex",
    "Kemppi",
    "Autronix",
    "Orbimix™",
    "Welding Machine",
]

WRONG_BRAND_RE = re.compile(
    r"\b(?:Kemppi|Autronix|Thermoris|Zerovex|Orbimix)(?!-landing)\b",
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
        slug = f"spartex-{c['offer_id']}"
        path = ROOT / geo / slug / "landing.html"
        if not path.exists():
            print(f"{geo}: MISSING {path}")
            fail = True
            continue

        html = path.read_text(encoding="utf-8")
        st = structure_counts(html)
        diff = {k: st[k] - it_struct[k] for k in it_struct if st[k] != it_struct[k]}
        markers = [m for m in ITALIAN_MARKERS if m in html]
        mixed = [m for m in MIXED_LANG_MARKERS if m in html]
        brand_hits = WRONG_BRAND_RE.findall(html)

        status = "OK"
        if diff or markers or mixed or brand_hits:
            status = "WARN"
            if diff or mixed or brand_hits:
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

    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())