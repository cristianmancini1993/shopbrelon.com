#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate ARCTRON™ welder landings per offer id (arctron-{offer_id})."""
from __future__ import annotations

import html as html_lib
import importlib.util
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

GEOS = {
    "2699": {"geo": "ro", "lang": "ro", "tr": "ro", "price": 597, "currency": "RON", "cpa": 21},
    "2700": {"geo": "hu", "lang": "hu", "tr": "hu", "price": 39999, "currency": "HUF", "cpa": 20},
    "2703": {"geo": "cz", "lang": "cs", "tr": "cs", "price": 2699, "currency": "CZK", "cpa": 20},
    "2704": {"geo": "pl", "lang": "pl", "tr": "pl", "price": 499, "currency": "PLN", "cpa": 20},
    "2705": {"geo": "hr", "lang": "hr", "tr": "hr", "price": 119, "currency": "EUR", "cpa": 20},
    "2706": {"geo": "sk", "lang": "sk", "tr": "sk", "price": 99, "currency": "EUR", "cpa": 19},
    "2707": {"geo": "si", "lang": "sl", "tr": "sl", "price": 99, "currency": "EUR", "cpa": 19},
    "4193": {"geo": "de", "lang": "de", "tr": "de", "price": 119, "currency": "EUR", "cpa": 20},
}

FORM_ENDPOINT = "https://hook.eu2.make.com/5jm1wr067prhbwd892h9foji65o67us5"

INDEX_TMPL = """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<title>Redirect…</title>
<script>
(function () {{
  var path = '/{geo}/{slug}/landing.html?offer_id={offer_id}';
  window.location.replace(path + (window.location.search ? window.location.search : ''));
}})();
</script>
<meta http-equiv="refresh" content="0;url=/{geo}/{slug}/landing.html?offer_id={offer_id}">
<link rel="canonical" href="https://shopbrelon.com/{geo}/{slug}/landing.html?offer_id={offer_id}">
</head>
<body>
<p><a href="/{geo}/{slug}/landing.html?offer_id={offer_id}">ARCTRON™</a></p>
</body>
</html>
"""


def load_i18n():
    path = Path(__file__).with_name("_arctron_i18n.py")
    spec = importlib.util.spec_from_file_location("_arctron_i18n", path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def slug_for(offer_id: str) -> str:
    return f"arctron-{offer_id}"


def was_price(now: float) -> float:
    return now * 2


def fmt_price(amount: float, currency: str) -> str:
    if currency == "CZK":
        whole = int(round(amount))
        s = f"{whole:,}".replace(",", " ")
        return f"{s} Kč"
    if currency == "HUF":
        whole = int(round(amount))
        s = f"{whole:,}".replace(",", " ")
        return f"{s} Ft"
    if currency == "PLN":
        return f"{int(round(amount))} zł"
    if currency == "RON":
        return f"{int(round(amount))} lei"
    if abs(amount - round(amount)) < 0.001:
        return f"{int(round(amount))} €"
    return f"{amount:.2f}".replace(".", ",") + " €"


def price_js_val(price: float, currency: str) -> str:
    if currency == "EUR":
        return str(int(price)) if price == int(price) else f"{price:.2f}"
    return str(int(round(price)))


def apply_replacements(text: str, mapping: dict[str, str]) -> str:
    for src, dst in sorted(mapping.items(), key=lambda x: -len(x[0])):
        text = text.replace(src, dst)
    return text


def load_forms():
    path = Path(__file__).with_name("arctron_network_forms.py")
    spec = importlib.util.spec_from_file_location("arctron_network_forms", path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def swap_network_form(html: str, offer_id: str, geo: str, slug: str, forms_mod) -> str:
    if offer_id not in forms_mod.FORMS:
        return html
    q = f"?offer_id={offer_id}"
    new_form = forms_mod.render_form(offer_id, geo, slug, q)
    html = re.sub(
        r'<form class="cod-form order-form"[^>]*>.*?</form>',
        new_form,
        html,
        count=1,
        flags=re.DOTALL,
    )
    html = html.replace('<script src="/assets/js/form-handler.js" defer></script>\n', "")
    return html


def patch_landing(base: str, offer_id: str, cfg: dict, t: dict) -> str:
    geo = cfg["geo"]
    slug = slug_for(offer_id)
    q = f"?offer_id={offer_id}"
    now = fmt_price(cfg["price"], cfg["currency"])
    was = fmt_price(was_price(cfg["price"]), cfg["currency"])
    price_js = price_js_val(cfg["price"], cfg["currency"])
    landing_url = f"https://shopbrelon.com/{geo}/{slug}/landing.html{q}"

    html = base
    html = html.replace('lang="it"', f'lang="{cfg["lang"]}"', 1)
    html = html.replace("GEO: 'it'", f"GEO: '{geo}'")
    html = html.replace("PRODUCT_SLUG: 'arctron'", f"PRODUCT_SLUG: '{slug}'")
    html = html.replace("CURRENCY: 'EUR'", f"CURRENCY: '{cfg['currency']}'")
    html = html.replace("PRICE: 299", f"PRICE: {price_js}")
    html = html.replace("OFFER_NAME: 'Arctron IT'", f"OFFER_NAME: 'Arctron {offer_id}'")
    html = html.replace("LP_ID: 'it-arctron-v1'", f"LP_ID: '{geo}-{offer_id}'")
    if "OFFER_ID:" not in html:
        html = html.replace(
            f"LP_ID: '{geo}-{offer_id}',",
            f"LP_ID: '{geo}-{offer_id}',\n  OFFER_ID: '{offer_id}',",
        )

    html = html.replace("https://shopbrelon.com/it/arctron/landing.html", landing_url)
    html = html.replace("/it/arctron/", f"/{geo}/{slug}/")
    html = html.replace('href="/it/', f'href="/{geo}/')
    html = re.sub(
        r'<link rel="alternate" hreflang="it" href="[^"]+">',
        f'<link rel="alternate" hreflang="{cfg["lang"]}" href="{landing_url}">',
        html,
        count=1,
    )

    html = re.sub(r'<span class="was">[^<]*</span>', f'<span class="was">{was}</span>', html)
    html = re.sub(r'<span class="now">[^<]*</span>', f'<span class="now">{now}</span>', html)

    closing_cta = t.get("closing_cta_tpl", "").format(price=now)
    if closing_cta:
        html = re.sub(
            r"SÌ, BLOCCO ARCTRON™ A [^—]+— ORDINA ORA →",
            closing_cta,
            html,
        )

    html = apply_replacements(html, t.get("replacements", {}))
    return html


def patch_thank_you(base: str, offer_id: str, cfg: dict, t: dict) -> str:
    geo = cfg["geo"]
    slug = slug_for(offer_id)
    price_js = price_js_val(cfg["price"], cfg["currency"])
    cpa = cfg["cpa"]

    html = base
    html = html.replace('lang="it"', f'lang="{cfg["lang"]}"', 1)
    html = html.replace("GEO: 'it'", f"GEO: '{geo}'")
    html = html.replace("PRODUCT_SLUG: 'arctron'", f"PRODUCT_SLUG: '{slug}'")
    html = html.replace("CURRENCY: 'EUR'", f"CURRENCY: '{cfg['currency']}'")
    html = html.replace("PRICE: 299", f"PRICE: {price_js}")
    html = re.sub(r"trackPurchase\(\d+[^)]*\)", f"trackPurchase({price_js}, '{cfg['currency']}')", html)
    html = html.replace("/it/arctron/", f"/{geo}/{slug}/")
    html = html.replace('href="/it/', f'href="/{geo}/')
    html = apply_replacements(html, t.get("ty_replacements", {}))
    html = re.sub(r"'value':\s*[0-9.]+", f"'value': {cpa}", html, count=1)
    return html


def update_sitemap(offer_ids: list[str]) -> None:
    path = ROOT / "sitemap.xml"
    if not path.exists():
        return
    text = path.read_text(encoding="utf-8")
    entries = []
    for oid in offer_ids:
        cfg = GEOS[oid]
        geo = cfg["geo"]
        slug = slug_for(oid)
        loc = f"https://shopbrelon.com/{geo}/{slug}/landing.html?offer_id={oid}"
        if loc in text:
            continue
        entries.append(
            f'  <url><loc>{loc}</loc><lastmod>2026-10-09</lastmod>'
            f"<changefreq>weekly</changefreq><priority>0.95</priority></url>"
        )
    if entries:
        text = text.replace("</urlset>", "\n".join(entries) + "\n</urlset>")
        path.write_text(text, encoding="utf-8")


def main() -> list[tuple[str, str, str]]:
    i18n = load_i18n()
    forms_mod = load_forms()
    landing_base = (ROOT / "it/arctron/landing.html").read_text(encoding="utf-8")
    ty_base = (ROOT / "it/arctron/thank-you.html").read_text(encoding="utf-8")
    links: list[tuple[str, str, str]] = []

    for offer_id, cfg in GEOS.items():
        t = i18n.TRANSLATIONS[cfg["tr"]]
        geo = cfg["geo"]
        slug = slug_for(offer_id)
        out = ROOT / geo / slug
        out.mkdir(parents=True, exist_ok=True)
        landing_html = patch_landing(landing_base, offer_id, cfg, t)
        landing_html = swap_network_form(landing_html, offer_id, geo, slug, forms_mod)
        (out / "landing.html").write_text(landing_html, encoding="utf-8")
        (out / "thank-you.html").write_text(patch_thank_you(ty_base, offer_id, cfg, t), encoding="utf-8")
        (out / "index.html").write_text(
            INDEX_TMPL.format(lang=cfg["lang"], geo=geo, slug=slug, offer_id=offer_id),
            encoding="utf-8",
        )
        lp = f"https://shopbrelon.com/{geo}/{slug}/landing.html?offer_id={offer_id}"
        ty = f"https://shopbrelon.com/{geo}/{slug}/thank-you.html?offer_id={offer_id}"
        links.append((offer_id, lp, ty))
        print(f"OK {geo}/{slug} #{offer_id}")

    update_sitemap(list(GEOS.keys()))
    return links


if __name__ == "__main__":
    main()
