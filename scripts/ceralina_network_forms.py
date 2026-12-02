# -*- coding: utf-8 -*-
"""Adrice Network form credentials for Ceralina™ campaign offers."""
from __future__ import annotations

UID = "019e5073-c6e8-761d-ba43-d95167a20c29"
WEBHOOK = "https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"
ACTION = "https://offers.adricenetwork.com/forms/html/"
TMFP = "https://offers.adricenetwork.com/forms/tmfp/"
SCRIPT = "https://offers.adricenetwork.com/forms/html/js-v2/"

FORMS: dict[str, dict[str, str]] = {
    "1382": {"key": "aab11b604b11f9a63326ef720a343faf8379f1d0", "lp": "1408"},
    "1386": {"key": "26b745a752498f1eb8f1b87c639715722633f150", "lp": "1405"},
    "1387": {"key": "fadc87bb4635acdaa36735fc5cb5caa6be79e0d3", "lp": "1406"},
    "1476": {"key": "82b9c6c61cca643cc0c6752551c53bfb28d1fcc6", "lp": "1496"},
    "1873": {"key": "660c843a93f8359fd93141b1028ad7304eada45b", "lp": "1893"},
    "1874": {"key": "9b94fbcf57cfb5fdcb347a5b427ffde75ebf4445", "lp": "1894"},
    "1875": {"key": "0b7242b770ae0fc2c41fe4adf63f235573e21eab", "lp": "1895"},
    "1876": {"key": "14d400d7bc2de6ece39a829ee5728f5412d6c830", "lp": "1896"},
    "3176": {"key": "9d80bdd377a3af59acd1eb99ae42fac69abc6b51", "lp": "3210"},
    "3177": {"key": "69ceb6d4cc523b832f70038d95b7bfb268c87da8", "lp": "3211"},
    "3178": {"key": "faf9d2da116ca8d65c1a34a5078e4e89d6fd690e", "lp": "3212"},
    "4095": {"key": "d4cbfde7e7c09d5be530621cb551792a38e3dce4", "lp": "4135"},
}


def lp_for(offer_id: str | int) -> str:
    oid = str(offer_id)
    creds = FORMS.get(oid)
    if creds and creds.get("lp"):
        return creds["lp"]
    return str(int(offer_id) + 33)


def render_form(
    offer_id: str,
    geo: str,
    slug: str,
    labels: dict[str, str],
    cta: str,
) -> str:
    """Legacy generator — prefer scripts/patch_ceralina_forms.py for exact network HTML."""
    oid = str(offer_id)
    creds = FORMS.get(oid, {"key": "", "lp": lp_for(oid)})
    key = creds.get("key", "")
    lp = creds.get("lp", lp_for(oid))
    ty = f"https://shopbrelon.com/{geo}/{slug}/thank-you.html"
    return f"""      <form class="tm-order-form" action="{ACTION}" method="post">
        <label for="name">{labels['label_name']}</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="{labels['ph_name']}" required><br>
        <label for="tel">{labels['label_tel']}</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="{labels['ph_tel']}" required><br>
        <label for="street-address">{labels['label_addr']}</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="{labels['ph_addr']}" required><br>
        <input name="uid" type="hidden" value="{UID}">
        <input name="offer" type="hidden" value="{oid}">
        <input name="lp" type="hidden" value="{lp}">
        <input name="thankyoupage" type="hidden" value="{ty}">
        <input name="webhook" type="hidden" value="{WEBHOOK}">
        <input name="_key" type="hidden" value="{key}">
        <div style="margin-top: 10px; text-align: center">
            <button name="submit" type="submit" class="cta-btn">{cta}</button>
        </div>
        <script src="{SCRIPT}" async></script>
      </form>"""


def missing_keys() -> list[str]:
    out = []
    for oid, creds in FORMS.items():
        if not creds.get("key"):
            out.append(oid)
    return out
