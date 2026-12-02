#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Patch Autronix GEO landings — Adricenetwork + Italian-style cod-form UI."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

UID = "019e5073-c6e8-761d-ba43-d95167a20c29"
WEBHOOK = "https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"
ACTION = "https://offers.adricenetwork.com/forms/html/"

NETWORK = [
    {"geo": "lv", "slug": "autronix-3696", "offer": "3696", "lp": "3736", "key": "86dbe1d48ae55b2a2f961d08eac42a8d1e5cb84b"},
    {"geo": "sk", "slug": "autronix-3695", "offer": "3695", "lp": "3735", "key": "c102191557f80679d6d41ce965633882406a9980"},
    {"geo": "de", "slug": "autronix-3694", "offer": "3694", "lp": "3734", "key": "6005278a28bd639259e75feea9d45c0526fcf1fc"},
    {"geo": "pl", "slug": "autronix-3569", "offer": "3569", "lp": "3606", "key": "224c91b7d8986ea540ac6db154b74239f487210b"},
    {"geo": "pt", "slug": "autronix-3567", "offer": "3567", "lp": "3604", "key": "dcf33507d794d9aa5575a21f585a7488d0fd15ed"},
    {"geo": "es", "slug": "autronix-3566", "offer": "3566", "lp": "3603", "key": "bd14bcebfd6427a6f68bb8b04008e384ac123710"},
    {"geo": "cz", "slug": "autronix-3283", "offer": "3283", "lp": "3318", "key": "c20ae4d1742f2625898dfef0e4115b0788dc12da"},
    {"geo": "si", "slug": "autronix-2765", "offer": "2765", "lp": "2798", "key": "5043484754e502aefe967be1701f7c7fdec6b1bc"},
    {"geo": "hu", "slug": "autronix-1919", "offer": "1919", "lp": "1939", "key": "316decce4f1d5e13c9c8fbada040882e736e6fad"},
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


def patch(path: Path, form_html: str) -> None:
    html = path.read_text(encoding="utf-8")
    html = re.sub(
        r"FORM_ENDPOINT: '[^']*'",
        f"FORM_ENDPOINT: '{ACTION}'",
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
    from autronix_all_pairs import locale_strings
    from autronix_i18n import (
        CAMPAIGNS,
        PHONE_PLACEHOLDER,
        _ADDRESS_PLACEHOLDER,
        _NAME_PLACEHOLDER,
    )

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
        patch(p, form)
        print("OK", p.relative_to(ROOT))


if __name__ == "__main__":
    main()