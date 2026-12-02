#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Multi-pass audit: Thermoris™ campaign copy — no foreign leakage or wrong brands."""
from __future__ import annotations

import ast
import importlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from thermoris_i18n import CAMPAIGNS

ROMANIAN_MARKERS = [
    "Livrare în",
    "Reglare inteligentă",
    "Filtrare pe mai multe",
    "Plată ramburs",
    "VREAU THERMORIS",
    "doar azi",
    "DOAR AZI",
    "Se trimite...",
    "Află mai multe",
    "Disponibilitate:",
    "FUNCȚII. 1 THERMORIS",
    "CONFORT ÎN ORICE",
    "COMANDĂ THERMORIS",
    "Clasă A+++",
    "LIVRARE GRATUITĂ",
    "Plătiți doar",
    "achiziție verificată",
    "În cutie",
]

ITALIAN_MARKERS = [
    "Pagamento alla consegna in Italia",
    "Spedizione rapida in tutta Italia",
    "Nella confezione",
    "DOMANDE FREQUENTI",
    "Consegna in 24-48 ore",
    "Garanzia di 2 anni",
    "RISCALDA CASA FINO",
    "stanno guardando Thermoris",
    "persone</strong> stanno",
    "Chi siamo",
    "Contattaci",
    "Politica di spedizione",
    "Solo Oggi",
    "SOLO OGGI",
    "Invio in corso",
    "Scopri di più",
    "Condizionatore tradizionale",
    "Acquisto verificato",
    "Ordine ricevuto — Attendi",
    "Il tuo ordine Thermoris",
    "Usiamo cookie tecnici",
    "intelligenza artificiale",
    "Tutti i diritti riservati",
]

FORBIDDEN_BRANDS = ["Ventarix", "VENTARIX", "Ceralina", "Emberis", "Ferrovex"]


def _load_base_strings(geo: str) -> str:
    mod = importlib.import_module(f"thermoris_langs.{geo}")
    ty = getattr(mod, "TY", {})
    ty_values = "".join(ty.values()) if isinstance(ty, dict) else ""
    return repr(mod._BASE) + ty_values


def audit_text(text: str, geo: str, lang: str, label: str) -> list[str]:
    issues: list[str] = []
    if geo != "ro":
        for m in ROMANIAN_MARKERS:
            if m in text:
                issues.append(f"{label}: RO leak {m!r}")
    if geo != "it":
        for m in ITALIAN_MARKERS:
            if m in text:
                issues.append(f"{label}: IT leak {m!r}")
    for brand in FORBIDDEN_BRANDS:
        if brand in text:
            issues.append(f"{label}: forbidden brand {brand!r}")
    return issues


def audit_file(path: Path, geo: str, lang: str) -> list[str]:
    if not path.exists():
        return [f"missing {path.relative_to(ROOT)}"]
    text = path.read_text(encoding="utf-8", errors="replace")
    return audit_text(text, geo, lang, path.relative_to(ROOT).as_posix())


def main() -> int:
    issues: list[str] = []

    for c in CAMPAIGNS:
        geo = c["geo"]
        lang = c.get("lang", geo)
        try:
            issues.extend(audit_text(_load_base_strings(geo), geo, lang, f"pack:{geo}"))
        except Exception as exc:  # noqa: BLE001
            issues.append(f"pack:{geo}: failed to load — {exc}")

    for c in CAMPAIGNS:
        geo = c["geo"]
        lang = c.get("lang", geo)
        slug = f"thermoris-{c['offer_id']}"
        folder = ROOT / geo / slug
        for name in ("landing.html", "thank-you.html"):
            issues.extend(audit_file(folder / name, geo, lang))

    if issues:
        print("AUDIT FAIL")
        for line in sorted(set(issues)):
            print(line)
        return 1
    print("AUDIT OK — all 13 Thermoris geos passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
