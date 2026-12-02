# -*- coding: utf-8 -*-
"""Native Ventarix VX packs — keyed like ventarix_lang_packs_builder VX['ro']."""
from __future__ import annotations

import copy
import importlib.util
import sys
from pathlib import Path

_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(_DIR.parent))
_spec = importlib.util.spec_from_file_location(
    "pop", _DIR / "populate_vx_json.py"
)
_pop = importlib.util.module_from_spec(_spec)
assert _spec.loader is not None
_spec.loader.exec_module(_pop)

_IT = _pop.IT
_REV = _pop.REVIEW_LBL
_VER = _pop.VERIFIED
_ORDER = _pop.ORDER_H2


def _map(it_pack: dict, table: dict[str, str]) -> dict:
    def walk(obj):
        if isinstance(obj, str):
            return table.get(obj, obj)
        if isinstance(obj, dict):
            return {k: walk(v) for k, v in obj.items()}
        if isinstance(obj, list):
            return [walk(x) for x in obj]
        if isinstance(obj, tuple):
            return tuple(walk(x) for x in obj)
        return obj

    return walk(it_pack)


from ventarix_langs.vx_tr_pl import _TR_PL as _TR_PL  # noqa: E402

def _finish(pack: dict, code: str) -> dict:
    lbl = _REV[code]
    ver = _VER[code]
    heat = {
        "pl": "ogrzewanie",
        "hu": "fűtés",
        "sk": "kúrenie",
        "si": "ogrevanje",
        "hr": "grijanje",
        "pt": "aquecimento",
        "cz": "vytápění",
        "lv": "apkure",
    }[code]
    pack["rev1_h"] = f"{lbl} — Giulia"
    pack["rev2_h"] = f"{lbl} — Marco"
    pack["rev3_h"] = f"{lbl} — Anna"
    pack["rev1_a"] = f"Giulia Ricci — {ver}"
    pack["rev2_a"] = f"Marco Rossi — {ver}"
    pack["rev3_a"] = f"Anna Moretti — {ver}"
    pack["rev1_alt"] = f"{lbl} Ventarix™ — {heat}"
    pack["rev2_alt"] = f"{lbl} Ventarix™ — Marco"
    pack["rev3_alt"] = f"{lbl} Ventarix™ — Anna"
    pack["order_h2"] = _ORDER[code]
    return pack


_PACK_PL = _finish(_map(copy.deepcopy(_IT), _TR_PL), "pl")

from ventarix_langs.vx_tr_hu import TR_HU
from ventarix_langs.vx_tr_pt import TR_PT
from ventarix_langs.vx_tr_cz import TR_CZ
from ventarix_langs.vx_tr_sk import TR_SK
from ventarix_langs.vx_tr_hr import TR_HR
from ventarix_langs.vx_tr_si import TR_SI
from ventarix_langs.vx_tr_lv import TR_LV

PACKS = {
    "pl": _PACK_PL,
    "hu": _finish(_map(copy.deepcopy(_IT), TR_HU), "hu"),
    "sk": _finish(_map(copy.deepcopy(_IT), TR_SK), "sk"),
    "si": _finish(_map(copy.deepcopy(_IT), TR_SI), "si"),
    "hr": _finish(_map(copy.deepcopy(_IT), TR_HR), "hr"),
    "pt": _finish(_map(copy.deepcopy(_IT), TR_PT), "pt"),
    "cz": _finish(_map(copy.deepcopy(_IT), TR_CZ), "cz"),
    "lv": _finish(_map(copy.deepcopy(_IT), TR_LV), "lv"),
}
