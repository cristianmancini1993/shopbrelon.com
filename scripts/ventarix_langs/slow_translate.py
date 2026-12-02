#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Translate ro Ventarix locale module to other geos (MyMemory, throttled)."""
from __future__ import annotations

import importlib.util
import sys
import time
from pathlib import Path

from deep_translator import MyMemoryTranslator

DIR = Path(__file__).resolve().parent
SCRIPTS = DIR.parent
sys.path.insert(0, str(SCRIPTS))

SOURCE = (sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] in ("ro", "es") else "es")
TARGETS = sys.argv[2:] if len(sys.argv) > 2 else []

_src_path = DIR / f"{SOURCE}.py"
_spec = importlib.util.spec_from_file_location(f"ventarix_{SOURCE}", _src_path)
_src = importlib.util.module_from_spec(_spec)
assert _spec.loader is not None
_spec.loader.exec_module(_src)

LANGS = {
    "es": "es-ES",
    "de": "de-DE",
    "pl": "pl-PL",
    "hu": "hu-HU",
    "sk": "sk-SK",
    "si": "sl-SI",
    "hr": "hr-HR",
    "pt": "pt-PT",
    "cz": "cs-CZ",
    "lv": "lv-LV",
}

HEADER = '''# -*- coding: utf-8 -*-
from __future__ import annotations

from ventarix_langs._shared import with_prices

_BASE = {base!r}

TY: dict[str, str] = {ty!r}


def build(campaign: dict) -> dict:
    return with_prices(_BASE, campaign)
'''


def translate_tree(obj, tr: MyMemoryTranslator, cache: dict[str, str], label: str = ""):
    if isinstance(obj, str):
        if obj not in cache:
            for attempt in range(8):
                try:
                    cache[obj] = tr.translate(obj) or obj
                    print(f"ok {label[:52]}", flush=True)
                    break
                except Exception as exc:
                    wait = min(45, 2 ** attempt)
                    print(f"retry {attempt + 1} {wait}s {exc}", flush=True)
                    time.sleep(wait)
            else:
                cache[obj] = obj
                print(f"FAIL keep ro {label[:52]}", flush=True)
            time.sleep(2.5)
        return cache[obj]
    if isinstance(obj, dict):
        return {k: translate_tree(v, tr, cache, label) for k, v in obj.items()}
    if isinstance(obj, list):
        return [translate_tree(x, tr, cache, label) for x in obj]
    if isinstance(obj, tuple):
        return tuple(translate_tree(x, tr, cache, label) for x in obj)
    return obj


def fix_reviews(base: dict, verified: str, review_lbl: str) -> None:
    base["rev1_h"] = f"{review_lbl} — Giulia"
    base["rev2_h"] = f"{review_lbl} — Marco"
    base["rev3_h"] = f"{review_lbl} — Anna"
    base["rev1_a"] = f"Giulia Ricci — {verified}"
    base["rev2_a"] = f"Marco Rossi — {verified}"
    base["rev3_a"] = f"Anna Moretti — {verified}"


def write_lang(code: str, target: str) -> None:
    print("===", code, "===", flush=True)
    source_map = {"ro": "ro-RO", "es": "es-ES"}
    tr = MyMemoryTranslator(source=source_map[SOURCE], target=target)
    cache: dict[str, str] = {}
    base = translate_tree(_src._BASE, tr, cache, code)
    ty = {k: translate_tree(v, tr, cache, f"ty-{code}") for k, v in _src.TY.items()}
    verified = cache.get(
        "Compra verificada",
        cache.get("Achiziție verificată", "Verified purchase"),
    )
    review_lbl = cache.get("Reseña", cache.get("Recenzie", "Review"))
    fix_reviews(base, verified, review_lbl)
    tpl = _src._BASE.get("kit_promo_accent_tpl", "")
    if tpl in cache:
        base["kit_promo_accent_tpl"] = cache[tpl]
    (DIR / f"{code}.py").write_text(HEADER.format(base=base, ty=ty), encoding="utf-8")
    print("wrote", code, "cache", len(cache), flush=True)


def main() -> None:
    only = TARGETS or list(LANGS.keys())
    for code in only:
        if code not in LANGS:
            continue
        write_lang(code, LANGS[code])


if __name__ == "__main__":
    main()
