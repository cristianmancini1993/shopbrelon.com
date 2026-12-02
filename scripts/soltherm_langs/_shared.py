# -*- coding: utf-8 -*-
from __future__ import annotations

from soltherm_faq_it import FAQ_PAIRS_IT
from soltherm_i18n import fmt_now, fmt_was

_TPL_KEYS = (
    "title_tpl",
    "meta_desc_tpl",
    "order_h2_tpl",
    "cta_section_tpl",
    "form_note_section_tpl",
    "kit_cta_tpl",
    "kit_li9_tpl",
    "faq_a1_tpl",
    "faq_a2_tpl",
)


def with_prices(base: dict, campaign: dict) -> dict:
    d = dict(base)
    now = fmt_now(campaign["price"], campaign["currency"])
    for key in _TPL_KEYS:
        tpl = d.get(key)
        if tpl and "{now}" in tpl:
            out_key = key.replace("_tpl", "")
            d[out_key] = tpl.format(now=now)
    d["faq_pairs_it"] = FAQ_PAIRS_IT
    return d