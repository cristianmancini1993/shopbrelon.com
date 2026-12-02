#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Detect foreign-language leakage on Ceralina landings."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

LANDINGS = {
    "it": ROOT / "it" / "ceralina" / "landing.html",
    **{
        geo: ROOT / geo / f"ceralina-{oid}" / "landing.html"
        for oid, geo in {
            "4095": "lv", "3178": "lt", "3177": "de", "3176": "es",
            "1876": "hr", "1875": "si", "1874": "sk", "1873": "cz",
            "1476": "pt", "1387": "ro", "1386": "pl", "1382": "hu",
        }.items()
    },
}

# Phrases that should NOT appear outside their locale (it allowed on it only)
FOREIGN = {
    "pl": [
        "Płatność", "Tradycyjne", "Dostawa w", "OFERTA PROMOCYJNA", "RABAT 50%",
        "Zero zaliczek", "Godz", "W ciągu", "garnk", "Zweryfikowany",
        "Powłoka nieprzywierająca",
    ],
    "it": [
        "pentole", "Modulo", "Spedizione gratuita", "VANTAGGI PRINCIPALI",
        "Pagamento alla consegna", "Confronto diretto", "DOMANDE FREQUENTI",
    ],
    "de": ["Herkömmliche", "Kostenloser Versand"],
}

SKIP_ON = {"pl": {"pl"}, "it": {"it"}, "de": {"de"}}


def snippet(text: str, needle: str, width: int = 50) -> str:
    i = text.find(needle)
    if i < 0:
        return ""
    start = max(0, i - 20)
    end = min(len(text), i + len(needle) + width)
    return re.sub(r"\s+", " ", text[start:end]).strip()


def main() -> None:
    for loc, path in LANDINGS.items():
        if not path.exists():
            print(f"MISSING {path}")
            continue
        html = path.read_text(encoding="utf-8")
        low = html.lower()
        issues = []
        for lang, needles in FOREIGN.items():
            if loc in SKIP_ON.get(lang, set()):
                continue
            for n in needles:
                if n.lower() in low:
                    issues.append(f"{lang}:{n} → …{snippet(html, n)}…")
        for brand in ("Ferrovex", "Domella", "Ventarix", "Glacier", "ARCTRON"):
            if brand.lower() in low:
                issues.append(f"brand:{brand}")
        if issues:
            print(f"\n=== {loc} {path.relative_to(ROOT)} ({len(issues)} issues) ===")
            for x in issues[:25]:
                print(" ", x)
            if len(issues) > 25:
                print(f"  … +{len(issues)-25} more")


if __name__ == "__main__":
    main()
