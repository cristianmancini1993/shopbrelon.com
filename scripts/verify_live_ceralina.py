#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Smoke-test live Ceralina landings for language leaks and brand."""
from __future__ import annotations

import re
import urllib.request

URLS = [
    ("IT", "it", "https://shopbrelon.com/it/ceralina/landing.html"),
    ("LV", "lv", "https://shopbrelon.com/lv/ceralina-4095/landing.html"),
    ("LT", "lt", "https://shopbrelon.com/lt/ceralina-3178/landing.html"),
    ("DE", "de", "https://shopbrelon.com/de/ceralina-3177/landing.html"),
    ("ES", "es", "https://shopbrelon.com/es/ceralina-3176/landing.html"),
    ("HR", "hr", "https://shopbrelon.com/hr/ceralina-1876/landing.html"),
    ("SI", "sl", "https://shopbrelon.com/si/ceralina-1875/landing.html"),
    ("SK", "sk", "https://shopbrelon.com/sk/ceralina-1874/landing.html"),
    ("CZ", "cs", "https://shopbrelon.com/cz/ceralina-1873/landing.html"),
    ("PT", "pt", "https://shopbrelon.com/pt/ceralina-1476/landing.html"),
    ("RO", "ro", "https://shopbrelon.com/ro/ceralina-1387/landing.html"),
    ("PL", "pl", "https://shopbrelon.com/pl/ceralina-1386/landing.html"),
    ("HU", "hu", "https://shopbrelon.com/hu/ceralina-1382/landing.html"),
]

PL_MARKERS = ("Płatność przy odbiorze", "OFERTA PROMOCYJNA", "Zweryfikowany zakup", "W zwykłych garnkach")
OLD_BRANDS = ("Ferrovex", "Ventarix", "Domella", "Glacier", "ARCTRON")


def fetch(url: str) -> tuple[int, str]:
    req = urllib.request.Request(url, headers={"User-Agent": "CeralinaVerify/1.0"})
    with urllib.request.urlopen(req, timeout=25) as resp:
        return resp.status, resp.read().decode("utf-8", "replace")


def main() -> None:
    for country, loc, url in URLS:
        try:
            code, html = fetch(url)
        except Exception as exc:
            print(f"FAIL {country} HTTP error {exc}")
            continue
        issues = []
        if code != 200:
            issues.append(f"status={code}")
        if "Ceralina™" not in html and "Ceralina" not in html:
            issues.append("missing brand Ceralina™")
        for b in OLD_BRANDS:
            if b.lower() in html.lower():
                issues.append(f"old brand {b}")
        if loc not in ("pl",):
            for m in PL_MARKERS:
                if m in html:
                    issues.append(f"PL leak: {m}")
        if loc != "it" and "pentole antiaderenti" in html and "Set di pentole" in html:
            issues.append("IT title leak")
        lang_ok = re.search(rf'<html lang="{loc}"', html) or (
            loc == "cs" and '<html lang="cs"' in html
        )
        if not lang_ok and loc != "cs":
            if not re.search(rf'<html lang="{loc}"', html):
                issues.append(f"lang attribute not {loc}")
        status = "OK" if not issues else "; ".join(issues)
        print(f"{country:3} {url} -> {status}")


if __name__ == "__main__":
    main()
