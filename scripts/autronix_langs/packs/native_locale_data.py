# -*- coding: utf-8 -*-
"""Hand-written Autronix copy per geo — imported by build_native_packs.py."""
from __future__ import annotations

from autronix_langs.packs.locale_data import (
    cz as loc_cz,
    de as loc_de,
    es as loc_es,
    lv as loc_lv,
    pl as loc_pl,
    pt as loc_pt,
    si as loc_si,
    sk as loc_sk,
)

_MOD = {
    "si": loc_si,
    "cz": loc_cz,
    "es": loc_es,
    "pt": loc_pt,
    "pl": loc_pl,
    "de": loc_de,
    "sk": loc_sk,
    "lv": loc_lv,
}


def bundle(geo: str) -> tuple[list[str], list[tuple[str, str]], dict]:
    m = _MOD[geo]
    return m.VALS, m.FAQ, m.TY_KW