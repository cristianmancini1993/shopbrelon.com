#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit Autronix GEO landings for leftover Italian / wrong brand."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

IT_MARKERS = [
    "Solo Oggi",
    "Nessun anticipo",
    "Domande frequenti",
    "ORDINA ADESSO",
    "Completa l'ordine",
    "Inserisci nome",
    "Nome e cognome",
    "Numero di telefono",
    "Indirizzo di consegna",
    "Contatti",
    "Informazioni",
    "Tutti i diritti",
    "Cliente verificato",
    "Milano",
    "Bologna",
    "Verona",
    "Rendeljen",  # HU on SI
    "Keresztnév",  # HU on SI
    "SOLO OGGI",
    "Pagamento alla consegna",
    "chi siamo",
    "Termini e Condizioni",
]

OLD_BRANDS = [
    # CSS asset path may contain orbimix-landing-alt.css — not body text
    # "Orbimix",
    "Thermoris",
    "Ventarix",
    "GlacierAir",
    "Emberis",
    "Cozano",
    "Ceralina",
    "Spartex",
    "Zerovex",
]

GEOS = [
    ("hu", "autronix-1919"),
    ("si", "autronix-2765"),
    ("cz", "autronix-3283"),
    ("es", "autronix-3566"),
    ("pt", "autronix-3567"),
    ("pl", "autronix-3569"),
    ("de", "autronix-3694"),
    ("sk", "autronix-3695"),
    ("lv", "autronix-3696"),
]


def audit_file(path: Path, geo: str) -> list[str]:
    issues: list[str] = []
    text = path.read_text(encoding="utf-8")
    if "Autronix" not in text:
        issues.append("missing Autronix brand")
    for b in OLD_BRANDS:
        if re.search(re.escape(b), text, re.I):
            issues.append(f"old brand: {b}")
    for m in IT_MARKERS:
        if m in text:
            # allow "4-Way Stretch" etc
            issues.append(f"IT/foreign marker: {m}")
    if geo == "si":
        for hu in ("Rendeljen", "Keresztnév Vezetéknév", "Cím*"):
            if hu in text:
                issues.append(f"HU on SI: {hu}")
    if geo == "pt":
        if re.search(r"\bvocê\b|\bvoce\b|Encomende\b", text, re.I):
            issues.append("possible PT-BR")
    return issues


def main() -> int:
    all_ok = True
    for geo, slug in GEOS:
        p = ROOT / geo / slug / "landing.html"
        if not p.exists():
            print(f"MISSING {p}")
            all_ok = False
            continue
        issues = audit_file(p, geo)
        if issues:
            all_ok = False
            print(f"\n{geo}/{slug} — {len(issues)} issue(s)")
            for i in issues[:25]:
                print(f"  - {i}")
            if len(issues) > 25:
                print(f"  ... +{len(issues) - 25}")
        else:
            print(f"OK {geo}/{slug}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())