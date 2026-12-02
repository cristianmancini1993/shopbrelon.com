# -*- coding: utf-8 -*-
"""Localized Spartex™ copy — landing and thank-you per geo."""

from __future__ import annotations

from ventarix_locale_data import FOOTER_LABELS

from spartex_langs import cz, hu, pl, ro, si, sk

_BUILDERS = {
    "si": si.build,
    "ro": ro.build,
    "pl": pl.build,
    "hu": hu.build,
    "cz": cz.build,
    "sk": sk.build,
}

_TY = {
    "si": si.TY,
    "ro": ro.TY,
    "pl": pl.TY,
    "hu": hu.TY,
    "cz": cz.TY,
    "sk": sk.TY,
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