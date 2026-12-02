# -*- coding: utf-8 -*-
from __future__ import annotations

from autronix_langs.packs.build_native_packs import KEYS
from autronix_langs.packs.locale_data.vals import (
    cz as v_cz,
    de as v_de,
    es as v_es,
    lv as v_lv,
    pl as v_pl,
    pt as v_pt,
    si as v_si,
    sk as v_sk,
)

_SRC = {
    "si": v_si.VALS,
    "cz": v_cz.VALS,
    "es": v_es.VALS,
    "pt": v_pt.VALS,
    "pl": v_pl.VALS,
    "de": v_de.VALS,
    "sk": v_sk.VALS,
    "lv": v_lv.VALS,
}

T: dict[str, dict[str, str]] = {geo: dict(zip(KEYS, vals)) for geo, vals in _SRC.items()}