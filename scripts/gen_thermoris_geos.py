#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate Thermoris™ campaign landings from it/thermoris-3990 Italian template."""
from __future__ import annotations

import importlib.util
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BACKUP = ROOT / "it" / "thermoris-3990" / ".backup"


def load_i18n():
    path = Path(__file__).with_name("thermoris_i18n.py")
    spec = importlib.util.spec_from_file_location("thermoris_i18n", path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def load_forms():
    path = Path(__file__).with_name("thermoris_network_forms.py")
    spec = importlib.util.spec_from_file_location("thermoris_network_forms", path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def load_form_bodies():
    path = Path(__file__).with_name("thermoris_form_bodies.py")
    spec = importlib.util.spec_from_file_location("thermoris_form_bodies", path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def render_index(i18n, geo: str, offer_id: str, lang: str) -> str:
    slug = f"thermoris-{offer_id}"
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
<p><a href="{path}">Thermoris™</a></p>
</body>
</html>
"""


def patch_form(
    html: str,
    offer_id: str,
    geo: str,
    slug: str,
    forms_mod,
    form_bodies_mod,
    cta_label: str,
    form_note: str,
) -> tuple[str, list[str]]:
    warnings: list[str] = []
    creds, warn = forms_mod.resolve_form(offer_id)
    if warn:
        warnings.append(warn)
    if not creds.get("key"):
        warnings.append(f"offer {offer_id}: empty form key — form may not submit")

    html = form_bodies_mod.replace_form_in_html(
        html,
        offer_id,
        geo,
        slug,
        forms_mod,
        cta=cta_label,
        form_note=form_note,
    )
    return html, warnings


def refresh_it_form(forms_mod, form_bodies_mod) -> None:
    it_path = ROOT / "it" / "thermoris-3990" / "landing.html"
    html = it_path.read_text(encoding="utf-8")
    html = form_bodies_mod.replace_form_in_html(
        html,
        "3990",
        "it",
        "thermoris-3990",
        forms_mod,
        cta="ORDINA THERMORIS™ CON −50% →",
        form_note="🔒 Senza pagamento anticipato · Consegna in 24–48 ore · Pagamento alla consegna",
    )
    it_path.write_text(html, encoding="utf-8")


def adapt_landing(html: str, i18n, geo: str, forms_mod) -> str:
    c = i18n._campaign(geo)
    offer_id = str(c["offer_id"])
    slug = f"thermoris-{offer_id}"
    lang = c["lang"]
    q = f"?offer_id={offer_id}"
    creds, _ = forms_mod.resolve_form(offer_id)
    lp_id = f"{geo}-{creds['lp']}"
    now = i18n.fmt_now(c["price"], c["currency"])
    was = i18n.fmt_was(c["price"], c["currency"])
    price_js = c["price"]
    if isinstance(price_js, float) and price_js == int(price_js):
        price_js = int(price_js)

    html = html.replace('<html lang="it"', f'<html lang="{lang}"', 1)
    html = html.replace("/it/thermoris-3990/", f"/{geo}/{slug}/")
    html = html.replace(
        "https://shopbrelon.com/it/thermoris-3990/landing.html",
        f"{i18n.DOMAIN}/{geo}/{slug}/landing.html{q}",
    )

    html = re.sub(r"GEO: 'it'", f"GEO: '{geo}'", html, count=1)
    html = re.sub(r"PRODUCT_SLUG: 'thermoris-3990'", f"PRODUCT_SLUG: '{slug}'", html, count=1)
    html = re.sub(r"CURRENCY: 'EUR'", f"CURRENCY: '{c['currency']}'", html, count=1)
    html = re.sub(r"PRICE: 69", f"PRICE: {price_js}", html, count=1)
    html = re.sub(r"OFFER_NAME: 'Thermoris 3990'", f"OFFER_NAME: 'Thermoris {offer_id}'", html, count=1)
    html = re.sub(r"LP_ID: 'it-4030'", f"LP_ID: '{lp_id}'", html, count=1)
    html = re.sub(r"OFFER_ID: '3990'", f"OFFER_ID: '{offer_id}'", html, count=1)

    from thermoris_all_pairs import locale_strings

    L = locale_strings(geo, c)
    html = html.replace("SUBMITTING_LABEL: 'Invio in corso...'", f"SUBMITTING_LABEL: '{L['submitting']}'", 1)
    html = html.replace(
        "COOKIE_TEXT: 'Usiamo cookie tecnici e di terze parti per migliorare la tua esperienza e per analisi.'",
        f"COOKIE_TEXT: '{L['cookie_text']}'",
        1,
    )
    html = html.replace("COOKIE_ACCEPT: 'Accetta'", f"COOKIE_ACCEPT: '{L['cookie_accept']}'", 1)
    html = html.replace("COOKIE_LEARN: 'Scopri di più'", f"COOKIE_LEARN: '{L['cookie_learn']}'", 1)

    for old, new in i18n.get_landing_replacements(geo):
        html = html.replace(old, new)

    html = html.replace('href="/it/', f'href="/{geo}/')

    html = re.sub(r'<span class="was">[^<]*</span>', f'<span class="was">{was}</span>', html)
    html = re.sub(r'<span class="now">[^<]*</span>', f'<span class="now">{now}</span>', html)
    return html


def adapt_thank_you(html: str, i18n, geo: str, forms_mod) -> str:
    c = i18n._campaign(geo)
    offer_id = str(c["offer_id"])
    slug = f"thermoris-{offer_id}"
    lang = c["lang"]
    price_js = c["price"]
    if isinstance(price_js, float) and price_js == int(price_js):
        price_js = int(price_js)

    html = html.replace('<html lang="it"', f'<html lang="{lang}"', 1)
    html = html.replace("PRODUCT_SLUG: 'thermoris-3990'", f"PRODUCT_SLUG: '{slug}'", 1)
    html = re.sub(r"GEO: 'it'", f"GEO: '{geo}'", html, count=1)
    html = re.sub(r"CURRENCY: 'EUR'", f"CURRENCY: '{c['currency']}'", html, count=1)
    html = re.sub(r"PRICE: 69", f"PRICE: {price_js}", html, count=1)
    html = re.sub(
        r"trackPurchase\(69, 'EUR'\)",
        f"trackPurchase({price_js}, '{c['currency']}')",
        html,
        count=1,
    )
    for old, new in i18n.get_ty_replacements(geo):
        html = html.replace(old, new)

    html = html.replace('href="/it/', f'href="/{geo}/')

    cpa = forms_mod.CPA.get(str(offer_id))
    if cpa is not None:
        html = re.sub(r"'value':\s*[0-9.]+", f"'value': {cpa}", html, count=1)
    return html


def ensure_backup() -> None:
    BACKUP.mkdir(parents=True, exist_ok=True)
    for name in ("landing.html", "thank-you.html"):
        src = ROOT / "it" / "thermoris-3990" / name
        dst = BACKUP / name
        if src.exists() and (not dst.exists() or src.stat().st_mtime > dst.stat().st_mtime):
            shutil.copy2(src, dst)


def main() -> tuple[list[str], list[str]]:
    ensure_backup()
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    i18n = load_i18n()
    forms_mod = load_forms()
    form_bodies_mod = load_form_bodies()
    refresh_it_form(forms_mod, form_bodies_mod)
    it_landing = (ROOT / "it" / "thermoris-3990" / "landing.html").read_text(encoding="utf-8")
    it_ty = (ROOT / "it" / "thermoris-3990" / "thank-you.html").read_text(encoding="utf-8")
    created: list[str] = []
    warnings: list[str] = []

    for c in i18n.CAMPAIGNS:
        geo = c["geo"]
        offer_id = str(c["offer_id"])
        slug = f"thermoris-{offer_id}"
        out = ROOT / geo / slug
        out.mkdir(parents=True, exist_ok=True)

        from thermoris_all_pairs import locale_strings

        L = locale_strings(geo, c)
        landing = adapt_landing(it_landing, i18n, geo, forms_mod)
        landing, w1 = patch_form(
            landing,
            offer_id,
            geo,
            slug,
            forms_mod,
            form_bodies_mod,
            L["cta_order"],
            L["form_note_order"],
        )
        warnings.extend(w1)
        ty_html = adapt_thank_you(it_ty, i18n, geo, forms_mod)

        (out / "landing.html").write_text(landing, encoding="utf-8")
        (out / "thank-you.html").write_text(ty_html, encoding="utf-8")
        (out / "index.html").write_text(render_index(i18n, geo, offer_id, c["lang"]), encoding="utf-8")

        for name in ("landing.html", "thank-you.html", "index.html"):
            created.append(str(out / name).replace("\\", "/"))
        price = i18n.fmt_now(c["price"], c["currency"])
        print(f"OK {geo}/{slug} — {price}")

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
