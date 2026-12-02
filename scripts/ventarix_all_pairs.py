# -*- coding: utf-8 -*-
"""Localized Ventarix™ copy — landing and thank-you per geo."""

from __future__ import annotations

from ventarix_locale_data import FOOTER_LABELS

from ventarix_langs import cz, de, es, hr, hu, lv, pl, pt, ro, si, sk

_BUILDERS = {
    "ro": ro.build,
    "es": es.build,
    "de": de.build,
    "pl": pl.build,
    "hu": hu.build,
    "sk": sk.build,
    "si": si.build,
    "hr": hr.build,
    "pt": pt.build,
    "cz": cz.build,
    "lv": lv.build,
}

_TY = {
    "ro": ro.TY,
    "es": es.TY,
    "de": de.TY,
    "pl": pl.TY,
    "hu": hu.TY,
    "sk": sk.TY,
    "si": si.TY,
    "hr": hr.TY,
    "pt": pt.TY,
    "cz": cz.TY,
    "lv": lv.TY,
}


def _footer_key(geo: str) -> str:
    if geo == "cz":
        return "cs"
    if geo == "si":
        return "sl"
    return geo


def locale_strings(geo: str, campaign: dict) -> dict:
    L = _BUILDERS[geo](campaign)
    L["nav_labels"] = FOOTER_LABELS[_footer_key(geo)]
    return L


def ty_strings(geo: str) -> dict[str, str]:
    return dict(_TY[geo])
