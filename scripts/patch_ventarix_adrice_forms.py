#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Replace Ventarix forms with styled 3-field Adrice forms (IT layout)."""
from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from ventarix_all_pairs import _BUILDERS  # noqa: E402
from ventarix_i18n import CAMPAIGNS, PHONE_PLACEHOLDER, _ADDRESS_PLACEHOLDER, _NAME_PLACEHOLDER  # noqa: E402
from ventarix_network_forms import ACTION, FORMS, SCRIPT, UID, WEBHOOK  # noqa: E402

FORM_RE = re.compile(r"<form\b[^>]*>.*?</form>", re.DOTALL | re.IGNORECASE)


def _campaign(geo: str) -> dict:
    for c in CAMPAIGNS:
        if c["geo"] == geo:
            return c
    raise KeyError(geo)


def styled_form(geo: str) -> str:
    c = _campaign(geo)
    offer_id = str(c["offer_id"])
    slug = f"ventarix-{offer_id}"
    creds = FORMS[offer_id]
    L = _BUILDERS[geo](c)
    ty = f"https://shopbrelon.com/{geo}/{slug}/thank-you.html?offer_id={offer_id}"
    name_ph = _NAME_PLACEHOLDER[geo]
    tel_ph = PHONE_PLACEHOLDER[geo]
    addr_ph = _ADDRESS_PLACEHOLDER[geo]

    return f"""      <form class="tm-order-form order-form" action="{ACTION}" method="post">
        <div class="field">
          <label for="name">{L["label_name"]}</label>
          <input id="name" type="text" name="name" autocomplete="name" placeholder="{name_ph}" required>
        </div>
        <div class="field">
          <label for="tel">{L["label_phone"]}</label>
          <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="{tel_ph}" required>
        </div>
        <div class="field">
          <label for="street-address">{L["label_address"]}</label>
          <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="{addr_ph}" required>
        </div>
        <input name="uid" type="hidden" value="{UID}">
        <input name="offer" type="hidden" value="{offer_id}">
        <input name="lp" type="hidden" value="{creds["lp"]}">
        <input name="thankyoupage" type="hidden" value="{ty}">
        <input name="webhook" type="hidden" value="{WEBHOOK}">
        <input name="_key" type="hidden" value="{creds["key"]}">
        <button name="submit" type="submit" class="cta-btn">{L["cta"]}</button>
        <p class="form-note">{L["form_note_order"]}</p>
        <script src="{SCRIPT}" async></script>
      </form>"""


PATHS = [f'{c["geo"]}/ventarix-{c["offer_id"]}' for c in CAMPAIGNS]


def main() -> None:
    for rel in PATHS:
        geo = rel.split("/")[0]
        path = ROOT / rel / "landing.html"
        html = path.read_text(encoding="utf-8")
        new_form = styled_form(geo)
        if not FORM_RE.search(html):
            raise SystemExit(f"No form in {path}")
        html = FORM_RE.sub(new_form, html, count=1)
        html = re.sub(r'\n\s*<p class="form-note">.*?</p>\s*(?=\n\s*</div>\s*\n\s*</div>\s*\n</section>)', "\n", html, count=1)
        path.write_text(html, encoding="utf-8")
        print("patched", rel)


if __name__ == "__main__":
    main()
