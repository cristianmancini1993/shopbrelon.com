#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Patch Soltherm GEO landings — Adricenetwork + Orbimix-style 3-field cod-form UI."""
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
    {"geo": "ro", "slug": "soltherm-1298", "offer": "1298", "lp": "1317", "key": "0edd4dadc0e938b7a0d54ffad124a3a2c42d596e"},
    {"geo": "es", "slug": "soltherm-3061", "offer": "3061", "lp": "3095", "key": "a364e60708ae65cd9399694c587dbf0d35f92627"},
    {"geo": "de", "slug": "soltherm-3063", "offer": "3063", "lp": "3097", "key": "b200ae42808261f4984d6826a8c86d4b59ea369c"},
    {"geo": "pl", "slug": "soltherm-3065", "offer": "3065", "lp": "3099", "key": "4dd56a1fbff5e5e596425a8ae4d053f946c280b3"},
    {"geo": "hu", "slug": "soltherm-3066", "offer": "3066", "lp": "3100", "key": "0c73347af6de8842b1c72233d1d1bd94d21c329b"},
    {"geo": "sk", "slug": "soltherm-3292", "offer": "3292", "lp": "3327", "key": "221f69d8a33ccd477f31b6a9bd3a31772d74e348"},
    {"geo": "si", "slug": "soltherm-3293", "offer": "3293", "lp": "3328", "key": "8f28f273d873e02e45850bb1173e2ab74b132588"},
    {"geo": "hr", "slug": "soltherm-3294", "offer": "3294", "lp": "3329", "key": "0f61db5394154c55d5f31b942b2555e99779f0f2"},
    {"geo": "pt", "slug": "soltherm-3344", "offer": "3344", "lp": "3380", "key": "31781d90c71a580f828c74cf2cd6246a91be450f"},
    {"geo": "cz", "slug": "soltherm-3354", "offer": "3354", "lp": "3390", "key": "3ac52a724603ea395a4d6100336c8c857e9ce8e0"},
    {"geo": "it", "slug": "soltherm-alt", "offer": "3957", "lp": "3997", "key": "32870e65bf7037ddb0d60fed1ed25bb5b7d9f0eb"},
    {"geo": "lv", "slug": "soltherm-4243", "offer": "4243", "lp": "4283", "key": "eaca5ad477ebf9b8e4372946abb91d96d8c3ece2"},
]

IT_FORM = {
    "label_name": "Nome e Cognome*",
    "label_phone": "Numero di Telefono*",
    "label_address": "Indirizzo di consegna*",
    "err_name": "Inserisci nome e cognome (almeno 3 caratteri)",
    "err_phone": "Inserisci un numero di telefono valido",
    "err_address": "Inserisci un indirizzo di consegna completo",
    "cta_submit": "ORDINA ADESSO",
}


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
    from soltherm_all_pairs import locale_strings
    from soltherm_i18n import CAMPAIGNS, PHONE_PLACEHOLDER, _ADDRESS_PLACEHOLDER, _NAME_PLACEHOLDER

    by_geo = {c["geo"]: c for c in CAMPAIGNS}

    for net in NETWORK:
        geo = net["geo"]
        if geo == "it":
            L = IT_FORM
            name_ph = _NAME_PLACEHOLDER["it"]
            phone_ph = PHONE_PLACEHOLDER["it"]
            addr_ph = _ADDRESS_PLACEHOLDER["it"]
        else:
            c = by_geo[geo]
            L = locale_strings(geo, c)
            name_ph = _NAME_PLACEHOLDER[geo]
            phone_ph = PHONE_PLACEHOLDER[geo]
            addr_ph = _ADDRESS_PLACEHOLDER[geo]

        form = render_form(net, L, name_ph, phone_ph, addr_ph)
        p = ROOT / geo / net["slug"] / "landing.html"
        patch(p, form)
        print("OK", p.relative_to(ROOT))


if __name__ == "__main__":
    main()