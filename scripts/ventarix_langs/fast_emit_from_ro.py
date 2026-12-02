#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

from deep_translator import MyMemoryTranslator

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
    "pl": "pl-PL",
    "hu": "hu-HU",
    "sk": "sk-SK",
    "si": "sl-SI",
    "hr": "hr-HR",
    "pt": "pt-PT",
    "cz": "cs-CZ",
    "lv": "lv-LV",
}

IT_REVIEWS = {
    "rev1_p": "«L'ho comprato per il salotto perché d'inverno faceva sempre un po' freddo. Ora la stanza si scalda velocemente e il condizionatore è davvero silenzioso. Sono molto soddisfatta, proprio quello che cercavo!»",
    "rev2_p": "«Ottimo condizionatore! Riscalda velocemente la stanza, è silenzioso e mantiene bene la temperatura. L'ho installato senza problemi, sono davvero soddisfatto dell'acquisto!»",
    "rev3_p": "«Prima dovevo regolare continuamente il vecchio condizionatore. Con questo imposto la temperatura e rimane stabile da sola. Comodissimo, soprattutto di notte!»",
}

ORDER_H2 = {
    "pl": "Zarezerwuj Ventarix™ w cenie promocyjnej",
    "hu": "Foglalja le a Ventarix™-et akciós áron",
    "sk": "Rezervujte Ventarix™ za akciovú cenu",
    "si": "Rezervirajte Ventarix™ po akcijski ceni",
    "hr": "Rezervirajte Ventarix™ po promotivnoj cijeni",
    "pt": "Reserve o Ventarix™ ao preço promocional",
    "cz": "Rezervujte Ventarix™ za akční cenu",
    "lv": "Rezervējiet Ventarix™ par akcijas cenu",
}

VERIFIED = {
    "pl": "Zweryfikowany zakup",
    "hu": "Ellenőrzött vásárlás",
    "sk": "Overený nákup",
    "si": "Preverjen nakup",
    "hr": "Provjerena kupnja",
    "pt": "Compra verificada",
    "cz": "Ověřený nákup",
    "lv": "Verificēts pirkums",
}

REVIEW_LBL = {
    "pl": "Recenzja",
    "hu": "Értékelés",
    "sk": "Recenzia",
    "si": "Mnenje",
    "hr": "Recenzija",
    "pt": "Avaliação",
    "cz": "Recenze",
    "lv": "Atsauksme",
}


def load_ro():
    spec = importlib.util.spec_from_file_location("ventarix_ro", DIR / "ro.py")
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


def translate_batch(texts: list[str], target: str) -> dict[str, str]:
    tr = MyMemoryTranslator(source="ro-RO", target=target)
    out: dict[str, str] = {}
    chunk = 40
    for i in range(0, len(texts), chunk):
        batch = texts[i : i + chunk]
        try:
            res = tr.translate_batch(batch)
            for src, dst in zip(batch, res, strict=True):
                out[src] = dst or src
        except Exception:
            for src in batch:
                try:
                    out[src] = tr.translate(src) or src
                except Exception:
                    out[src] = src
    return out


def fix_reviews(base: dict, code: str, tr_it: MyMemoryTranslator) -> None:
    lbl = REVIEW_LBL[code]
    ver = VERIFIED[code]
    base["rev1_h"] = f"{lbl} — Giulia"
    base["rev2_h"] = f"{lbl} — Marco"
    base["rev3_h"] = f"{lbl} — Anna"
    base["rev1_a"] = f"Giulia Ricci — {ver}"
    base["rev2_a"] = f"Marco Rossi — {ver}"
    base["rev3_a"] = f"Anna Moretti — {ver}"
    for key, it_text in IT_REVIEWS.items():
        try:
            base[key] = tr_it.translate(it_text) or it_text
        except Exception:
            base[key] = it_text


def write_lang(code: str, target: str, ro_mod, cache: dict) -> None:
    strings: set[str] = set()
    collect_strings(ro_mod._BASE, strings)
    collect_strings(ro_mod.TY, strings)
    ordered = sorted(strings, key=len)
    if code not in cache:
        print(f"translate {code}...", flush=True)
        cache[code] = translate_batch(ordered, target)
    table = cache[code]
    base = deep_map(ro_mod._BASE, table)
    ty = {k: table.get(v, v) for k, v in ro_mod.TY.items()}
    tr_it = MyMemoryTranslator(source="it-IT", target=target)
    fix_reviews(base, code, tr_it)
    base["order_h2"] = ORDER_H2[code]
    tpl = ro_mod._BASE.get("kit_promo_accent_tpl", "")
    if tpl in table:
        base["kit_promo_accent_tpl"] = table[tpl]
    (DIR / f"{code}.py").write_text(HEADER.format(base=base, ty=ty), encoding="utf-8")
    print("wrote", code, flush=True)


def main() -> None:
    ro_mod = load_ro()
    cache_path = DIR / "_ro_batch_cache.json"
    cache = json.loads(cache_path.read_text(encoding="utf-8")) if cache_path.exists() else {}
    only = sys.argv[1:] or list(LANGS.keys())
    for code in only:
        if code in LANGS:
            write_lang(code, LANGS[code], ro_mod, cache)
    cache_path.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()
