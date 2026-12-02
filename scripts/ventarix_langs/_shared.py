# -*- coding: utf-8 -*-
from __future__ import annotations

import re

from ventarix_i18n import fmt_now, fmt_was


def with_prices(base: dict, campaign: dict) -> dict:
    d = dict(base)
    now = fmt_now(campaign["price"], campaign["currency"])
    was = fmt_was(campaign["price"], campaign["currency"])
    tpl = d.get("kit_promo_accent_tpl", "")
    tpl = re.sub(r"\{[^}]*now[^}]*\}", "{now}", tpl, flags=re.I)
    tpl = re.sub(r"\{[^}]*was[^}]*\}", "{was}", tpl, flags=re.I)
    if "{now}" not in tpl or "{was}" not in tpl:
        tpl = "50% — {now} / {was}"
    d["kit_promo_accent"] = tpl.format(now=now, was=was)
    return d
