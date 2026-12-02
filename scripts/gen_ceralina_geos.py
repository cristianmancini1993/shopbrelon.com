#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate Ceralina™ campaign landings from it/ceralina Italian templates."""
from __future__ import annotations

import importlib.util
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BACKUP = ROOT / "it" / "ceralina" / ".backup"
IT_DIR = ROOT / "it" / "ceralina"

ITALIAN_MARKERS = (
    "pentole",
    "Pentole",
    "Modulo",
    "Spedizione gratuita",
    "Chi siamo",
    "Contattaci",
    "VANTAGGI PRINCIPALI",
    "COMPILA IL MODULO",
    "sulla base delle recensioni dei clienti",
    "Pagamento alla consegna",
    "Confronto diretto",
    "DOMANDE FREQUENTI",
    "Politica di Spedizione",
    "Tutti i diritti riservati",
    "Ordine ricevuto",
    "Il tuo ordine è stato registrato",
)


def load_module(name: str, filename: str):
    path = Path(__file__).with_name(filename)
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def ensure_backup() -> None:
    BACKUP.mkdir(parents=True, exist_ok=True)
    for name in ("landing.html", "thank-you.html", "index.html"):
        src = IT_DIR / name
        dst = BACKUP / name
        if src.exists():
            shutil.copy2(src, dst)


def slug_for(offer_id: str) -> str:
    return f"ceralina-{offer_id}"


def render_index(lang: str, geo: str, slug: str) -> str:
    path = f"/{geo}/{slug}/landing.html"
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
<link rel="canonical" href="https://shopbrelon.com/{geo}/{slug}/landing.html">
</head>
<body>
<p><a href="{path}">Ceralina™</a></p>
</body>
</html>
"""


def replace_form_block(html: str, offer_id: str, geo: str, slug: str, forms_mod, labels: dict, cta: str) -> str:
    new_form = forms_mod.render_form(offer_id, geo, slug, labels, cta)
    return re.sub(
        r"<form class=\"tm-order-form order-form\".*?</form>",
        new_form.strip(),
        html,
        count=1,
        flags=re.DOTALL,
    )


def apply_string_replacements(html: str, pairs: list[tuple[str, str]]) -> str:
    for old, new in pairs:
        if old and old in html:
            html = html.replace(old, new)
    return html


def patch_landing_meta(html: str, offer_id: str, cfg: dict, i18n) -> str:
    geo = cfg["geo"]
    slug = slug_for(offer_id)
    lang = cfg["lang"]
    tr = cfg["tr"]
    t = i18n.TRANSLATIONS[tr]
    now = i18n.fmt_now(cfg["price"], cfg["currency"])
    was = i18n.fmt_was(cfg["price"], cfg["currency"])
    price_js = cfg["price"]
    if isinstance(price_js, float) and price_js == int(price_js):
        price_js = int(price_js)

    canon = f"https://shopbrelon.com/{geo}/{slug}/landing.html"
    html = html.replace('<html lang="it"', f'<html lang="{lang}"', 1)
    html = html.replace("/it/ceralina/", f"/{geo}/{slug}/")
    html = html.replace("https://shopbrelon.com/it/ceralina/landing.html", canon)
    html = re.sub(
        r'<link rel="alternate" hreflang="it"[^>]+>',
        f'<link rel="alternate" hreflang="{lang}" href="{canon}">',
        html,
        count=1,
    )
    html = re.sub(r"GEO: 'it'", f"GEO: '{geo}'", html, count=1)
    html = re.sub(r"PRODUCT_SLUG: 'ceralina'", f"PRODUCT_SLUG: '{slug}'", html, count=1)
    html = re.sub(r"CURRENCY: 'EUR'", f"CURRENCY: '{cfg['currency']}'", html, count=1)
    html = re.sub(r"PRICE: 89", f"PRICE: {price_js}", html, count=1)
    html = re.sub(
        r"OFFER_NAME: 'Ceralina IT 2924'",
        f"OFFER_NAME: 'Ceralina {offer_id}'",
        html,
        count=1,
    )
    html = re.sub(r"LP_ID: 'it-ceralina-v1'", f"LP_ID: '{geo}-{slug}'", html, count=1)

    def esc(s: str) -> str:
        return s.replace("\\", "\\\\").replace("'", "\\'")

    html = re.sub(
        r"SUBMITTING_LABEL: '[^']*'",
        f"SUBMITTING_LABEL: '{esc(t['submitting_label'])}'",
        html,
        count=1,
    )
    html = re.sub(
        r"COOKIE_TEXT: '[^']*'",
        f"COOKIE_TEXT: '{esc(t['cookie_text'])}'",
        html,
        count=1,
    )
    html = re.sub(
        r"COOKIE_ACCEPT: '[^']*'",
        f"COOKIE_ACCEPT: '{esc(t['cookie_accept'])}'",
        html,
        count=1,
    )
    html = re.sub(
        r"COOKIE_DECLINE: '[^']*'",
        f"COOKIE_DECLINE: '{esc(t['cookie_decline'])}'",
        html,
        count=1,
    )
    html = re.sub(
        r"COOKIE_LEARN: '[^']*'",
        f"COOKIE_LEARN: '{esc(t['cookie_learn'])}'",
        html,
        count=1,
    )

    html = re.sub(r"<title>.*?</title>", f"<title>{t['title']}</title>", html, count=1)
    html = re.sub(
        r'<meta name="description" content="[^"]*"',
        f'<meta name="description" content="{t["meta_desc"]}"',
        html,
        count=1,
    )
    html = re.sub(
        r'<meta property="og:title" content="[^"]*"',
        f'<meta property="og:title" content="{t["title"]}"',
        html,
        count=1,
    )
    html = re.sub(
        r'<meta property="og:description" content="[^"]*"',
        f'<meta property="og:description" content="{t["og_desc"]}"',
        html,
        count=1,
    )
    html = re.sub(
        r'<meta property="og:url" content="[^"]*"',
        f'<meta property="og:url" content="{canon}"',
        html,
        count=1,
    )

    html = re.sub(r'<span class="was">[^<]*</span>', f'<span class="was">{was}</span>', html)
    html = re.sub(r'<span class="now">[^<]*</span>', f'<span class="now">{now}</span>', html)

    html = html.replace('href="/it/', f'href="/{geo}/')
    return html


def patch_thank_you(html: str, offer_id: str, cfg: dict, i18n) -> str:
    geo = cfg["geo"]
    slug = slug_for(offer_id)
    lang = cfg["lang"]
    tr = cfg["tr"]
    t = i18n.TRANSLATIONS[tr]
    price_js = cfg["price"]
    if isinstance(price_js, float) and price_js == int(price_js):
        price_js = int(price_js)

    html = html.replace('<html lang="it"', f'<html lang="{lang}"', 1)
    html = re.sub(r"GEO: 'it'", f"GEO: '{geo}'", html, count=1)
    html = re.sub(r"PRODUCT_SLUG: 'ceralina'", f"PRODUCT_SLUG: '{slug}'", html, count=1)
    html = re.sub(r"CURRENCY: 'EUR'", f"CURRENCY: '{cfg['currency']}'", html, count=1)
    html = re.sub(r"PRICE: 89", f"PRICE: {price_js}", html, count=1)
    html = re.sub(
        r"trackPurchase\(89, 'EUR'\)",
        f"trackPurchase({price_js}, '{cfg['currency']}')",
        html,
        count=1,
    )
    html = apply_string_replacements(html, i18n.thank_you_replacements(tr))
    html = html.replace('href="/it/', f'href="/{geo}/')
    return html


def count_ceralina_images(html: str) -> int:
    return len(re.findall(r"/assets/img/(?:products|reviews)/ceralina/", html))


def verify_one(geo: str, offer_id: str, it_landing: str, forms_mod) -> list[str]:
    slug = slug_for(offer_id)
    base = ROOT / geo / slug
    errors: list[str] = []
    lp = base / "landing.html"
    ty = base / "thank-you.html"
    if not ty.exists():
        errors.append(f"{geo}/{slug}: missing thank-you.html")
    if not lp.exists():
        errors.append(f"{geo}/{slug}: missing landing.html")
        return errors
    landing = lp.read_text(encoding="utf-8")
    exp_imgs = count_ceralina_images(it_landing)
    got_imgs = count_ceralina_images(landing)
    if got_imgs != exp_imgs:
        errors.append(f"{geo}/{slug}: image count {got_imgs} != IT {exp_imgs}")
    if f'value="{offer_id}"' not in landing:
        errors.append(f"{geo}/{slug}: form offer id mismatch")
    low = landing.lower()
    for marker in ITALIAN_MARKERS:
        if marker.lower() in low:
            errors.append(f"{geo}/{slug}: leftover Italian phrase «{marker}»")
    return errors


def main() -> None:
    ensure_backup()
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    i18n = load_module("_ceralina_i18n", "_ceralina_i18n.py")
    forms_mod = load_module("ceralina_network_forms", "ceralina_network_forms.py")

    it_landing = (IT_DIR / "landing.html").read_text(encoding="utf-8")
    it_ty = (IT_DIR / "thank-you.html").read_text(encoding="utf-8")

    for offer_id, cfg in i18n.OFFERS.items():
        geo = cfg["geo"]
        slug = slug_for(offer_id)
        tr = cfg["tr"]
        t = i18n.TRANSLATIONS[tr]
        out = ROOT / geo / slug
        out.mkdir(parents=True, exist_ok=True)

        landing = patch_landing_meta(it_landing, offer_id, cfg, i18n)
        landing = apply_string_replacements(landing, i18n.landing_replacements(tr))
        # Order form UI applied by scripts/patch_ceralina_order_ui.py after generation.

        (out / "landing.html").write_text(landing, encoding="utf-8")
        (out / "thank-you.html").write_text(
            patch_thank_you(it_ty, offer_id, cfg, i18n), encoding="utf-8"
        )
        (out / "index.html").write_text(
            render_index(cfg["lang"], geo, slug), encoding="utf-8"
        )
        print(f"OK {geo}/{slug} — {i18n.fmt_now(cfg['price'], cfg['currency'])}")

    print("\n=== URLs ===")
    for offer_id, cfg in i18n.OFFERS.items():
        geo = cfg["geo"]
        slug = slug_for(offer_id)
        print(f"https://shopbrelon.com/{geo}/{slug}/landing.html")
        print(f"https://shopbrelon.com/{geo}/{slug}/thank-you.html")

    missing = forms_mod.missing_keys()
    if missing:
        print("\n=== Missing form _key (NEEDS_ADRICE_KEY) ===")
        for oid in missing:
            print(oid)

    print("\n=== Verification ===")
    failures: list[str] = []
    for offer_id, cfg in i18n.OFFERS.items():
        failures.extend(verify_one(cfg["geo"], offer_id, it_landing, forms_mod))
    if failures:
        for f in failures:
            print("FAIL", f)
    else:
        print("All checks passed.")


if __name__ == "__main__":
    main()
