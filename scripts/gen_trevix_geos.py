#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate Trevix campaign landings + thank-you pages from Konadevices Woodrix sources."""
from __future__ import annotations

import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOMAIN = "https://shopbrelon.com"
FORM_ENDPOINT = "https://hook.eu2.make.com/5jm1wr067prhbwd892h9foji65o67us5"

CAMPAIGNS = [
    ("de", "33", 79, "EUR", "79 €", "de/woodrix-33"),
    ("lt", "752", 89, "EUR", "89 €", "lt/woodrix-1427"),
    ("es", "1013", 69, "EUR", "69 €", "es/woodrix-1013"),
    ("pt", "1014", 79, "EUR", "79 €", "pt/woodrix-1425"),
    ("pl", "1797", 329, "PLN", "329 zł", "pl/woodrix-1429"),
    ("cz", "1945", 1799, "CZK", "1 799 Kč", "cz/woodrix-1945"),
    ("ro", "3225", 397, "RON", "397 lei", "ro/woodrix-3225"),
    ("sk", "3228", 79, "EUR", "79 €", "sk/woodrix-3228"),
    ("si", "3229", 79, "EUR", "79 €", "si/woodrix-3229"),
    ("hr", "3230", 79, "EUR", "79 €", "hr/woodrix-3230"),
    ("hu", "3232", 29999, "HUF", "29 999 Ft", "hu/woodrix-3232"),
    ("lv", "3518", 79, "EUR", "79 €", "lv/woodrix-3518"),
]

LANG = {
    "de": "de",
    "lt": "lt",
    "es": "es",
    "pt": "pt",
    "pl": "pl",
    "cz": "cs",
    "ro": "ro",
    "sk": "sk",
    "si": "sl",
    "hr": "hr",
    "hu": "hu",
    "lv": "lv",
}

GIFT_STRIP = {
    "de": "🔋 Zwei 48-V-Batterien 8000 mAh · 📏 Bis zu 5 Meter Höhe",
    "lt": "🔋 Dvi 48 V 8000 mAh baterijos · 📏 Iki 5 metrų aukščio",
    "es": "🔋 Dos baterías de 48 V 8000 mAh · 📏 Altura de hasta 5 metros",
    "pt": "🔋 Duas baterias de 48 V 8000 mAh · 📏 Altura até 5 metros",
    "pl": "🔋 Dwie baterie 48 V 8000 mAh · 📏 Wysięg do 5 metrów",
    "cz": "🔋 Dvě baterie 48 V 8000 mAh · 📏 Výška až 5 metrů",
    "ro": "🔋 Două baterii 48 V 8000 mAh · 📏 Înălțime până la 5 metri",
    "sk": "🔋 Dve batérie 48 V 8000 mAh · 📏 Výška až 5 metrov",
    "si": "🔋 Dve bateriji 48 V 8000 mAh · 📏 Višina do 5 metrov",
    "hr": "🔋 Dvije baterije 48 V 8000 mAh · 📏 Visina do 5 metara",
    "hu": "🔋 Két 48 V 8000 mAh akkumulátor · 📏 Akár 5 méteres magasság",
    "lv": "🔋 Divas 48 V 8000 mAh baterijas · 📏 Augstums līdz 5 metriem",
}


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "shopbrelon-gen/1.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read().decode("utf-8", "replace")


def adapt_html(html: str, geo: str, offer_id: str, price_num: float, currency: str, price_display: str) -> str:
    slug = f"trevix-{offer_id}"
    q = f"?offer_id={offer_id}"

    html = html.replace("konadevices.com", "shopbrelon.com")
    html = html.replace("Woodrix™", "Trevix™")
    html = html.replace("Woodrix", "Trevix")
    html = html.replace("WOODRIX", "TREVIX")
    html = html.replace("woodrix", "trevix")
    html = html.replace("AW-18341242157", "AW-18369062499")
    html = html.replace("Netmart LLC", "The Media Scalers LTD")
    html = html.replace("info@konadevices.com", "info@shopbrelon.com")
    html = html.replace("United States", "Cyprus")
    html = html.replace("County of Sussex Agiou Andreou, 3, Pallouriotissa", "Agiou Andreou, 3, Pallouriotissa")

    html = re.sub(r"woodrix-\d+", slug, html)
    html = re.sub(r"trevix-\d+", slug, html)

    # Canonical / og URLs with offer_id
    html = re.sub(
        rf"(https://shopbrelon\.com/{geo}/{slug}/landing\.html)(\?offer_id=\d+)?",
        rf"https://shopbrelon.com/{geo}/{slug}/landing.html{q}",
        html,
    )
    html = re.sub(
        rf'content="https://shopbrelon\.com/{geo}/{slug}/landing\.html(?:\?offer_id=\d+)?"',
        f'content="https://shopbrelon.com/{geo}/{slug}/landing.html{q}"',
        html,
    )

    if f"offer_id={offer_id}" not in html.split("</head>")[0]:
        html = html.replace(
            f"/{geo}/{slug}/landing.html",
            f"/{geo}/{slug}/landing.html{q}",
        )

    # SITE_CONFIG
    html = re.sub(r"GEO:\s*'[^']*'", f"GEO: '{geo}'", html, count=1)
    html = re.sub(r"PRODUCT_SLUG:\s*'[^']*'", f"PRODUCT_SLUG: '{slug}'", html, count=1)
    html = re.sub(r"CURRENCY:\s*'[^']*'", f"CURRENCY: '{currency}'", html, count=1)
    html = re.sub(r"PRICE:\s*[\d.]+", f"PRICE: {price_num}", html, count=1)
    html = re.sub(r"OFFER_NAME:\s*'[^']*'", f"OFFER_NAME: 'Trevix {offer_id}'", html, count=1)
    html = re.sub(r"LP_ID:\s*'[^']*'", f"LP_ID: '{geo}-trevix-{offer_id}'", html, count=1)
    if "OFFER_ID:" not in html:
        html = html.replace(
            f"LP_ID: '{geo}-trevix-{offer_id}',",
            f"LP_ID: '{geo}-trevix-{offer_id}',\n  OFFER_ID: '{offer_id}',",
        )
    else:
        html = re.sub(r"OFFER_ID:\s*'[^']*'", f"OFFER_ID: '{offer_id}'", html, count=1)

    if "FORM_ENDPOINT:" in html:
        html = re.sub(
            r"FORM_ENDPOINT:\s*'[^']*'",
            f"FORM_ENDPOINT: '{FORM_ENDPOINT}'",
            html,
            count=1,
        )
    else:
        html = html.replace(
            f"OFFER_ID: '{offer_id}',",
            f"OFFER_ID: '{offer_id}',\n  FORM_ENDPOINT: '{FORM_ENDPOINT}',",
        )

    html = re.sub(r'<span class="now">[^<]*</span>', f'<span class="now">{price_display}</span>', html)

    if geo in GIFT_STRIP:
        html = re.sub(
            r'<span class="gift-strip">[^<]*</span>',
            f'<span class="gift-strip">{GIFT_STRIP[geo]}</span>',
            html,
            count=1,
        )

    lang = LANG.get(geo, geo)
    html = re.sub(r'<html lang="[^"]*"', f'<html lang="{lang}"', html, count=1)

    # Footer policy paths
    html = html.replace('href="/it/', f'href="/{geo}/')

    # Remove duplicate offer_id query on thank-you links if any
    html = re.sub(r"(\?offer_id=\d+)\?offer_id=\d+", r"\1", html)

    return html


def render_index(geo: str, offer_id: str) -> str:
    slug = f"trevix-{offer_id}"
    path = f"/{geo}/{slug}/landing.html?offer_id={offer_id}"
    return f"""<!DOCTYPE html>
<html lang="{LANG.get(geo, geo)}">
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
<link rel="canonical" href="{DOMAIN}{path}">
</head>
<body>
<p><a href="{path}">Trevix™</a></p>
</body>
</html>
"""


def adapt_thank_you(html: str, geo: str, offer_id: str, price_num: float, currency: str) -> str:
    slug = f"trevix-{offer_id}"
    html = adapt_html(html, geo, offer_id, price_num, currency, str(int(price_num) if price_num == int(price_num) else price_num))
    html = html.replace("Woodrix™", "Trevix™").replace("woodrix", "trevix")
    html = re.sub(r"PRODUCT_SLUG:\s*'[^']*'", f"PRODUCT_SLUG: '{slug}'", html)
    html = re.sub(r"PRICE:\s*[\d.]+", f"PRICE: {price_num}", html)
    html = re.sub(
        r"trackPurchase\([^)]+\)",
        f"trackPurchase({price_num}, '{currency}')",
        html,
    )
    html = re.sub(r'<html lang="[^"]*"', f'<html lang="{LANG.get(geo, geo)}"', html, count=1)
    return html


def main() -> list[tuple[str, str, str, str]]:
    links: list[tuple[str, str, str, str]] = []
    for geo, offer_id, price_num, currency, price_display, kona_path in CAMPAIGNS:
        slug = f"trevix-{offer_id}"
        out_dir = ROOT / geo / slug
        out_dir.mkdir(parents=True, exist_ok=True)

        landing_src = fetch(f"https://konadevices.com/{kona_path}/landing.html")
        landing = adapt_html(landing_src, geo, offer_id, price_num, currency, price_display)
        (out_dir / "landing.html").write_text(landing, encoding="utf-8")

        try:
            ty_src = fetch(f"https://konadevices.com/{kona_path}/thank-you.html")
            ty = adapt_thank_you(ty_src, geo, offer_id, price_num, currency)
        except Exception:
            ty = (ROOT / "it" / "dustro" / "thank-you.html").read_text(encoding="utf-8")
            ty = adapt_thank_you(ty, geo, offer_id, price_num, currency)

        (out_dir / "thank-you.html").write_text(ty, encoding="utf-8")
        (out_dir / "index.html").write_text(render_index(geo, offer_id), encoding="utf-8")

        lp = f"{DOMAIN}/{geo}/{slug}/landing.html?offer_id={offer_id}"
        ty_url = f"{DOMAIN}/{geo}/{slug}/thank-you.html?offer_id={offer_id}"
        links.append((geo.upper(), offer_id, lp, ty_url))
        print(f"OK {geo}/{slug}")

    return links


if __name__ == "__main__":
    for row in main():
        print("LINK", *row)
