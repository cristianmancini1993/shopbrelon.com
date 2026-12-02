#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Translate es locale module to other geos using MyMemory (one string at a time)."""
from __future__ import annotations

import importlib.util
import sys
import time
from pathlib import Path

from deep_translator import MyMemoryTranslator

DIR = Path(__file__).resolve().parent
ROOT = DIR.parent
sys.path.insert(0, str(ROOT))

_spec = importlib.util.spec_from_file_location("zerovex_es", DIR / "es.py")
_es = importlib.util.module_from_spec(_spec)
assert _spec.loader is not None
_spec.loader.exec_module(_es)

LANGS = {
    "pt": "pt-PT",
    "de": "de-DE",
    "pl": "pl-PL",
    "hu": "hu-HU",
    "sk": "sk-SK",
    "cz": "cs-CZ",
    "lv": "lv-LV",
}

FEAT1_P: dict[str, str] = {
    "pt": "Entrega cómoda em todo Portugal",
    "de": "Bequeme Lieferung in ganz Deutschland",
    "pl": "Wygodna dostawa w całej Polsce",
    "hu": "Kényelmes kiszállítás egész Magyarországon",
    "sk": "Pohodné doručenie po celom Slovensku",
    "cz": "Pohodlné doručení po celé České republice",
    "lv": "Ērta piegāde visā Latvijā",
}

HEADER = '''# -*- coding: utf-8 -*-
from __future__ import annotations

from zerovex_langs._shared import merge

CASH_FAQ = {cash!r}

_BASE = {base!r}

TY = {ty!r}


def build(campaign: dict) -> dict:
    return merge(_BASE, campaign, CASH_FAQ)
'''


def translate_tree(obj, tr: MyMemoryTranslator, cache: dict[str, str], label: str = ""):
    if isinstance(obj, str):
        if obj == "placeholder":
            return obj
        if obj not in cache:
            for attempt in range(6):
                try:
                    cache[obj] = tr.translate(obj) or obj
                    print(f"ok {label[:48]}", flush=True)
                    break
                except Exception as exc:
                    wait = min(30, 2 ** attempt)
                    print(f"retry {attempt+1} {wait}s {exc}", flush=True)
                    time.sleep(wait)
            else:
                cache[obj] = obj
                print(f"FAIL keep es {label[:48]}", flush=True)
            time.sleep(0.8)
        return cache[obj]
    if isinstance(obj, dict):
        return {k: translate_tree(v, tr, cache, label) for k, v in obj.items()}
    if isinstance(obj, list):
        return [translate_tree(x, tr, cache, label) for x in obj]
    if isinstance(obj, tuple):
        return tuple(translate_tree(x, tr, cache, label) for x in obj)
    return obj


def write_lang(code: str, target: str) -> None:
    print("===", code, "===", flush=True)
    tr = MyMemoryTranslator(source="es-ES", target=target)
    cache: dict[str, str] = {}
    base = translate_tree(_es._BASE, tr, cache, code)
    if code in FEAT1_P:
        base["feat1_p"] = FEAT1_P[code]
    ty = {k: translate_tree(v, tr, cache, f"ty-{code}") for k, v in _es.TY.items()}
    cash = translate_tree(_es.CASH_FAQ.replace("{price}", "__PRICE__"), tr, cache, "cash").replace(
        "__PRICE__", "{price}"
    )
    (DIR / f"{code}.py").write_text(
        HEADER.format(cash=cash, base=base, ty=ty), encoding="utf-8"
    )
    print("wrote", code, "cache", len(cache), flush=True)


def main() -> None:
    only = sys.argv[1:] or list(LANGS.keys())
    for code in only:
        if code not in LANGS:
            continue
        write_lang(code, LANGS[code])


if __name__ == "__main__":
    main()
