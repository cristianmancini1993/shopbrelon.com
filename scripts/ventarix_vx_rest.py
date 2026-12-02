# -*- coding: utf-8 -*-
"""Optional VX resolver from materialized ventarix_langs modules."""
from __future__ import annotations

import importlib


def vx_for(lang: str) -> dict:
    mod_name = {"cz": "cz", "si": "si"}.get(lang, lang)
    mod = importlib.import_module(f"ventarix_langs.{mod_name}")
    base = dict(mod._BASE)
    for k in ("submitting", "cookie_text", "cookie_accept", "cookie_learn"):
        base.pop(k, None)
    return base
