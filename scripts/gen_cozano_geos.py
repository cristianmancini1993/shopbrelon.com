#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate Cozano landing + thank-you pages for campaign geos."""
from __future__ import annotations

import html as html_lib
import importlib.util
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

GEOS = {
    "418": {"geo": "cz", "lang": "cs", "tr": "cs", "price": 1959, "currency": "CZK", "cpa": 19},
    "322": {"geo": "de", "lang": "de", "tr": "de", "price": 79.90, "currency": "EUR", "cpa": 17},
    "419": {"geo": "hu", "lang": "hu", "tr": "hu", "price": 29499, "currency": "HUF", "cpa": 19},
    "416": {"geo": "pl", "lang": "pl", "tr": "pl", "price": 388, "currency": "PLN", "cpa": 15},
    "420": {"geo": "ro", "lang": "ro", "tr": "ro", "price": 389, "currency": "RON", "cpa": 17},
    "417": {"geo": "sk", "lang": "sk", "tr": "sk", "price": 79.99, "currency": "EUR", "cpa": 19},
    "421": {"geo": "si", "lang": "sl", "tr": "sl", "price": 79.99, "currency": "EUR", "cpa": 19},
}

INDEX_TMPL = """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<title>Redirect…</title>
<script>
(function () {{
  var path = '/{geo}/{slug}/landing.html';
  window.location.replace(path + window.location.search + window.location.hash);
}})();
</script>
<meta http-equiv="refresh" content="0;url=/{geo}/{slug}/landing.html">
<link rel="canonical" href="https://shopbrelon.com/{geo}/{slug}/landing.html">
</head>
<body>
<p><a href="/{geo}/{slug}/landing.html">Cozano™</a></p>
</body>
</html>
"""


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def slug_for(offer_id: str) -> str:
    return f"cozano-{offer_id}"


def was_price(now: float) -> float:
    return round(now / 0.3)


def fmt_price(amount: float, currency: str) -> str:
    if currency == "CZK":
        whole = int(round(amount))
        return f"{whole:,}".replace(",", ".") + " Kč"
    if currency == "HUF":
        whole = int(round(amount))
        return f"{whole:,}".replace(",", ".") + " Ft"
    if currency == "PLN":
        whole = int(round(amount))
        return f"{whole} zł"
    if currency == "RON":
        whole = int(round(amount))
        return f"{whole} lei"
    if abs(amount - round(amount)) < 0.001:
        return f"{int(round(amount))} €"
    s = f"{amount:.2f}".replace(".", ",")
    return f"{s} €"


def esc_js(s: str) -> str:
    return s.replace("\\", "\\\\").replace("'", "\\'")


def tags_html(tags: list[str]) -> str:
    return "".join(f'<span class="tag">{html_lib.escape(t)}</span>' for t in tags)


def compare_rows_html(rows: list[tuple[str, str, str]], was: str, now: str) -> str:
    out = []
    for label, basic, win in rows:
        basic_f = basic.format(was=was, now=now)
        win_f = win.format(was=was, now=now)
        out.append(
            f"<tr><td>{html_lib.escape(label)}</td>"
            f"<td>{basic_f}</td>"
            f'<td class="win">{win_f}</td></tr>'
        )
    return "\n    ".join(out)


def faqs_html(faqs: list[tuple[str, str]], now: str) -> str:
    blocks = []
    for q, a in faqs:
        blocks.append(
            f'<div class="faq-item"><button class="faq-q" type="button">'
            f"<span>{html_lib.escape(q)}</span><span class=\"arrow\">▾</span></button>\n"
            f'    <div class="faq-a"><p>{a.format(now=now)}</p></div></div>'
        )
    return "\n  ".join(blocks)


def render_landing(offer_id: str, cfg: dict, t: dict, forms_mod) -> str:
    geo = cfg["geo"]
    slug = slug_for(offer_id)
    was = fmt_price(was_price(cfg["price"]), cfg["currency"])
    now = fmt_price(cfg["price"], cfg["currency"])
    live_init = t["live_count_tpl"].format(n="15")
    order_h2 = t["order_h2_tpl"].format(price=now)

    reviews_html = ""
    for i, r in enumerate(t["reviews"], 1):
        av_ext = "jpg" if i == 1 else "webp"
        reviews_html += f"""
      <div class="testimonial">
        <img decoding="async" class="t-photo" src="/assets/img/reviews/cozano/review-{i}.webp?v=4" alt="{html_lib.escape(r['photo_alt'])}" loading="lazy" onerror="this.src='/assets/img/placeholder.svg'">
        <div class="t-body">
          <div class="stars">★★★★★</div>
          <h4>{r['h4']}</h4>
          <p>{r['quote']}</p>
          <div class="author-row">
            <img decoding="async" class="avatar" src="/assets/img/reviews/cozano/avatar-{i}.{av_ext}?v=3" alt="{html_lib.escape(r['author_name'])}" width="42" height="42" onerror="this.style.display='none'">
            <div class="author">{r['author_name']} — {r['author_label']}</div>
          </div>
        </div>
      </div>"""

    kit_items = "\n        ".join(f"<li>{item}</li>" for item in t["kit_items"])
    compare_rows = compare_rows_html(t["compare_rows"], was, now)

    price_js = cfg["price"]
    if cfg["currency"] == "EUR" and isinstance(price_js, float):
        price_js = f"{price_js:.2f}"
    elif isinstance(price_js, float) and price_js == int(price_js):
        price_js = int(price_js)

    return f"""<!DOCTYPE html>
<html lang="{cfg['lang']}">
<head>
<!-- Google Tag Manager -->
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-5BRP4RBS"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
</script>
<!-- End Google Tag Manager -->

<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=AW-18369062499"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'AW-18369062499');
</script>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>{html_lib.escape(t['title'])}</title>
<meta name="description" content="{html_lib.escape(t['meta_desc'])}">
<meta name="contact" content="info@shopbrelon.com">
<meta name="theme-color" content="#14181f">
<link rel="canonical" href="https://shopbrelon.com/{geo}/{slug}/landing.html">
<meta property="og:type" content="product">
<meta property="og:title" content="{html_lib.escape(t['title'])}">
<meta property="og:description" content="{html_lib.escape(t['meta_desc'][:160])}">
<meta property="og:image" content="https://shopbrelon.com/assets/img/products/cozano/hero.webp?v=2">
<meta property="og:url" content="https://shopbrelon.com/{geo}/{slug}/landing.html">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/cozano-landing.css">
<link as="image" fetchpriority="high" href="/assets/img/products/cozano/hero.webp?v=2" rel="preload">
<script>
window.SITE_CONFIG = {{
  GEO: '{geo}',
  PRODUCT_SLUG: '{slug}',
  CURRENCY: '{cfg['currency']}',
  PRICE: {price_js},
  OFFER_NAME: 'Cozano {offer_id}',
  LP_ID: '{geo}-{slug}',
  SUBMITTING_LABEL: '{esc_js(t['submitting_label'])}',
  COOKIE_TEXT: '{esc_js(t['cookie_text'])}',
  COOKIE_ACCEPT: '{esc_js(t['cookie_accept'])}',
  COOKIE_LEARN: '{esc_js(t['cookie_learn'])}'
}};
</script>
<script src="/assets/js/tracking.js" defer></script>
<script src="/assets/js/main.js" defer></script>
</head>
<body>

<div class="topbar">{t['topbar']}</div>

<div class="rating-strip wrap">
  <div class="stars">★★★★★</div>
  <div class="rating-text">{t['rating']}</div>
</div>

<section class="hero wrap">
  <div class="hero-copy">
    <span class="gift-strip">{t['gift_strip']}</span>
    <h1>{t['hero_h1']}</h1>
    <p class="lead">{t['hero_lead']}</p>
    <div class="hero-image hero-image-mobile-only">
      <img decoding="async" src="/assets/img/products/cozano/hero.webp?v=2" alt="{html_lib.escape(t['hero_alt'])}" width="800" height="800" loading="eager" fetchpriority="high" onerror="this.src='/assets/img/placeholder.svg'">
    </div>
    <div class="price-block">
      <span class="was">{was}</span>
      <span class="now">{now}</span>
      <span class="pct">-70%</span>
    </div>
    <a href="#order-form" class="cta-btn">{t['cta']}</a>
    <p class="form-note">{t['form_note']}</p>
  </div>
  <div class="hero-image hero-image-desktop-only">
    <img decoding="async" src="/assets/img/products/cozano/hero.webp?v=2" alt="{html_lib.escape(t['hero_alt'])}" width="800" height="800" loading="eager" fetchpriority="high" onerror="this.src='/assets/img/placeholder.svg'">
  </div>
</section>

<div class="wrap">
  <div class="feature-row">
    <div class="feature-item"><div class="ico">🚚</div><h4>{t['feat_ship_h']}</h4><p>{t['feat_ship_p']}</p></div>
    <div class="feature-item"><div class="ico">💳</div><h4>{t['feat_cod_h']}</h4><p>{t['feat_cod_p']}</p></div>
    <div class="feature-item"><div class="ico">🛡️</div><h4>{t['feat_warranty_h']}</h4><p>{t['feat_warranty_p']}</p></div>
    <div class="feature-item"><div class="ico">↩️</div><h4>{t['feat_return_h']}</h4><p>{t['feat_return_p']}</p></div>
  </div>
</div>

<section class="order-section" id="order-form">
  <div class="wrap">
    <div class="urgency-strip">
      <div class="countdown-row">
        <div class="countdown-label">{t['countdown_label']}</div>
        <div class="countdown-timer" id="countdownTimer">
          <div class="box"><div class="num" id="cd-h">00</div><div class="lbl">{t['hours_lbl']}</div></div>
          <div class="sep">:</div>
          <div class="box"><div class="num" id="cd-m">14</div><div class="lbl">{t['min_lbl']}</div></div>
          <div class="sep">:</div>
          <div class="box"><div class="num" id="cd-s">59</div><div class="lbl">{t['sec_lbl']}</div></div>
        </div>
      </div>
      <div class="stock-row">
        <div class="stock-label"><span class="left">{t['stock_left_label']}</span><span class="right">{t['stock_left_val']}</span></div>
        <div class="stock-bar"><div class="stock-bar-fill" style="width:82%"></div></div>
      </div>
      <div class="live-row">
        <span class="dot"></span>
        <span id="liveCount" data-live="{html_lib.escape(t['live_count_tpl'], quote=True)}">{live_init}</span>
      </div>
    </div>

    <div class="order-card">
      <h2>{order_h2}</h2>
      <p>{t['order_p']}</p>
{forms_mod.render_form(offer_id, geo, slug, t['cta_submit'])}
      <p class="form-note">{t['form_note']}</p>
    </div>
  </div>
</section>

<section class="why-block wrap">
  <div class="why-grid">
    <div class="why-img"><img decoding="async" src="/assets/img/products/cozano/desc-1.webp?v=5" alt="{html_lib.escape(t['why01_alt'])}" loading="lazy" onerror="this.src='/assets/img/placeholder.svg'"></div>
    <div>
      <div class="num-eyebrow">{t['why01_eyebrow']}</div>
      <h3>{t['why01_h3']}</h3>
      <div class="tag-row">{tags_html(t['why01_tags'])}</div>
      <p>{t['why01_p']}</p>
      <p class="italic">{t['why01_italic']}</p>
    </div>
  </div>
</section>

<section class="why-block wrap">
  <div class="why-grid">
    <div class="why-img"><img decoding="async" src="/assets/img/products/cozano/desc-2.webp?v=5" alt="{html_lib.escape(t['why02_alt'])}" loading="lazy" onerror="this.src='/assets/img/placeholder.svg'"></div>
    <div>
      <div class="num-eyebrow">{t['why02_eyebrow']}</div>
      <h3>{t['why02_h3']}</h3>
      <div class="tag-row">{tags_html(t['why02_tags'])}</div>
      <p>{t['why02_p']}</p>
      <p class="italic">{t['why02_italic']}</p>
    </div>
  </div>
</section>

<section class="why-block wrap" style="border-bottom:none;">
  <div class="why-grid">
    <div class="why-img"><img decoding="async" src="/assets/img/products/cozano/desc-3.webp?v=5" alt="{html_lib.escape(t['why03_alt'])}" loading="lazy" onerror="this.src='/assets/img/placeholder.svg'"></div>
    <div>
      <div class="num-eyebrow">{t['why03_eyebrow']}</div>
      <h3>{t['why03_h3']}</h3>
      <div class="tag-row">{tags_html(t['why03_tags'])}</div>
      <p>{t['why03_p']}</p>
      <p class="italic">{t['why03_italic']}</p>
    </div>
  </div>
</section>

<section class="compare wrap">
  <div class="section-label">{t['compare_label']}</div>
  <h2>{t['compare_h2']}</h2>
  <table>
    <tr><th></th><th>{t['compare_col_trad']}</th><th class="highlight">{t['compare_col_cozano']}</th></tr>
    {compare_rows}
  </table>
</section>

<section class="testimonials">
  <div class="wrap">
    <div class="section-heading">
      <span class="eyebrow">{t['testimonials_eyebrow']}</span>
      <h2>{t['testimonials_h2']}</h2>
    </div>
    <div class="t-grid">{reviews_html}
    </div>
  </div>
</section>

<section class="kit-section wrap">
  <div class="section-heading">
    <span class="eyebrow">{t['kit_eyebrow']}</span>
    <h2>{t['kit_h2']}</h2>
  </div>
  <div class="kit-box">
    <img decoding="async" src="/assets/img/products/cozano/kit.webp?v=2" alt="{html_lib.escape(t['kit_alt'])}" loading="lazy" onerror="this.src='/assets/img/placeholder.svg'">
    <div class="kit-content">
      <div class="price-block" style="margin-bottom:16px;">
        <span class="was">{was}</span>
        <span class="now">{now}</span>
        <span class="pct">-70%</span>
      </div>
      <ul>
        {kit_items}
      </ul>
      <a href="#order-form" class="cta-btn">{t['cta']}</a>
    </div>
  </div>
</section>

<section class="faq wrap">
  <div class="section-heading">
    <h2>{t['faq_h2']}</h2>
  </div>
  {faqs_html(t['faqs'], now)}
</section>

<footer class="site-footer">
  <div class="container">
    <div class="site-footer__grid">
      <div>
        <a href="/" class="site-logo" aria-label="shopbrelon.com home">
          <span class="site-logo__text"><span class="site-logo__text-primary">shopbrelon</span><span class="site-logo__text-accent">.com</span></span>
        </a>
        <p class="site-footer__blurb">{t['footer_blurb']}</p>
        <p class="site-footer__blurb">Some images on this site were created or edited with AI and are for illustration only. They may not accurately reflect the product's appearance, dimensions, colors, features, or performance.</p>
      </div>
      <div>
        <h4 class="site-footer__heading">{t['info']}</h4>
        <ul class="site-footer__list">
          <li><a href="/{geo}/about-us.html">{t['about']}</a></li>
          <li><a href="/{geo}/contact-us.html">{t['contact']}</a></li>
          <li><a href="/{geo}/privacy-policy.html">{t['privacy']}</a></li>
          <li><a href="/{geo}/terms-conditions.html">{t['terms']}</a></li>
          <li><a href="/{geo}/cookie-policy.html">{t['cookie']}</a></li>
          <li><a href="/{geo}/shipping-policy.html">{t['ship']}</a></li>
          <li><a href="/{geo}/refund-policy.html">{t['refund']}</a></li>
        </ul>
      </div>
      <div>
        <h4 class="site-footer__heading">{t['contacts']}</h4>
        <ul class="site-footer__list">
          <li><strong>The Media Scalers LTD</strong></li>
          <li>Agiou Andreou, 3, Pallouriotissa, Lefkosia 1040, Cyprus</li>
          <li><a href="mailto:info@shopbrelon.com">info@shopbrelon.com</a></li>
        </ul>
      </div>
    </div>
    <div class="site-footer__bottom">
      © <span data-year>2026</span> <strong>The Media Scalers LTD</strong> — {t['rights']}
      <a href="/">shopbrelon.com</a>
    </div>
  </div>
</footer>

<script src="/assets/js/cozano-landing.js" defer></script>
</body>
</html>
"""


def render_thank_you(offer_id: str, cfg: dict, t: dict, en_ty: str, forms_mod) -> str:
    geo = cfg["geo"]
    slug = slug_for(offer_id)
    cpa = forms_mod.CPA.get(offer_id, cfg["cpa"])
    price_js = cfg["price"]
    if cfg["currency"] == "EUR" and isinstance(price_js, float):
        price_js = f"{price_js:.2f}"
    elif isinstance(price_js, float) and price_js == int(price_js):
        price_js = int(price_js)

    html = en_ty
    html = html.replace('lang="en"', f'lang="{cfg["lang"]}"', 1)
    html = re.sub(r"<title>.*?</title>", f"<title>{html_lib.escape(t['ty_title'])}</title>", html, count=1)
    html = re.sub(
        r'<meta name="description" content=".*?"\s*/?>',
        f'<meta name="description" content="{html_lib.escape(t["ty_desc"])}">',
        html,
        count=1,
    )
    html = html.replace("GEO: 'en'", f"GEO: '{geo}'")
    html = re.sub(r"PRODUCT_SLUG:\s*'[^']*'", f"PRODUCT_SLUG: '{slug}'", html)
    html = html.replace("CURRENCY: 'EUR'", f"CURRENCY: '{cfg['currency']}'")
    html = re.sub(r"PRICE:\s*89,?", f"PRICE: {price_js},", html)
    html = re.sub(
        r"trackPurchase\([^)]+\)",
        f"trackPurchase({price_js}, '{cfg['currency']}')",
        html,
    )
    html = html.replace(
        "COOKIE_TEXT: 'We use technical and third-party cookies to improve your experience and for analytics.',\n  COOKIE_ACCEPT: 'Accept',\n  COOKIE_LEARN: 'Learn more'",
        f"COOKIE_TEXT: '{esc_js(t['cookie_text'])}',\n  COOKIE_ACCEPT: '{esc_js(t['cookie_accept'])}',\n  COOKIE_LEARN: '{esc_js(t['cookie_learn'])}'",
    )
    html = html.replace("Your order has been registered successfully!", t["ty_h1"])
    html = html.replace(
        "Great — your order is being processed. Just <strong>one last step</strong> to complete it and start shipping.",
        t["ty_sub"],
    )
    html = html.replace(
        "The shopbrelon team at work: call center and COD logistics", t["ty_alt"]
    )
    html = html.replace("👇 What you need to do now", t["ty_eyebrow"])
    html = html.replace("📞 Answer the confirmation call", t["ty_action_title"])
    html = html.replace(
        "One of our operators will contact you <strong>within the next few hours</strong> to confirm your order.",
        t["ty_action_body"],
    )
    html = html.replace(
        "If you don't answer the call, the order will be cancelled automatically.",
        t["ty_action_warn"],
    )
    html = html.replace("🕒 Contact hours", t["ty_hours_h"])
    html = html.replace("<strong>Monday – Saturday</strong> · 9:00 – 18:00", t["ty_hours"])
    html = html.replace("📋 What happens next", t["ty_next_h"])
    en_steps = [
        "Answer the call and <strong>confirm your details</strong>",
        "Your order ships within <strong>24–48 hours</strong>",
        "Home delivery and <strong>cash on delivery</strong>",
    ]
    for a, b in zip(en_steps, t["ty_steps"]):
        html = html.replace(f"<li>{a}</li>", f"<li>{b}</li>")
    en_badges = ("🔒 Cash on delivery", "🛡️ 4-year warranty", "🔐 SSL protection")
    for a, b in zip(en_badges, t["ty_badges"]):
        html = html.replace(a, b)
    footer_en = (
        '      <h4 class="site-footer__heading">Information</h4>\n'
        '      <ul class="site-footer__list">\n'
        '        <li><a href="/en/about-us.html">About us</a></li>\n'
        '        <li><a href="/en/contact-us.html">Contact us</a></li>\n'
        '        <li><a href="/en/privacy-policy.html">Privacy Policy</a></li>\n'
        '        <li><a href="/en/terms-conditions.html">Terms &amp; Conditions</a></li>\n'
        '        <li><a href="/en/cookie-policy.html">Cookie Policy</a></li>\n'
        '        <li><a href="/en/shipping-policy.html">Shipping Policy</a></li>\n'
        '        <li><a href="/en/refund-policy.html">Refund Policy</a></li>\n'
        "      </ul>"
    )
    footer_geo = (
        f'      <h4 class="site-footer__heading">{t["info"]}</h4>\n'
        '      <ul class="site-footer__list">\n'
        f'        <li><a href="/{geo}/about-us.html">{t["about"]}</a></li>\n'
        f'        <li><a href="/{geo}/contact-us.html">{t["contact"]}</a></li>\n'
        f'        <li><a href="/{geo}/privacy-policy.html">{t["privacy"]}</a></li>\n'
        f'        <li><a href="/{geo}/terms-conditions.html">{t["terms"]}</a></li>\n'
        f'        <li><a href="/{geo}/cookie-policy.html">{t["cookie"]}</a></li>\n'
        f'        <li><a href="/{geo}/shipping-policy.html">{t["ship"]}</a></li>\n'
        f'        <li><a href="/{geo}/refund-policy.html">{t["refund"]}</a></li>\n'
        "      </ul>"
    )
    html = html.replace(footer_en, footer_geo)
    html = html.replace(
        '      <h4 class="site-footer__heading">Contact</h4>',
        f'      <h4 class="site-footer__heading">{t["contacts"]}</h4>',
        1,
    )
    html = html.replace("All rights reserved.", t["rights"] + ".")
    html = re.sub(r"'value':\s*[0-9.]+", f"'value': {cpa}", html)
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
        loc = f"https://shopbrelon.com/{geo}/{slug}/landing.html"
        if loc in text:
            continue
        entries.append(
            f'  <url><loc>{loc}</loc><lastmod>2026-09-07</lastmod>'
            f"<changefreq>weekly</changefreq><priority>0.95</priority></url>"
        )
    if not entries:
        return
    marker = "  <url><loc>https://shopbrelon.com/en/cozano/landing.html</loc>"
    if marker in text:
        text = text.replace(marker, "\n".join(entries) + "\n" + marker)
    else:
        text = text.replace("</urlset>", "\n".join(entries) + "\n</urlset>")
    path.write_text(text, encoding="utf-8")


def main(only: set[str] | None = None) -> None:
    i18n = load_module("_cozano_i18n", Path(__file__).with_name("_cozano_i18n.py"))
    forms = load_module("cozano_network_forms", Path(__file__).with_name("cozano_network_forms.py"))
    en_ty = (ROOT / "en/cozano/thank-you.html").read_text(encoding="utf-8")
    written = []

    for offer_id, cfg in GEOS.items():
        if only is not None and offer_id not in only:
            continue
        t = i18n.TRANSLATIONS[cfg["tr"]]
        geo = cfg["geo"]
        slug = slug_for(offer_id)
        out = ROOT / geo / slug
        out.mkdir(parents=True, exist_ok=True)
        (out / "landing.html").write_text(render_landing(offer_id, cfg, t, forms), encoding="utf-8")
        (out / "index.html").write_text(
            INDEX_TMPL.format(lang=cfg["lang"], geo=geo, slug=slug), encoding="utf-8"
        )
        (out / "thank-you.html").write_text(
            render_thank_you(offer_id, cfg, t, en_ty, forms), encoding="utf-8"
        )
        written.append(offer_id)
        print(f"Wrote {geo}/{slug}/ (#{offer_id}) — {fmt_price(cfg['price'], cfg['currency'])}")

    update_sitemap(written)


if __name__ == "__main__":
    import sys

    only = set(sys.argv[1:]) if len(sys.argv) > 1 else None
    main(only)
