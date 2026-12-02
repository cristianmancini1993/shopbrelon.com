#!/usr/bin/env python3
"""Generate Transly landings, thank-you pages, and index redirects for all geos."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOST = "https://shopbrelon.com"

HREFLANG = """<link rel="alternate" hreflang="it" href="https://shopbrelon.com/it/transly/landing.html">
<link rel="alternate" hreflang="en" href="https://shopbrelon.com/en/transly/landing.html">
<link rel="alternate" hreflang="de" href="https://shopbrelon.com/de/transly-2930/landing.html">
<link rel="alternate" hreflang="lt" href="https://shopbrelon.com/lt/transly-2931/landing.html">
<link rel="alternate" hreflang="pl" href="https://shopbrelon.com/pl/transly-2932/landing.html">
<link rel="alternate" hreflang="hu" href="https://shopbrelon.com/hu/transly-2933/landing.html">
<link rel="alternate" hreflang="cs" href="https://shopbrelon.com/cz/transly-3153/landing.html">
<link rel="alternate" hreflang="pt" href="https://shopbrelon.com/pt/transly-3154/landing.html">
<link rel="alternate" hreflang="es" href="https://shopbrelon.com/es/transly-3155/landing.html">"""

GEOS = [
    {
        "folder": "de/transly-2930",
        "html_lang": "de",
        "geo": "de",
        "slug": "transly-2930",
        "offer": "2930",
        "currency": "EUR",
        "price": 79,
        "cpa": 19,
        "was": "263 €",
        "now": "79 €",
        "offer_name": "Transly 2930",
        "lp_id": "de-2930",
        "adrice_lp": "2964",
        "adrice_key": "a6c8082b1ee256e8eb29c5f11a275cad493bee5e",
    },
    {
        "folder": "lt/transly-2931",
        "html_lang": "lt",
        "geo": "lt",
        "slug": "transly-2931",
        "offer": "2931",
        "currency": "EUR",
        "price": 69,
        "cpa": 16,
        "was": "230 €",
        "now": "69 €",
        "offer_name": "Transly 2931",
        "lp_id": "lt-2931",
        "adrice_lp": "2965",
        "adrice_key": "1acbe54db9665edd2b98dfe12dc5535a1a9e0925",
    },
    {
        "folder": "pl/transly-2932",
        "html_lang": "pl",
        "geo": "pl",
        "slug": "transly-2932",
        "offer": "2932",
        "currency": "PLN",
        "price": 229,
        "cpa": 16,
        "was": "763 zł",
        "now": "229 zł",
        "offer_name": "Transly 2932",
        "lp_id": "pl-2932",
        "adrice_lp": "2966",
        "adrice_key": "2780b384e71fd252c2d5886d21337a68605c0de8",
    },
    {
        "folder": "hu/transly-2933",
        "html_lang": "hu",
        "geo": "hu",
        "slug": "transly-2933",
        "offer": "2933",
        "currency": "HUF",
        "price": 22599,
        "cpa": 16,
        "was": "75.330 Ft",
        "now": "22.599 Ft",
        "offer_name": "Transly 2933",
        "lp_id": "hu-2933",
        "adrice_lp": "2967",
        "adrice_key": "c9329e983f2a15c5393896a2ee6394b68e39380d",
    },
    {
        "folder": "cz/transly-3153",
        "html_lang": "cs",
        "geo": "cz",
        "slug": "transly-3153",
        "offer": "3153",
        "currency": "CZK",
        "price": 1529,
        "cpa": 16,
        "was": "5.097 Kč",
        "now": "1.529 Kč",
        "offer_name": "Transly 3153",
        "lp_id": "cz-3153",
        "adrice_lp": "3187",
        "adrice_key": "fd61b7254e967f9d386b3af9e1517b557b52e643",
    },
    {
        "folder": "pt/transly-3154",
        "html_lang": "pt",
        "geo": "pt",
        "slug": "transly-3154",
        "offer": "3154",
        "currency": "EUR",
        "price": 64,
        "cpa": 16,
        "was": "213 €",
        "now": "64 €",
        "offer_name": "Transly 3154",
        "lp_id": "pt-3154",
        "adrice_lp": "3188",
        "adrice_key": "38c9046c1a5c324cac446db19ede14a64937ffb0",
    },
    {
        "folder": "es/transly-3155",
        "html_lang": "es",
        "geo": "es",
        "slug": "transly-3155",
        "offer": "3155",
        "currency": "EUR",
        "price": 64,
        "cpa": 16,
        "was": "213 €",
        "now": "64 €",
        "offer_name": "Transly 3155",
        "lp_id": "es-3155",
        "adrice_lp": "3189",
        "adrice_key": "b7a0034c101c726cd36ce0312ca3a243fdb11bb8",
    },
]


def load_i18n() -> dict:
    # Imported from sibling module to keep this file smaller.
    from transly_i18n import I18N  # type: ignore
    return I18N


def replace_all(text: str, pairs: list[tuple[str, str]], label: str) -> str:
    for old, new in sorted(pairs, key=lambda p: len(p[0]), reverse=True):
        if old not in text:
            raise SystemExit(f"[{label}] missing string:\n{old[:180]}")
        text = text.replace(old, new)
    return text


def index_html(geo: dict) -> str:
    path = f"/{geo['folder']}/landing.html"
    return redirect_html(geo["html_lang"], path, f"{HOST}{path}")


def alias_html(geo: dict, page: str) -> str:
    path = f"/{geo['folder']}/{page}"
    return redirect_html(geo["html_lang"], path, f"{HOST}{path}")


def redirect_html(lang: str, path: str, canonical: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<title>Redirect…</title>
<script>
(function () {{
  var path = '{path}';
  window.location.replace(path + window.location.search + window.location.hash);
}})();
</script>
<meta http-equiv="refresh" content="0;url={path}">
<link rel="canonical" href="{canonical}">
</head>
<body>
<p><a href="{path}">Transly™</a></p>
</body>
</html>
"""


def patch_landing(src: str, geo: dict, t: dict) -> str:
    url = f"{HOST}/{geo['folder']}/landing.html"
    ty = f"{HOST}/{geo['folder']}/thank-you.html"
    text = src
    text = text.replace("Only €59", t["only_price"].format(price=geo["now"]))
    text = text.replace(
        "Yes, you can pay cash directly to the courier on delivery. Have <strong>€59</strong> ready.",
        t["faq_cash_a"].format(price=geo["now"]),
    )
    text = text.replace(
        '<input name="offer" type="hidden" value="TODO">',
        f'<input name="offer" type="hidden" value="{geo["offer"]}">',
    )
    text = text.replace(
        '<input name="lp" type="hidden" value="TODO">',
        f'<input name="lp" type="hidden" value="{geo["adrice_lp"]}">',
    )
    text = text.replace("bb9bb46add2c9a64d7a6da26437ad8640be0540b", geo["adrice_key"])
    pairs = [
        ('<html lang="en">', f'<html lang="{geo["html_lang"]}">'),
        ('<link rel="canonical" href="https://shopbrelon.com/en/transly/landing.html">', f'<link rel="canonical" href="{url}">'),
        ('<meta property="og:url" content="https://shopbrelon.com/en/transly/landing.html">', f'<meta property="og:url" content="{url}">'),
        # hreflang is patched separately so re-runs still work
        ("GEO: 'en'", f"GEO: '{geo['geo']}'"),
        ("PRODUCT_SLUG: 'transly'", f"PRODUCT_SLUG: '{geo['slug']}'"),
        ("CURRENCY: 'EUR'", f"CURRENCY: '{geo['currency']}'"),
        ("PRICE: 59", f"PRICE: {geo['price']}"),
        ("OFFER_NAME: 'Transly EN'", f"OFFER_NAME: '{geo['offer_name']}'"),
        ("LP_ID: 'en-transly'", f"LP_ID: '{geo['lp_id']}'"),
        ("SUBMITTING_LABEL: 'Submitting...'", f"SUBMITTING_LABEL: '{t['submitting']}'"),
        (
            "COOKIE_TEXT: 'We use technical and third-party cookies to improve your experience and for analytics.'",
            f"COOKIE_TEXT: '{t['cookie_text']}'",
        ),
        ("COOKIE_ACCEPT: 'Accept'", f"COOKIE_ACCEPT: '{t['cookie_accept']}'"),
        ("COOKIE_LEARN: 'Learn more'", f"COOKIE_LEARN: '{t['cookie_learn']}'"),
        ("https://shopbrelon.com/en/transly/thank-you.html", ty),
        ("€199", geo["was"]),
        ("€59", geo["now"]),
    ]
    old_hreflang = (
        '<link rel="alternate" hreflang="it" href="https://shopbrelon.com/it/transly/landing.html">\n'
        '<link rel="alternate" hreflang="en" href="https://shopbrelon.com/en/transly/landing.html">'
    )
    if HREFLANG not in text:
        if old_hreflang not in text:
            raise SystemExit(f"[{geo['geo']}] hreflang block not found")
        text = text.replace(old_hreflang, HREFLANG)
    text = replace_all(text, pairs, geo["geo"])
    for old, new in t["copy"]:
        if old not in text:
            raise SystemExit(f"[{geo['geo']}] missing copy:\n{old[:180]}")
        text = text.replace(old, new)
    return text


def patch_thankyou(src: str, geo: dict, t: dict) -> str:
    pairs = [
        ('<html lang="en">', f'<html lang="{geo["html_lang"]}">'),
        ("GEO: 'en'", f"GEO: '{geo['geo']}'"),
        ("PRODUCT_SLUG: 'transly'", f"PRODUCT_SLUG: '{geo['slug']}'"),
        ("CURRENCY: 'EUR'", f"CURRENCY: '{geo['currency']}'"),
        ("PRICE: 59", f"PRICE: {geo['price']}"),
        ("COOKIE_TEXT: 'We use technical and third-party cookies to improve your experience and for analytics.'", f"COOKIE_TEXT: '{t['cookie_text']}'"),
        ("COOKIE_ACCEPT: 'Accept'", f"COOKIE_ACCEPT: '{t['cookie_accept']}'"),
        ("COOKIE_LEARN: 'Learn more'", f"COOKIE_LEARN: '{t['cookie_learn']}'"),
        ("window.trackPurchase(59, 'EUR')", f"window.trackPurchase({geo['price']}, '{geo['currency']}')"),
        ("'value': 13.0,\n        'currency': 'EUR'", f"'value': {float(geo['cpa'])},\n        'currency': 'EUR'"),
        ('<li><a href="/en/about-us.html">About us</a></li>', t["ty_footer_about"]),
        ('<li><a href="/en/contact-us.html">Contact us</a></li>', t["ty_footer_contact"]),
        ('<li><a href="/en/privacy-policy.html">Privacy Policy</a></li>', t["ty_footer_privacy"]),
        ('<li><a href="/en/terms-conditions.html">Terms &amp; Conditions</a></li>', t["ty_footer_terms"]),
        ('<li><a href="/en/cookie-policy.html">Cookie Policy</a></li>', t["ty_footer_cookie"]),
        ('<li><a href="/en/shipping-policy.html">Shipping Policy</a></li>', t["ty_footer_ship"]),
        ('<li><a href="/en/refund-policy.html">Refund Policy</a></li>', t["ty_footer_refund"]),
        ('<h4 class="site-footer__heading">Information</h4>', t["footer_info_h"]),
        ('<h4 class="site-footer__heading">Contact</h4>', t["footer_contact_h"]),
        ("— All rights reserved.", t["footer_rights"]),
    ]
    text = replace_all(src, pairs, f"{geo['geo']}-ty")
    for old, new in t["ty_copy"]:
        if old not in text:
            raise SystemExit(f"[{geo['geo']}-ty] missing:\n{old[:180]}")
        text = text.replace(old, new)
    return text


def patch_italy(root: Path) -> None:
    landing = root / "it/transly/landing.html"
    ty = root / "it/transly/thank-you.html"
    html = landing.read_text(encoding="utf-8")
    html = html.replace("PRICE: 59", "PRICE: 49")
    html = html.replace("OFFER_NAME: 'Transly IT'", "OFFER_NAME: 'Transly 3961'")
    html = html.replace("199 €", "163 €")
    html = html.replace("59 €", "49 €")
    html = html.replace(
        '<input name="lp" type="hidden" value="TODO">',
        '<input name="lp" type="hidden" value="4001">',
    )
    html = html.replace(
        "bb9bb46add2c9a64d7a6da26437ad8640be0540b",
        "f061811249302a87294c89fb934bf91b96cfbb27",
    )
    if HREFLANG not in html:
        html = html.replace(
            '<link rel="alternate" hreflang="it" href="https://shopbrelon.com/it/transly/landing.html">\n<link rel="alternate" hreflang="en" href="https://shopbrelon.com/en/transly/landing.html">',
            HREFLANG,
        )
    landing.write_text(html, encoding="utf-8")

    ty_html = ty.read_text(encoding="utf-8")
    ty_html = ty_html.replace("PRICE: 59", "PRICE: 49")
    ty_html = ty_html.replace("window.trackPurchase(59, 'EUR')", "window.trackPurchase(49, 'EUR')")
    ty_html = ty_html.replace("'value': 13.0,", "'value': 16.0,")
    ty.write_text(ty_html, encoding="utf-8")


def patch_english_hreflang(root: Path) -> None:
    landing = root / "en/transly/landing.html"
    html = landing.read_text(encoding="utf-8")
    old = '<link rel="alternate" hreflang="it" href="https://shopbrelon.com/it/transly/landing.html">\n<link rel="alternate" hreflang="en" href="https://shopbrelon.com/en/transly/landing.html">'
    if HREFLANG not in html:
        if old not in html:
            raise SystemExit("EN hreflang block not found")
        landing.write_text(html.replace(old, HREFLANG), encoding="utf-8")


def update_sitemap(root: Path) -> None:
    path = root / "sitemap.xml"
    xml = path.read_text(encoding="utf-8")
    extra = []
    for geo in GEOS:
        loc = f"  <url><loc>{HOST}/{geo['folder']}/landing.html</loc><lastmod>2026-08-18</lastmod><changefreq>weekly</changefreq><priority>0.95</priority></url>"
        if loc not in xml:
            extra.append(loc)
    if extra:
        xml = xml.replace("</urlset>", "\n".join(extra) + "\n</urlset>")
        path.write_text(xml, encoding="utf-8")


def main() -> None:
    i18n = load_i18n()
    en_landing = (ROOT / "en/transly/landing.html").read_text(encoding="utf-8")
    en_ty = (ROOT / "en/transly/thank-you.html").read_text(encoding="utf-8")
    for geo in GEOS:
        t = i18n[geo["geo"]]
        dest = ROOT / geo["folder"]
        dest.mkdir(parents=True, exist_ok=True)
        (dest / "landing.html").write_text(patch_landing(en_landing, geo, t), encoding="utf-8")
        (dest / "thank-you.html").write_text(patch_thankyou(en_ty, geo, t), encoding="utf-8")
        (dest / "index.html").write_text(index_html(geo), encoding="utf-8")
        alias = ROOT / geo["geo"] / "transly"
        alias.mkdir(parents=True, exist_ok=True)
        (alias / "index.html").write_text(alias_html(geo, "landing.html"), encoding="utf-8")
        (alias / "landing.html").write_text(alias_html(geo, "landing.html"), encoding="utf-8")
        (alias / "thank-you.html").write_text(alias_html(geo, "thank-you.html"), encoding="utf-8")
        print("wrote", geo["folder"])
    patch_italy(ROOT)
    patch_english_hreflang(ROOT)
    update_sitemap(ROOT)
    print("updated it/transly, en/transly hreflang, sitemap")


if __name__ == "__main__":
    main()
