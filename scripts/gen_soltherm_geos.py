#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate Soltherm™ campaign landings from it/soltherm-alt Italian template."""
from __future__ import annotations

import importlib.util
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BACKUP = ROOT / "it" / "soltherm-alt" / ".backup"


def load_i18n():
    path = Path(__file__).with_name("soltherm_i18n.py")
    spec = importlib.util.spec_from_file_location("soltherm_i18n", path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def render_index(i18n, geo: str, offer_id: str, lang: str, slug: str) -> str:
    path = f"/{geo}/{slug}/landing.html?offer_id={offer_id}"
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
<p><a href="{path}">Soltherm™</a></p>
</body>
</html>
"""


def adapt_landing(html: str, i18n, geo: str, L: dict | None, campaign: dict) -> str:
    offer_id = str(campaign["offer_id"])
    slug = i18n.slug_for(campaign)
    lang = campaign["lang"]
    q = f"?offer_id={offer_id}"
    price_js = campaign["price"]
    if isinstance(price_js, float) and price_js == int(price_js):
        price_js = int(price_js)
    now = i18n.fmt_now(campaign["price"], campaign["currency"])
    was = i18n.fmt_was(campaign["price"], campaign["currency"])

    html = html.replace('<html lang="it"', f'<html lang="{lang}"', 1)
    html = html.replace("/it/soltherm-alt/", f"/{geo}/{slug}/")
    page_url = f"{i18n.DOMAIN}/{geo}/{slug}/landing.html{q}"
    html = re.sub(
        r'<link rel="canonical" href="[^"]*">',
        f'<link rel="canonical" href="{page_url}">',
        html,
        count=1,
    )
    html = re.sub(
        r'<meta property="og:url" content="[^"]*">',
        f'<meta property="og:url" content="{page_url}">',
        html,
        count=1,
    )

    html = re.sub(r"GEO: 'it'", f"GEO: '{geo}'", html, count=1)
    html = re.sub(r"PRODUCT_SLUG: 'soltherm-alt'", f"PRODUCT_SLUG: '{slug}'", html, count=1)
    html = re.sub(r"CURRENCY: 'EUR'", f"CURRENCY: '{campaign['currency']}'", html, count=1)
    html = re.sub(r"PRICE: 119\.99", f"PRICE: {price_js}", html, count=1)
    html = re.sub(
        r"OFFER_NAME: '[^']*'",
        f"OFFER_NAME: 'Soltherm {offer_id}'",
        html,
        count=1,
    )
    html = re.sub(r"LP_ID: 'it-soltherm-alt'", f"LP_ID: '{geo}-{slug}'", html, count=1)
    html = re.sub(
        r"DEFAULT_OFFER_ID: '[^']+'",
        f"DEFAULT_OFFER_ID: '{offer_id}'",
        html,
        count=1,
    )
    html = re.sub(
        r'(<input name="offer" type="hidden" value=")[^"]+(")',
        rf"\g<1>{offer_id}\g<2>",
        html,
        count=1,
    )

    if L is not None:
        html = html.replace(
            "SUBMITTING_LABEL: 'Invio ordine in corso...'",
            f"SUBMITTING_LABEL: '{L['submitting']}'",
            1,
        )
        html = html.replace(
            "COOKIE_TEXT: 'Utilizziamo cookie tecnici e di terze parti per migliorare la tua esperienza e per finalità di analisi.'",
            f"COOKIE_TEXT: '{L['cookie_text']}'",
            1,
        )
        html = html.replace("COOKIE_ACCEPT: 'Accetta'", f"COOKIE_ACCEPT: '{L['cookie_accept']}'", 1)
        html = html.replace("COOKIE_LEARN: 'Scopri di più'", f"COOKIE_LEARN: '{L['cookie_learn']}'", 1)

        for old, new in i18n.get_landing_replacements(geo, L):
            html = html.replace(old, new)

    html = re.sub(r'<span class="was">[^<]*</span>', f'<span class="was">{was}</span>', html)
    html = re.sub(r'<span class="now">[^<]*</span>', f'<span class="now">{now}</span>', html)
    return html


def adapt_thank_you(html: str, i18n, geo: str, ty: dict[str, str] | None, campaign: dict) -> str:
    slug = i18n.slug_for(campaign)
    lang = campaign["lang"]
    offer_id = str(campaign["offer_id"])
    price_js = campaign["price"]
    if isinstance(price_js, float) and price_js == int(price_js):
        price_js = int(price_js)

    html = html.replace('<html lang="it"', f'<html lang="{lang}"', 1)
    html = re.sub(r"GEO: 'it'", f"GEO: '{geo}'", html, count=1)
    html = re.sub(r"PRODUCT_SLUG: 'soltherm-alt'", f"PRODUCT_SLUG: '{slug}'", html, count=1)
    html = re.sub(r"CURRENCY: 'EUR'", f"CURRENCY: '{campaign['currency']}'", html, count=1)
    html = re.sub(r"PRICE: 119\.99", f"PRICE: {price_js}", html, count=1)
    html = re.sub(
        r"trackPurchase\(119\.99, 'EUR'\)",
        f"trackPurchase({price_js}, '{campaign['currency']}')",
        html,
        count=1,
    )
    if ty is not None:
        for old, new in i18n.get_ty_replacements(geo, ty):
            html = html.replace(old, new)
    return html


def ensure_backup() -> None:
    BACKUP.mkdir(parents=True, exist_ok=True)
    for name in ("landing.html", "thank-you.html"):
        src = ROOT / "it" / "soltherm-alt" / name
        dst = BACKUP / name
        if src.exists() and (not dst.exists() or src.stat().st_mtime > dst.stat().st_mtime):
            shutil.copy2(src, dst)


def main() -> tuple[list[str], list[str]]:
    ensure_backup()
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    i18n = load_i18n()
    from soltherm_all_pairs import locale_strings, ty_strings

    backup_landing = BACKUP / "landing.html"
    backup_ty = BACKUP / "thank-you.html"
    it_landing_path = backup_landing if backup_landing.exists() else ROOT / "it" / "soltherm-alt" / "landing.html"
    it_ty_path = backup_ty if backup_ty.exists() else ROOT / "it" / "soltherm-alt" / "thank-you.html"
    it_landing = it_landing_path.read_text(encoding="utf-8")
    it_ty = it_ty_path.read_text(encoding="utf-8")
    created: list[str] = []
    warnings: list[str] = []

    for c in i18n.CAMPAIGNS:
        geo = c["geo"]
        offer_id = str(c["offer_id"])
        slug = i18n.slug_for(c)
        out = ROOT / geo / slug
        out.mkdir(parents=True, exist_ok=True)

        L = None if geo == "it" else locale_strings(geo, c)
        ty = None if geo == "it" else ty_strings(geo)

        landing = adapt_landing(it_landing, i18n, geo, L, c)
        ty_html = adapt_thank_you(it_ty, i18n, geo, ty, c)

        (out / "landing.html").write_text(landing, encoding="utf-8")
        (out / "thank-you.html").write_text(ty_html, encoding="utf-8")
        (out / "index.html").write_text(render_index(i18n, geo, offer_id, c["lang"], slug), encoding="utf-8")

        for name in ("landing.html", "thank-you.html", "index.html"):
            created.append(str(out / name).replace("\\", "/"))
        price = i18n.fmt_now(c["price"], c["currency"])
        print(f"OK {geo}/{slug} — {price}")

        if geo != "it":
            leftover = []
            markers = ["Solo Oggi", "Completa il tuo ordine", "Domande frequenti", "Nessun anticipo", "ORDINA ORA"]
            for m in markers:
                if m in landing:
                    leftover.append(m)
            if leftover:
                warnings.append(f"{geo}: possible untranslated Italian fragments: {', '.join(leftover)}")

    return created, warnings


if __name__ == "__main__":
    paths, warns = main()
    print("CREATED", len(paths))
    for p in paths:
        print(p)
    if warns:
        print("WARNINGS")
        for w in warns:
            print(w)