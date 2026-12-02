# -*- coding: utf-8 -*-
from __future__ import annotations

import re

from autronix_faq_it import FAQ_PAIRS_IT
from autronix_i18n import fmt_now, fmt_was


def with_prices(base: dict, campaign: dict) -> dict:
    d = dict(base)
    now = fmt_now(campaign["price"], campaign["currency"])
    was = fmt_was(campaign["price"], campaign["currency"])
    d["order_h2"] = d["order_h2_tpl"].format(now=now)
    d["meta_desc"] = d["meta_desc_tpl"].format(now=now)
    d["og_desc"] = d["og_desc_tpl"].format(now=now)
    d["faq_pairs_it"] = FAQ_PAIRS_IT
    return d