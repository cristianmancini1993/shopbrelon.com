# -*- coding: utf-8 -*-
"""Localized Autronix™ copy — landing and thank-you per geo."""

from __future__ import annotations

from autronix_locale_data import FOOTER_LABELS

from autronix_langs import cz, de, es, hu, lv, pl, pt, si, sk

_BUILDERS = {
    "hu": hu.build,
    "si": si.build,
    "cz": cz.build,
    "es": es.build,
    "pt": pt.build,
    "pl": pl.build,
    "de": de.build,
    "sk": sk.build,
    "lv": lv.build,
}

_TY = {
    "hu": hu.TY,
    "si": si.TY,
    "cz": cz.TY,
    "es": es.TY,
    "pt": pt.TY,
    "pl": pl.TY,
    "de": de.TY,
    "sk": sk.TY,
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