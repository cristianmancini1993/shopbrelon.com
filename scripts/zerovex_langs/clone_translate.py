#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Write localized zerovex_langs/*.py modules (except es)."""
from __future__ import annotations

import importlib.util
from pathlib import Path

DIR = Path(__file__).resolve().parent

_spec = importlib.util.spec_from_file_location("zerovex_es", DIR / "es.py")
_es_mod = importlib.util.module_from_spec(_spec)
assert _spec.loader is not None
_spec.loader.exec_module(_es_mod)
_es_base = _es_mod._BASE
_es_ty = _es_mod.TY

MODULE_HEADER = '''# -*- coding: utf-8 -*-
from __future__ import annotations

from zerovex_langs._shared import merge

CASH_FAQ = {cash!r}

_BASE = {base!r}

TY = {ty!r}


def build(campaign: dict) -> dict:
    return merge(_BASE, campaign, CASH_FAQ)
'''


def write_lang(code: str, base: dict, ty: dict, cash: str) -> None:
    text = MODULE_HEADER.format(cash=cash, base=base, ty=ty)
    (DIR / f"{code}.py").write_text(text, encoding="utf-8")
    print("wrote", code, len(text))


def main() -> None:
    from zerovex_langs import data  # type: ignore

    for code in ("pt", "de", "pl", "hu", "sk", "cz", "lv"):
        entry = data.LOCALES[code]
        base = {**_es_base, **entry["base"]}
        ty = {**_es_ty, **entry.get("ty", {})}
        write_lang(code, base, ty, entry["cash"])


if __name__ == "__main__":
    main()
