# -*- coding: utf-8 -*-
"""Localized Thermoris™ copy — landing and thank-you per geo."""

from __future__ import annotations

from thermoris_locale_data import FOOTER_LABELS

from thermoris_langs import cz, de, es, gr, hr, hu, lt, lv, pl, pt, ro, si, sk

_BUILDERS = {
    "ro": ro.build,
    "cz": cz.build,
    "si": si.build,
    "sk": sk.build,
    "pl": pl.build,
    "pt": pt.build,
    "gr": gr.build,
    "hr": hr.build,
    "es": es.build,
    "de": de.build,
    "hu": hu.build,
    "lt": lt.build,
    "lv": lv.build,
}

_TY = {
    "ro": ro.TY,
    "cz": cz.TY,
    "si": si.TY,
    "sk": sk.TY,
    "pl": pl.TY,
    "pt": pt.TY,
    "gr": gr.TY,
    "hr": hr.TY,
    "es": es.TY,
    "de": de.TY,
    "hu": hu.TY,
    "lt": lt.TY,
    "lv": lv.TY,
}


def _footer_key(geo: str) -> str:
    if geo == "cz":
        return "cs"
    if geo == "si":
        return "sl"
    if geo == "gr":
        return "el"
    return geo


def locale_strings(geo: str, campaign: dict) -> dict:
    L = _BUILDERS[geo](campaign)
    L["nav_labels"] = FOOTER_LABELS[_footer_key(geo)]
    return L


def ty_strings(geo: str) -> dict[str, str]:
    return dict(_TY[geo])
