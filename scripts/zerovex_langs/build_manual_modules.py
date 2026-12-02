#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build zerovex_langs/*.py from es template + per-locale string maps (no external API)."""
from __future__ import annotations

import ast
import importlib.util
import json
import sys
from pathlib import Path

DIR = Path(__file__).resolve().parent
MAPS = DIR / "maps"
sys.path.insert(0, str(DIR.parent))


def load_es():
    spec = importlib.util.spec_from_file_location("zerovex_es", DIR / "es.py")
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def deep_map_str(obj, table: dict[str, str]):
    if isinstance(obj, str):
        return table.get(obj, obj)
    if isinstance(obj, dict):
        return {k: deep_map_str(v, table) for k, v in obj.items()}
    if isinstance(obj, list):
        return [deep_map_str(x, table) for x in obj]
    if isinstance(obj, tuple):
        return tuple(deep_map_str(x, table) for x in obj)
    return obj


def load_map(code: str) -> dict[str, str]:
    path = MAPS / f"{code}.json"
    return json.loads(path.read_text(encoding="utf-8"))


def write_module(code: str, cash: str, base: dict, ty: dict[str, str]) -> None:
    header = '''# -*- coding: utf-8 -*-
from __future__ import annotations

from zerovex_langs._shared import merge

'''
    body = (
        f"CASH_FAQ = {cash!r}\n\n"
        f"_BASE = {repr(base)}\n\n"
        f"TY = {repr(ty)}\n\n\n"
        "def build(campaign: dict) -> dict:\n"
        "    return merge(_BASE, campaign, CASH_FAQ)\n"
    )
    (DIR / f"{code}.py").write_text(header + body, encoding="utf-8")
    print("wrote", code)


def main() -> None:
    es = load_es()
    for code in ("pt", "de", "pl", "hu", "sk", "cz", "lv"):
        table = load_map(code)
        cash_es = es.CASH_FAQ.replace("{price}", "__PRICE__")
        cash = table.get(cash_es, cash_es).replace("__PRICE__", "{price}")
        base = deep_map_str(es._BASE, table)
        ty = {k: table.get(v, v) for k, v in es.TY.items()}
        write_module(code, cash, base, ty)


if __name__ == "__main__":
    main()
