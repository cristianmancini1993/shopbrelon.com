#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Write {pt,de,pl,hu,sk,cz,lv}.json maps (Spanish key -> localized value)."""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
MAPS = Path(__file__).resolve().parent
sys.path.insert(0, str(DIR.parent))

from zerovex_langs.maps.translations_data import LOCALE_TABLES  # noqa: E402


def load_es_module():
    spec = importlib.util.spec_from_file_location("zerovex_es", DIR / "es.py")
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def pair_walk(es_o, loc_o, pairs: dict[str, str]) -> None:
    if isinstance(es_o, str) and isinstance(loc_o, str):
        pairs[es_o] = loc_o
    elif isinstance(es_o, dict) and isinstance(loc_o, dict):
        for k in es_o:
            pair_walk(es_o[k], loc_o[k], pairs)
    elif isinstance(es_o, (list, tuple)) and isinstance(loc_o, (list, tuple)):
        for a, b in zip(es_o, loc_o):
            pair_walk(a, b, pairs)


def load_de_from_module() -> dict[str, str]:
    spec = importlib.util.spec_from_file_location("zerovex_de", DIR / "de.py")
    de = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(de)
    es = load_es_module()
    pairs: dict[str, str] = {}
    pair_walk(es._BASE, de._BASE, pairs)
    for itk, esv in es.TY.items():
        pairs[esv] = de.TY.get(itk, esv)
    pairs[es.CASH_FAQ.replace("{price}", "__PRICE__")] = de.CASH_FAQ.replace(
        "{price}", "__PRICE__"
    )
    return pairs


def main() -> None:
    sources: list[str] = json.loads((MAPS / "es_strings.json").read_text(encoding="utf-8"))
    assert len(sources) == 160
    de_seed = load_de_from_module()
    for code in ("pt", "de", "pl", "hu", "sk", "cz", "lv"):
        table = dict(LOCALE_TABLES[code])
        if code == "de":
            table = {**de_seed, **table}
        out: dict[str, str] = {}
        for src in sources:
            out[src] = table.get(src, src)
        if out.get("placeholder") != "placeholder":
            out["placeholder"] = "placeholder"
        missing = [s for s in sources if out[s] == s and s != "placeholder"]
        if missing:
            raise SystemExit(f"{code}: {len(missing)} strings still Spanish, e.g. {missing[0][:60]}")
        path = MAPS / f"{code}.json"
        path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("wrote", path.name, len(out))


if __name__ == "__main__":
    main()
