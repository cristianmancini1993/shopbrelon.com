#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Synthesize thermoris lang packs: native Thermoris copy + limited Ventarix chrome."""
from __future__ import annotations

import importlib
import sys
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from thermoris_langs.pack_defs._mk import faq_pairs  # noqa: E402
from thermoris_langs.pack_defs.build_text_tables import CS, SK  # noqa: E402
from thermoris_langs.pack_defs.lt_el_tables import EL, LT  # noqa: E402
from thermoris_langs.pack_defs.south_eu_tables import HR, HU, LV, SI  # noqa: E402
from thermoris_langs.pack_defs.text_data import _RO  # noqa: E402
from thermoris_langs.pack_defs.western_tables import DE, ES, PL, PT  # noqa: E402
from thermoris_langs.materialize import GEOS, MODULE  # noqa: E402

VX_GEO = {"cs": "cz", "sl": "si", "el": "gr"}

# Ventarix fields allowed to overlay (UI chrome only — never product copy)
VENTARIX_UI_KEYS = frozenset(
    {
        "submitting",
        "cookie_text",
        "cookie_accept",
        "cookie_learn",
        "topbar",
        "rating",
        "feat2_h",
        "feat2_p",
        "feat3_h",
        "feat3_p",
        "feat4_h",
        "feat4_p",
        "countdown_label",
        "cd_h",
        "cd_m",
        "cd_s",
        "stock_left",
        "stock_right",
        "live_html",
        "live_js",
        "order_h2",
        "order_sub",
        "label_name",
        "label_phone",
        "label_address",
        "form_note_hero",
        "form_note_order",
        "compare_label",
        "compare_th_old",
        "footer_blurb",
        "footer_ai",
        "footer_info_h",
        "footer_contact_h",
        "footer_rights",
    }
)


def _brand_swap(val: str) -> str:
    for old, new in (
        ("Ventarix™", "Thermoris™"),
        ("VENTARIX™", "THERMORIS™"),
        ("Ventarix", "Thermoris"),
        ("VENTARIX", "THERMORIS"),
        ("Ceralina™", "Thermoris™"),
        ("Ceralina", "Thermoris"),
        ("Emberis™", "Thermoris™"),
        ("Emberis", "Thermoris"),
    ):
        val = val.replace(old, new)
    return val


def _merge_ventarix_ui(base: dict[str, str], geo: str, lang: str) -> None:
    vx_geo = VX_GEO.get(lang, geo)
    try:
        vx = importlib.import_module(f"ventarix_langs.{vx_geo}")
    except ModuleNotFoundError:
        return
    v = vx._BASE
    for k in VENTARIX_UI_KEYS:
        val = v.get(k)
        if isinstance(val, str):
            base[k] = _brand_swap(val)


def _landing_for_geo(geo: str, lang: str) -> dict[str, str]:
    presets: dict[str, dict[str, str]] = {
        "ro": deepcopy(_RO),
        "cs": deepcopy(CS),
        "sk": deepcopy(SK),
        "lt": deepcopy(LT),
        "el": deepcopy(EL),
        "de": deepcopy(DE),
        "es": deepcopy(ES),
        "pl": deepcopy(PL),
        "pt": deepcopy(PT),
        "hr": deepcopy(HR),
        "hu": deepcopy(HU),
        "sl": deepcopy(SI),
        "lv": deepcopy(LV),
    }
    landing = deepcopy(presets.get(lang, CS))
    _merge_ventarix_ui(landing, geo, lang)
    return landing


if __name__ == "__main__":
    from thermoris_langs.pack_defs._factory import _desc, _import_ty
    from thermoris_langs.pack_defs._mk import compare_rows, kit_items
    from thermoris_locale_data import DESC_COUNTRY

    out_dir = Path(__file__).resolve().parent
    for geo, lang in GEOS:
        landing = _landing_for_geo(geo, lang)
        landing["description"] = _desc(DESC_COUNTRY[geo], lang)
        landing["compare_rows"] = compare_rows(lang)
        landing["kit_items"] = kit_items(lang)
        landing["faq_pairs"] = faq_pairs(lang)
        ty = _import_ty(lang)
        (out_dir / f"{geo}.py").write_text(MODULE.format(landing=landing, ty=ty), encoding="utf-8")
        print("wrote", geo)
