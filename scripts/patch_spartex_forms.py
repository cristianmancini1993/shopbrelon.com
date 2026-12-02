#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Patch Spartex GEO landings — Adricenetwork forms (localized UI)."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

UID = "019e5073-c6e8-761d-ba43-d95167a20c29"
WEBHOOK = "https://hook.eu2.make.com/osi5tcv2nm0pdbu63f9wtnq7npef5s51"
ACTION = "https://offers.adricenetwork.com/forms/html/"

NETWORK = [
    {
        "geo": "si",
        "slug": "spartex-166",
        "offer": "2707",
        "lp": "2740",
        "key": "7921ace7de6d62e740b12b6f96b19be404d0f7a3",
    },
    {
        "geo": "ro",
        "slug": "spartex-167",
        "offer": "2699",
        "lp": "2732",
        "key": "aae61f4566b102d93d686e147212e499f4ea3759",
    },
    {
        "geo": "pl",
        "slug": "spartex-168",
        "offer": "2704",
        "lp": "2737",
        "key": "1f489629dbec4d08e9b416617959c4264831cc48",
    },
    {
        "geo": "hu",
        "slug": "spartex-169",
        "offer": "2702",
        "lp": "2735",
        "key": "bf0e8411b4fbe125ff55977b71d2adf71da8a1e7",
    },
    {
        "geo": "cz",
        "slug": "spartex-170",
        "offer": "2703",
        "lp": "2736",
        "key": "2eb5fe96d9841cca9ceb4030a9fee8d7c40b8807",
    },
    {
        "geo": "sk",
        "slug": "spartex-171",
        "offer": "2706",
        "lp": "2739",
        "key": "24371c405e1a0f022fa71072756277bb82b1e0ef",
    },
]


def render_form(net: dict, L: dict, name_ph: str, phone_ph: str, addr_ph: str) -> str:
    ty = f"https://shopbrelon.com/{net['geo']}/{net['slug']}/thank-you.html"
    return f"""      <form class="tm-order-form order-form cod-form" action="{ACTION}" method="post">
        <div class="cod-form__field">
          <label class="cod-form__label" for="name">{L['label_name']}</label>
          <input id="name" class="cod-form__input" type="text" name="name" autocomplete="name" placeholder="{name_ph}" required>
          <span class="cod-form__error">{L['err_name']}</span>
        </div>
        <div class="cod-form__field">
          <label class="cod-form__label" for="tel">{L['label_phone']}</label>
          <input id="tel" class="cod-form__input" type="tel" name="tel" autocomplete="tel" placeholder="{phone_ph}" required>
          <span class="cod-form__error">{L['err_phone']}</span>
        </div>
        <div class="cod-form__field">
          <label class="cod-form__label" for="street-address">{L['label_address']}</label>
          <input id="street-address" class="cod-form__input" type="text" name="street-address" autocomplete="street-address" placeholder="{addr_ph}" required>
          <span class="cod-form__error">{L['err_address']}</span>
        </div>
        <input name="uid" type="hidden" value="{UID}">
        <input name="offer" type="hidden" value="{net['offer']}">
        <input name="lp" type="hidden" value="{net['lp']}">
        <input name="thankyoupage" type="hidden" value="{ty}">
        <input name="webhook" type="hidden" value="{WEBHOOK}">
        <input name="_key" type="hidden" value="{net['key']}">
        <div class="order-form__submit">
          <button name="submit" type="submit" class="cta-btn">{L['cta_submit']}</button>
        </div>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>"""


def patch(path: Path, form_html: str, offer: str) -> None:
    html = path.read_text(encoding="utf-8")
    html = re.sub(
        r"FORM_ENDPOINT: '[^']*'",
        f"FORM_ENDPOINT: '{ACTION}'",
        html,
        count=1,
    )
    html = re.sub(
        r"DEFAULT_OFFER_ID: '[^']*'",
        f"DEFAULT_OFFER_ID: '{offer}'",
        html,
        count=1,
    )
    html, n = re.subn(
        r"      <form class=\"tm-order-form.*?</form>",
        form_html,
        html,
        count=1,
        flags=re.S,
    )
    if n != 1:
        raise RuntimeError(f"form replace failed ({n}) in {path}")
    path.write_text(html, encoding="utf-8")


def main() -> None:
    from spartex_all_pairs import locale_strings
    from spartex_i18n import CAMPAIGNS, PHONE_PLACEHOLDER, _ADDRESS_PLACEHOLDER, _NAME_PLACEHOLDER

    by_geo = {c["geo"]: c for c in CAMPAIGNS}

    for net in NETWORK:
        geo = net["geo"]
        c = by_geo[geo]
        L = locale_strings(geo, c)
        form = render_form(
            net,
            L,
            _NAME_PLACEHOLDER[geo],
            PHONE_PLACEHOLDER[geo],
            _ADDRESS_PLACEHOLDER[geo],
        )
        p = ROOT / geo / net["slug"] / "landing.html"
        patch(p, form, net["offer"])
        print("OK", p.relative_to(ROOT))


if __name__ == "__main__":
    main()