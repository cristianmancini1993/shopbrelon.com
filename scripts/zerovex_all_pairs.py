# -*- coding: utf-8 -*-
"""Localized Zerovex™ copy — landing kwargs and thank-you replacements per geo."""

from __future__ import annotations

from zerovex_i18n import fmt_now
from zerovex_locale_data import FOOTER_LABELS

from zerovex_langs import cz, de, es, hu, lv, pl, pt, sk

_BUILDERS = {
    "es": es.build,
    "pt": pt.build,
    "de": de.build,
    "pl": pl.build,
    "hu": hu.build,
    "sk": sk.build,
    "cz": cz.build,
    "lv": lv.build,
}

_TY = {
    "es": es.TY,
    "pt": pt.TY,
    "de": de.TY,
    "pl": pl.TY,
    "hu": hu.TY,
    "sk": sk.TY,
    "cz": cz.TY,
    "lv": lv.TY,
}


def _footer_key(geo: str) -> str:
    return "cs" if geo == "cz" else geo


def locale_strings(geo: str, campaign: dict) -> dict:
    L = _BUILDERS[geo](campaign)
    L["nav_labels"] = FOOTER_LABELS[_footer_key(geo)]
    return L


def ty_strings(geo: str) -> dict[str, str]:
    return dict(_TY[geo])
