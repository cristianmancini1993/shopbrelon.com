#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate Zerovex™ campaign landings from it/zerovex Italian template."""
from __future__ import annotations

import importlib.util
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
BACKUP = ROOT / "it" / "zerovex" / ".backup"


def load_i18n():
    path = Path(__file__).with_name("zerovex_i18n.py")
    spec = importlib.util.spec_from_file_location("zerovex_i18n", path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def render_index(i18n, geo: str, offer_id: str) -> str:
    c = i18n._campaign(geo)
    slug = f"zerovex-{offer_id}"
    path = f"/{geo}/{slug}/landing.html?offer_id={offer_id}"
    lang = c["lang"]
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<title>Redirect…</title>
<script>
(function () {{
  var path = '{path}';
  var q = window.location.search;
  if (q && q.indexOf('offer_id=') === -1) {{
    window.location.replace(path + (q.charAt(0) === '?' ? '&' + q.slice(1) : q));
  }} else if (q) {{
    window.location.replace(path.split('?')[0] + q);
  }} else {{
    window.location.replace(path);
  }}
}})();
</script>
<meta http-equiv="refresh" content="0;url={path}">
<link rel="canonical" href="{i18n.DOMAIN}{path}">
</head>
<body>
<p><a href="{path}">Zerovex™</a></p>
</body>
</html>
"""


def adapt_landing(html: str, i18n, geo: str) -> str:
    c = i18n._campaign(geo)
    offer_id = str(c["offer_id"])
    slug = f"zerovex-{offer_id}"
    lang = c["lang"]
    q = f"?offer_id={offer_id}"
    now = i18n.fmt_now(c["price"], c["currency"])
    was = i18n.fmt_was(c["price"], c["currency"])
    price_js = c["price"]
    if isinstance(price_js, float) and price_js == int(price_js):
        price_js = int(price_js)

    html = html.replace('<html lang="it"', f'<html lang="{lang}"', 1)
    html = html.replace("/it/zerovex/", f"/{geo}/{slug}/")
    html = html.replace(
        "https://shopbrelon.com/it/zerovex/landing.html",
        f"{i18n.DOMAIN}/{geo}/{slug}/landing.html{q}",
    )

    html = re.sub(r"GEO: 'it'", f"GEO: '{geo}'", html, count=1)
    html = re.sub(r"PRODUCT_SLUG: 'zerovex'", f"PRODUCT_SLUG: '{slug}'", html, count=1)
    html = re.sub(r"CURRENCY: 'EUR'", f"CURRENCY: '{c['currency']}'", html, count=1)
    html = re.sub(r"PRICE: 79\.00", f"PRICE: {price_js}", html, count=1)
    html = re.sub(r"OFFER_NAME: 'Zerovex IT'", f"OFFER_NAME: 'Zerovex {offer_id}'", html, count=1)
    html = re.sub(
        r"LP_ID: 'it-zerovex'",
        f"LP_ID: '{geo}-{slug}',\n  OFFER_ID: '{offer_id}'",
        html,
        count=1,
    )

    for old, new in i18n.get_landing_replacements(geo):
        html = html.replace(old, new)

    html = html.replace('href="/it/', f'href="/{geo}/')

    html = re.sub(r'<span class="was">[^<]*</span>', f'<span class="was">{was}</span>', html)
    html = re.sub(r'<span class="now">[^<]*</span>', f'<span class="now">{now}</span>', html)
    return html


def adapt_thank_you(html: str, i18n, geo: str) -> str:
    c = i18n._campaign(geo)
    offer_id = str(c["offer_id"])
    slug = f"zerovex-{offer_id}"
    lang = c["lang"]
    price_js = c["price"]
    if isinstance(price_js, float) and price_js == int(price_js):
        price_js = int(price_js)

    html = html.replace('<html lang="it"', f'<html lang="{lang}"', 1)
    html = html.replace('PRODUCT_SLUG: \'zerovex\'', f"PRODUCT_SLUG: '{slug}'", 1)
    html = re.sub(r"GEO: 'it'", f"GEO: '{geo}'", html, count=1)
    html = re.sub(r"CURRENCY: 'EUR'", f"CURRENCY: '{c['currency']}'", html, count=1)
    html = re.sub(r"PRICE: 79", f"PRICE: {price_js}", html, count=1)
    html = re.sub(
        r"trackPurchase\(79, 'EUR'\)",
        f"trackPurchase({price_js}, '{c['currency']}')",
        html,
        count=1,
    )
    for old, new in i18n.get_ty_replacements(geo):
        html = html.replace(old, new)

    html = html.replace('href="/it/', f'href="/{geo}/')

    cash = i18n.fmt_now(c["price"], c["currency"]).replace(" ", "")
    html = html.replace("<strong>79€</strong>", f"<strong>{cash}</strong>")
    return html


def ensure_backup() -> None:
    BACKUP.mkdir(parents=True, exist_ok=True)
    for name in ("landing.html", "thank-you.html"):
        src = ROOT / "it" / "zerovex" / name
        dst = BACKUP / name
        if src.exists() and (not dst.exists() or src.stat().st_mtime > dst.stat().st_mtime):
            shutil.copy2(src, dst)


def main() -> list[tuple[str, str, str, str, str]]:
    ensure_backup()
    i18n = load_i18n()
    it_landing = (ROOT / "it" / "zerovex" / "landing.html").read_text(encoding="utf-8")
    it_ty = (ROOT / "it" / "zerovex" / "thank-you.html").read_text(encoding="utf-8")
    rows: list[tuple[str, str, str, str, str]] = []

    for c in i18n.CAMPAIGNS:
        geo = c["geo"]
        offer_id = str(c["offer_id"])
        slug = f"zerovex-{offer_id}"
        out = ROOT / geo / slug
        out.mkdir(parents=True, exist_ok=True)

        landing = adapt_landing(it_landing, i18n, geo)
        (out / "landing.html").write_text(landing, encoding="utf-8")
        (out / "thank-you.html").write_text(adapt_thank_you(it_ty, i18n, geo), encoding="utf-8")
        (out / "index.html").write_text(render_index(i18n, geo, offer_id), encoding="utf-8")

        price = i18n.fmt_now(c["price"], c["currency"])
        lp = f"{i18n.DOMAIN}/{geo}/{slug}/landing.html?offer_id={offer_id}"
        ty = f"{i18n.DOMAIN}/{geo}/{slug}/thank-you.html?offer_id={offer_id}"
        rows.append((geo.upper(), offer_id, price, lp, ty))
        print(f"OK {geo}/{slug} — {price}")

    return rows


if __name__ == "__main__":
    for r in main():
        print("LINK", *r)
