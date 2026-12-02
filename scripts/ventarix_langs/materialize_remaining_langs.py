#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build remaining ventarix lang modules from es via translate package (Libre/google)."""
from __future__ import annotations

import importlib.util
import sys
import time
from pathlib import Path

from translate import Translator

DIR = Path(__file__).resolve().parent
SCRIPTS = DIR.parent
sys.path.insert(0, str(SCRIPTS))

HEADER = '''# -*- coding: utf-8 -*-
from __future__ import annotations

from ventarix_langs._shared import with_prices

_BASE = {base!r}

TY: dict[str, str] = {ty!r}


def build(campaign: dict) -> dict:
    return with_prices(_BASE, campaign)
'''

LANGS = {
    "pl": "pl",
    "hu": "hu",
    "sk": "sk",
    "si": "sl",
    "hr": "hr",
    "pt": "pt",
    "cz": "cs",
    "lv": "lv",
}


def load_es():
    spec = importlib.util.spec_from_file_location("ventarix_es", DIR / "es.py")
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def collect_strings(obj, out: set[str]) -> None:
    if isinstance(obj, str):
        out.add(obj)
    elif isinstance(obj, dict):
        for val in obj.values():
            collect_strings(val, out)
    elif isinstance(obj, (list, tuple)):
        for item in obj:
            collect_strings(item, out)


def deep_map(obj, table: dict[str, str]):
    if isinstance(obj, str):
        return table.get(obj, obj)
    if isinstance(obj, dict):
        return {k: deep_map(v, table) for k, v in obj.items()}
    if isinstance(obj, list):
        return [deep_map(x, table) for x in obj]
    if isinstance(obj, tuple):
        return tuple(deep_map(x, table) for x in obj)
    return obj


def fix_reviews(base: dict, review_lbl: str, verified: str) -> None:
    base["rev1_h"] = f"{review_lbl} — Giulia"
    base["rev2_h"] = f"{review_lbl} — Marco"
    base["rev3_h"] = f"{review_lbl} — Anna"
    base["rev1_a"] = f"Giulia Ricci — {verified}"
    base["rev2_a"] = f"Marco Rossi — {verified}"
    base["rev3_a"] = f"Anna Moretti — {verified}"


def translate_all(strings: list[str], to_lang: str) -> dict[str, str]:
    tr = Translator(from_lang="es", to_lang=to_lang)
    out: dict[str, str] = {}
    for i, src in enumerate(strings, 1):
        if not src.strip():
            out[src] = src
            continue
        try:
            out[src] = tr.translate(src) or src
        except Exception:
            out[src] = src
        if i % 20 == 0:
            print(f"  {i}/{len(strings)}", flush=True)
        time.sleep(0.35)
    return out


def write_lang(code: str, to_lang: str, es_mod) -> None:
    print("===", code, to_lang, flush=True)
    strings: set[str] = set()
    collect_strings(es_mod._BASE, strings)
    collect_strings(es_mod.TY, strings)
    ordered = sorted(strings, key=len)
    table = translate_all(ordered, to_lang)
    base = deep_map(es_mod._BASE, table)
    ty = {k: table.get(v, v) for k, v in es_mod.TY.items()}
    review_lbl = table.get("Reseña", "Reseña")
    verified = table.get("Compra verificada", "Compra verificada")
    fix_reviews(base, review_lbl, verified)
    tpl = es_mod._BASE.get("kit_promo_accent_tpl", "")
    if tpl in table:
        base["kit_promo_accent_tpl"] = table[tpl]
    (DIR / f"{code}.py").write_text(HEADER.format(base=base, ty=ty), encoding="utf-8")
    print("wrote", code, flush=True)


def main() -> None:
    es_mod = load_es()
    only = sys.argv[1:] or list(LANGS.keys())
    for code in only:
        if code not in LANGS:
            continue
        write_lang(code, LANGS[code], es_mod)


if __name__ == "__main__":
    main()
