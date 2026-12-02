# -*- coding: utf-8 -*-
from __future__ import annotations

from zerovex_i18n import fmt_now


def with_cash_faq(faqs: list[tuple[str, str]], campaign: dict, cash_tpl: str) -> list[tuple[str, str]]:
    out = list(faqs)
    q, _ = out[6]
    price = fmt_now(campaign["price"], campaign["currency"]).replace(" ", "")
    out[6] = (q, cash_tpl.format(price=price))
    return out


def merge(base: dict, campaign: dict, cash_tpl: str) -> dict:
    d = dict(base)
    d["faqs"] = with_cash_faq(d["faqs"], campaign, cash_tpl)
    return d
