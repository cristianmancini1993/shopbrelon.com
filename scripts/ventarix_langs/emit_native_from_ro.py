#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Emit ventarix lang modules from ro.py (quality template) via MyMemory."""
from __future__ import annotations

import importlib.util
import sys
import time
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


def tr_get(tr: MyMemoryTranslator, cache: dict[str, str], text: str) -> str:
    if text in cache:
        return cache[text]
    for attempt in range(6):
        try:
            out = tr.translate(text) or text
            cache[text] = out
            return out
        except Exception:
            time.sleep(min(8, 1.5 * (attempt + 1)))
    cache[text] = text
    return text


def translate_tree(obj, tr, cache):
    if isinstance(obj, str):
        return tr_get(tr, cache, obj)
    if isinstance(obj, dict):
        return {k: translate_tree(v, tr, cache) for k, v in obj.items()}
    if isinstance(obj, list):
        return [translate_tree(x, tr, cache) for x in obj]
    if isinstance(obj, tuple):
        return tuple(translate_tree(x, tr, cache) for x in obj)
    return obj


def fix_reviews(base: dict, code: str, tr_it, cache_it) -> None:
    lbl = REVIEW_LBL[code]
    ver = VERIFIED[code]
    base["rev1_h"] = f"{lbl} — Giulia"
    base["rev2_h"] = f"{lbl} — Marco"
    base["rev3_h"] = f"{lbl} — Anna"
    base["rev1_a"] = f"Giulia Ricci — {ver}"
    base["rev2_a"] = f"Marco Rossi — {ver}"
    base["rev3_a"] = f"Anna Moretti — {ver}"
    for key, it_text in IT_REVIEWS.items():
        base[key] = tr_get(tr_it, cache_it, it_text)


def write_lang(code: str, target: str, ro_mod) -> None:
    print(f"=== {code} ===", flush=True)
    tr = MyMemoryTranslator(source="ro-RO", target=target)
    cache: dict[str, str] = {}
    base = translate_tree(ro_mod._BASE, tr, cache)
    ty = {k: tr_get(tr, cache, v) for k, v in ro_mod.TY.items()}
    tr_it = MyMemoryTranslator(source="it-IT", target=target)
    cache_it: dict[str, str] = {}
    fix_reviews(base, code, tr_it, cache_it)
    base["order_h2"] = ORDER_H2[code]
    tpl = ro_mod._BASE.get("kit_promo_accent_tpl", "")
    if tpl in cache:
        base["kit_promo_accent_tpl"] = cache[tpl]
    (DIR / f"{code}.py").write_text(
        HEADER.format(base=base, ty=ty), encoding="utf-8"
    )
    print(f"wrote {code} ({len(cache)} strings)", flush=True)


def main() -> None:
    ro_mod = load_ro()
    only = sys.argv[1:] or list(LANGS.keys())
    for code in only:
        if code in LANGS:
            write_lang(code, LANGS[code], ro_mod)


if __name__ == "__main__":
    main()
