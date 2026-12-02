#!/usr/bin/env python3
import importlib.util
import json
import sys
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(DIR.parent))
MAPS = Path(__file__).resolve().parent


def load(code):
    spec = importlib.util.spec_from_file_location(code, DIR / f"{code}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def pair_walk(es_o, loc_o, pairs: dict[str, str]) -> None:
    if isinstance(es_o, str) and isinstance(loc_o, str):
        pairs[es_o] = loc_o
    elif isinstance(es_o, dict) and isinstance(loc_o, dict):
        for k in es_o:
            pair_walk(es_o[k], loc_o[k], pairs)
    elif isinstance(es_o, (list, tuple)) and isinstance(loc_o, (list, tuple)):
        for a, b in zip(es_o, loc_o):
            pair_walk(a, b, pairs)


es = load("es")
de = load("de")
pairs: dict[str, str] = {}
pair_walk(es._BASE, de._BASE, pairs)
for itk, esv in es.TY.items():
    pairs[esv] = de.TY.get(itk, esv)
pairs[es.CASH_FAQ.replace("{price}", "__PRICE__")] = de.CASH_FAQ.replace(
    "{price}", "__PRICE__"
)
sources = json.loads((MAPS / "es_strings.json").read_text(encoding="utf-8"))
missing = [s for s in sources if s not in pairs or pairs[s] == s]
print("pairs", len(pairs), "missing or untranslated", len(missing))
for s in missing[:30]:
    print("---", s[:100])
