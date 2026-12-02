#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate pt/de/pl/hu/sk/cz/lv modules from es.py via machine translation."""
from __future__ import annotations

import importlib.util
import sys
import time
from pathlib import Path

from deep_translator import GoogleTranslator

DIR = Path(__file__).resolve().parent
ROOT = DIR.parent
sys.path.insert(0, str(ROOT))

_spec = importlib.util.spec_from_file_location("zerovex_es", DIR / "es.py")
_es = importlib.util.module_from_spec(_spec)
assert _spec.loader is not None
_spec.loader.exec_module(_es)

LANG_MAP = {
    "pt": "pt",
    "de": "de",
    "pl": "pl",
    "hu": "hu",
    "sk": "sk",
    "cz": "cs",
    "lv": "lv",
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

MODULE_HEADER = '''# -*- coding: utf-8 -*-
from __future__ import annotations

from zerovex_langs._shared import merge

CASH_FAQ = {cash!r}

_BASE = {base!r}

TY = {ty!r}


def build(campaign: dict) -> dict:
    return merge(_BASE, campaign, CASH_FAQ)
'''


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


def translate_all(texts: list[str], target: str) -> dict[str, str]:
    from deep_translator import MyMemoryTranslator

    google = GoogleTranslator(source="es", target=target)
    memory_targets = {
        "pt": "pt-PT",
        "de": "de-DE",
        "pl": "pl-PL",
        "hu": "hu-HU",
        "sk": "sk-SK",
        "cs": "cs-CZ",
        "lv": "lv-LV",
    }
    memory = MyMemoryTranslator(source="es-ES", target=memory_targets.get(target, target))
    out: dict[str, str] = {"placeholder": "placeholder"}
    total = len(texts)
    for i, src in enumerate(texts, start=1):
        if src == "placeholder":
            continue
        translated = None
        for attempt in range(6):
            try:
                translated = google.translate(src)
                break
            except Exception as exc:
                wait = min(30, 2 ** attempt)
                print(f"  [{i}/{total}] google retry {attempt + 1}: {exc}")
                time.sleep(wait)
        if not translated or translated == src:
            try:
                translated = memory.translate(src)
            except Exception:
                translated = src
        out[src] = translated or src
        if i % 5 == 0 or i == total:
            print(f"  {i}/{total} -> {target}")
        time.sleep(2.2)
    return out


def main() -> None:
    strings: set[str] = set()
    collect_strings(_es._BASE, strings)
    for v in _es.TY.values():
        strings.add(v)
    strings.discard("placeholder")
    cash_es = _es.CASH_FAQ.replace("{price}", "__PRICE__")
    strings.add(cash_es)
    ordered = sorted(strings, key=len)

    only = sys.argv[1:] if len(sys.argv) > 1 else list(LANG_MAP.keys())
    for code in only:
        if code not in LANG_MAP:
            continue
        target = LANG_MAP[code]
        print("LANG", code)
        cache = translate_all(ordered, target)
        cash = cache[cash_es].replace("__PRICE__", "{price}")

        base = deep_map(_es._BASE, cache)
        if code in FEAT1_P:
            base["feat1_p"] = FEAT1_P[code]
        ty = {k: cache.get(v, v) for k, v in _es.TY.items()}
        text = MODULE_HEADER.format(cash=cash, base=base, ty=ty)
        (DIR / f"{code}.py").write_text(text, encoding="utf-8")
        print("wrote", code)


if __name__ == "__main__":
    main()
