# -*- coding: utf-8 -*-
from __future__ import annotations

from . import loc_cz, loc_de, loc_es, loc_lv, loc_pl, loc_pt, loc_si, loc_sk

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


def for_geo(geo: str) -> tuple[dict, list[tuple[str, str]], dict[str, str]]:
    m = _MOD[geo]
    return m.LANDING, m.FAQ, m.TY