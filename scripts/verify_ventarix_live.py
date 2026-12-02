#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Production QA for Ventarix GEO landings."""
from __future__ import annotations

import re
import sys
import urllib.request

URLS = [
    ("RO", "ro", "https://shopbrelon.com/ro/ventarix-1298/landing.html"),
    ("ES", "es", "https://shopbrelon.com/es/ventarix-3061/landing.html"),
    ("DE", "de", "https://shopbrelon.com/de/ventarix-3063/landing.html"),
    ("PL", "pl", "https://shopbrelon.com/pl/ventarix-3065/landing.html"),
    ("HU", "hu", "https://shopbrelon.com/hu/ventarix-3066/landing.html"),
    ("SK", "sk", "https://shopbrelon.com/sk/ventarix-3292/landing.html"),
    ("SI", "sl", "https://shopbrelon.com/si/ventarix-3293/landing.html"),
    ("HR", "hr", "https://shopbrelon.com/hr/ventarix-3294/landing.html"),
    ("PT", "pt", "https://shopbrelon.com/pt/ventarix-3344/landing.html"),
    ("CZ", "cs", "https://shopbrelon.com/cz/ventarix-3354/landing.html"),
    ("LV", "lv", "https://shopbrelon.com/lv/ventarix-4243/landing.html"),
]

ITALIAN_MARKERS = [
    "Compila il modulo",
    "Nome e Cognome*",
    "Indirizzo di consegna",
    "Numero di Telefono",
    "LO SCONTO DEL 50%",
    "Chi siamo",
    "Contattaci",
    "BASTA SOFFRIRE",
    "climatizzatori",
    "stanno guardando",
    "Scopri di più",
    "L'ho comprato",
    "Basta climatizzatori",
    "Acquisto verificato",
    "GlacierAir",
    "Ventarix 3990",
]

WRONG_BRANDS = ["GlacierAir", "Ferrovex", "Climoris", "Fold360", "Trevix"]

FIELD_RE = re.compile(r'<div class="field">', re.I)


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "VentarixQA/1.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read().decode("utf-8", errors="replace")


def main() -> int:
    fails = 0
    for country, lang, url in URLS:
        issues: list[str] = []
        try:
            html = fetch(url)
        except Exception as e:
            print(f"{country} FAIL fetch: {e}")
            fails += 1
            continue
        m = re.search(r'<html[^>]+lang="([^"]+)"', html, re.I)
        if not m or m.group(1) != lang:
            issues.append(f"lang={m.group(1) if m else '?'} expected {lang}")
        if html.count("Ventarix™") < 5:
            issues.append("Ventarix™ count low")
        for b in WRONG_BRANDS:
            if re.search(rf">\s*{b}", html) or f">{b}" in html:
                issues.append(f"brand {b}")
        for it in ITALIAN_MARKERS:
            if it in html:
                issues.append(f"IT leftover: {it!r}")
        if "OFFER_ID: '3990'" in html:
            issues.append("OFFER_ID still 3990")
        if len(FIELD_RE.findall(html)) != 3:
            issues.append("form field count != 3")
        if issues:
            fails += 1
            print(f"{country} {url}")
            for i in issues:
                print("  -", i)
        else:
            print(f"{country} OK")
    return fails


if __name__ == "__main__":
    sys.exit(main())
