#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate Dustro landings + thank-you pages for campaign geos."""
from __future__ import annotations

import html as html_lib
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

GEOS = {
    "424": {"geo": "hu", "lang": "hu", "tr": "hu", "price": 29990, "currency": "HUF"},
    "1134": {"geo": "hr", "lang": "hr", "tr": "hr", "price": 87, "currency": "EUR"},
    "1242": {"geo": "gr", "lang": "el", "tr": "el", "price": 89, "currency": "EUR"},
    "1243": {"geo": "bg", "lang": "bg", "tr": "bg", "price": 99, "currency": "EUR"},
    "1257": {"geo": "pl", "lang": "pl", "tr": "pl", "price": 339, "currency": "PLN"},
    "1258": {"geo": "si", "lang": "sl", "tr": "sl", "price": 79, "currency": "EUR"},
    "1259": {"geo": "sk", "lang": "sk", "tr": "sk", "price": 79, "currency": "EUR"},
    "1260": {"geo": "cz", "lang": "cs", "tr": "cs", "price": 1970, "currency": "CZK"},
    "1593": {"geo": "ro", "lang": "ro", "tr": "ro", "price": 397, "currency": "RON"},
    "4195": {"geo": "de", "lang": "de", "tr": "de", "price": 99, "currency": "EUR"},
}

def load_forms():
    path = Path(__file__).with_name("dustro_network_forms.py")
    spec = importlib.util.spec_from_file_location("dustro_network_forms", path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod

COMPARE_CSS = """<style>
.compare{background:linear-gradient(180deg,#f0f4f8 0%,#e8eef4 100%);padding:36px 0}
.compare .compare__inner{max-width:var(--max-width);margin:0 auto;padding:0 var(--gutter);text-align:center}
.compare table{margin:0 auto;max-width:680px;width:100%;background:#fff;box-shadow:0 10px 32px rgba(20,24,31,.08)}
.compare th,.compare td{padding:14px 12px;vertical-align:middle;text-align:center}
.compare th:first-child,.compare td:first-child{text-align:left}
.compare th.highlight,.compare td.win{background:#ecfdf5}
.compare th.highlight{color:#047857}
.compare tr:nth-child(even) td:not(.win){background:#fafbfc}
.compare tr:nth-child(even) td.win{background:#d1fae5}
@media (max-width:959px){
  .hero-image{aspect-ratio:1/1}
  .hero-image img,.hero-image video{width:100%;height:100%;object-fit:cover;object-position:center}
  .why-img{aspect-ratio:1/1;border-radius:var(--radius-lg);overflow:hidden}
  .why-img img,.why-img video{width:100%;height:100%;object-fit:cover;object-position:center;border-radius:0;display:block}
  .kit-box>img{aspect-ratio:1/1;width:100%;object-fit:cover;object-position:center}
  .testimonial .t-photo{aspect-ratio:1/1;object-fit:cover;object-position:center}
}
</style>"""

def load_translations():
    path = Path(__file__).with_name("_dustro_i18n.py")
    spec = importlib.util.spec_from_file_location("_dustro_i18n", path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod.TRANSLATIONS


def was_price(now: float) -> int:
    return int(round(now / 0.3))


def fmt_price(amount: float, currency: str) -> str:
    whole = int(round(amount))
    if currency == "HUF":
        return f"{whole:,}".replace(",", ".") + " Ft"
    if currency == "CZK":
        return f"{whole:,}".replace(",", ".") + " Kč"
    if currency == "PLN":
        return f"{whole:,}".replace(",", " ") + " zł"
    if currency == "RON":
        return f"{whole:,}".replace(",", ".") + " lei"
    return f"{whole} €"


def tags_html(tags: list[str]) -> str:
    return "".join(f'<span class="tag">{html_lib.escape(t)}</span>' for t in tags)


def compare_rows_html(rows: list[tuple[str, str, str]], price_fmt: str) -> str:
    out = []
    for label, basic, win in rows:
        win_f = win.format(price=price_fmt)
        out.append(
            f"<tr><td>{html_lib.escape(label)}</td>"
            f"<td>{html_lib.escape(basic)}</td>"
            f'<td class="win">{html_lib.escape(win_f)}</td></tr>'
        )
    return "\n    ".join(out)


def kit_items_html(items: list[str]) -> str:
    return "\n        ".join(f"<li>{item}</li>" for item in items)


def faqs_html(faqs: list[tuple[str, str]]) -> str:
    blocks = []
    for q, a in faqs:
        blocks.append(
            f'<div class="faq-item"><button class="faq-q" type="button">'
            f'<span>{html_lib.escape(q)}</span><span class="arrow">▾</span></button>\n'
            f'    <div class="faq-a"><p>{a}</p></div></div>'
        )
    return "\n  ".join(blocks)


def esc_js(s: str) -> str:
    return s.replace("\\", "\\\\").replace("'", "\\'")


def render_order_form(offer_id: str, geo: str, slug: str, t: dict, forms_mod) -> str:
    net = forms_mod.FORMS[offer_id]
    layout = net.get("fields", "full")
    if layout == "ro":
        fields = f"""        <label for="name">{t['label_name']}</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="{html_lib.escape(t['ph_name'])}" required><br>
        <label for="street-address">{t['label_addr']}</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="{html_lib.escape(t['ph_addr'])}" required><br>
        <label for="tel">{t['label_tel']}</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="{html_lib.escape(t['ph_tel'])}" required><br>"""
    else:
        fields = f"""        <label for="name">{t['label_name']}</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="{html_lib.escape(t['ph_name'])}" required><br>
        <label for="tel">{t['label_tel']}</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="{html_lib.escape(t['ph_tel'])}" required><br>
        <label for="street-address">{t['label_addr']}</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="{html_lib.escape(t['ph_addr'])}" required><br>
        <label for="postal-code">{t['label_postal']}</label>
        <input id="postal-code" type="text" name="postal-code" autocomplete="postal-code" placeholder="{html_lib.escape(t['ph_postal'])}" required><br>
        <label for="address-level2">{t['label_city']}</label>
        <input id="address-level2" type="text" name="address-level2" autocomplete="address-level2" placeholder="{html_lib.escape(t['ph_city'])}"><br>"""

    return f"""      <form class="tm-order-form order-form" action="{forms_mod.ACTION}" method="post">
{fields}
        <input name="uid" type="hidden" value="{forms_mod.UID}">
        <input name="offer" type="hidden" value="{offer_id}">
        <input name="lp" type="hidden" value="{net['lp']}">
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/{geo}/{slug}/thank-you.html">
        <input name="webhook" type="hidden" value="{forms_mod.WEBHOOK}">
        <input name="_key" type="hidden" value="{net['key']}">
        <div style="margin-top:10px;text-align:center">
          <button name="submit" type="submit">{t['cta_submit']}</button>
        </div>
        <p class="form-note">{t['form_note']}</p>
        <script src="{forms_mod.SCRIPT}" async></script>
      </form>"""


def render_landing(offer_id: str, cfg: dict, t: dict, forms_mod) -> str:
    geo = cfg["geo"]
    slug = f"dustro-{offer_id}"
    was = fmt_price(was_price(cfg["price"]), cfg["currency"])
    now = fmt_price(cfg["price"], cfg["currency"])
    live = t["live"]
    live_init = live.replace("{n}", "36")
    price_js = cfg["price"]
    order_form = render_order_form(offer_id, geo, slug, t, forms_mod)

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
<title>{t['title']}</title>
<meta name="description" content="{html_lib.escape(t['description'])}">
<meta name="contact" content="info@shopbrelon.com">
<meta name="theme-color" content="#14181f">
<link rel="canonical" href="https://shopbrelon.com/{geo}/{slug}/landing.html">
<meta property="og:type" content="product">
<meta property="og:title" content="{html_lib.escape(t['title'])}">
<meta property="og:description" content="{html_lib.escape(t['og_desc'])}">
<meta property="og:image" content="https://shopbrelon.com/assets/img/products/dustro/hero.png?v=2">
<meta property="og:url" content="https://shopbrelon.com/{geo}/{slug}/landing.html">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/glacierair-landing.css">
<link as="image" fetchpriority="high" href="/assets/img/products/dustro/hero.png?v=2" rel="preload">
{COMPARE_CSS}
<script>
window.SITE_CONFIG = {{
  GEO: '{geo}',
  PRODUCT_SLUG: '{slug}',
  CURRENCY: '{cfg['currency']}',
  PRICE: {price_js},
  OFFER_NAME: 'Dustro {offer_id}',
  LP_ID: '{geo}-{offer_id}',
  FORM_ENDPOINT: 'https://TODO-network-endpoint.com/api/lead',
  SUBMITTING_LABEL: '{esc_js(t['submitting'])}',
  COOKIE_TEXT: '{esc_js(t['cookie_text'])}',
  COOKIE_ACCEPT: '{esc_js(t['cookie_accept'])}',
  COOKIE_LEARN: '{esc_js(t['cookie_learn'])}'
}};
</script>
<script src="/assets/js/tracking.js" defer></script>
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
    <h1>{t['h1_before']}<br>{t['h1_after']}<span class="hl">Dustro™</span></h1>
    <p class="lead">{t['lead']}</p>
    <div class="hero-image hero-image-mobile-only">
      <img decoding="async" src="/assets/img/products/dustro/hero.png?v=2" alt="{html_lib.escape(t['hero_alt'])}" width="1024" height="1024" loading="eager" fetchpriority="high" onerror="this.src='/assets/img/placeholder.svg'">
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
    <img decoding="async" src="/assets/img/products/dustro/hero.png?v=2" alt="{html_lib.escape(t['hero_alt'])}" width="1024" height="1024" loading="eager" fetchpriority="high" onerror="this.src='/assets/img/placeholder.svg'">
  </div>
</section>

<div class="wrap">
  <div class="feature-row">
    <div class="feature-item"><div class="ico">🌀</div><h4>{t['feat1_h']}</h4><p>{t['feat1_p']}</p></div>
    <div class="feature-item"><div class="ico">📡</div><h4>{t['feat2_h']}</h4><p>{t['feat2_p']}</p></div>
    <div class="feature-item"><div class="ico">💨</div><h4>{t['feat3_h']}</h4><p>{t['feat3_p']}</p></div>
    <div class="feature-item"><div class="ico">💳</div><h4>{t['feat4_h']}</h4><p>{t['feat4_p']}</p></div>
  </div>
</div>

<section class="order-section" id="order-form">
  <div class="wrap">
    <div class="urgency-strip">
      <div class="countdown-row">
        <div class="countdown-label">{t['countdown_label']}</div>
        <div class="countdown-timer" id="countdownTimer">
          <div class="box"><div class="num" id="cd-h">00</div><div class="lbl">{t['cd_h']}</div></div>
          <div class="sep">:</div>
          <div class="box"><div class="num" id="cd-m">14</div><div class="lbl">{t['cd_m']}</div></div>
          <div class="sep">:</div>
          <div class="box"><div class="num" id="cd-s">59</div><div class="lbl">{t['cd_s']}</div></div>
        </div>
      </div>
      <div class="stock-row">
        <div class="stock-label"><span class="left">{t['stock_left']}</span><span class="right">{t['stock_right']}</span></div>
        <div class="stock-bar"><div class="stock-bar-fill" style="width:88%"></div></div>
      </div>
      <div class="live-row">
        <span class="dot"></span>
        <span id="liveCount" data-live="{html_lib.escape(live)}">{live_init}</span>
      </div>
    </div>

    <div class="order-card">
      <h2>{t['order_h2']}</h2>
      <p>{t['order_p']}</p>
{order_form}
    </div>
  </div>
</section>

<section class="why-block wrap">
  <div class="why-grid">
    <div class="why-img"><img decoding="async" src="/assets/img/products/dustro/desc-1.png?v=3" alt="{html_lib.escape(t['why1_alt'])}" loading="lazy" onerror="this.src='/assets/img/placeholder.svg'"></div>
    <div>
      <div class="num-eyebrow">{t['why1_eyebrow']}</div>
      <h3>{t['why1_h3']}</h3>
      <div class="tag-row">{tags_html(t['why1_tags'])}</div>
      <p>{t['why1_p']}</p>
      <p class="italic">{t['why1_italic']}</p>
    </div>
  </div>
</section>

<section class="why-block wrap">
  <div class="why-grid">
    <div class="why-img">
      <video width="1024" height="1024" autoplay muted loop playsinline preload="metadata" poster="/assets/img/products/dustro/desc-2.png?v=2" aria-label="{html_lib.escape(t['why2_aria'])}">
        <source src="/assets/img/products/dustro/desc-2.mp4?v=1" type="video/mp4">
      </video>
    </div>
    <div>
      <div class="num-eyebrow">{t['why2_eyebrow']}</div>
      <h3>{t['why2_h3']}</h3>
      <div class="tag-row">{tags_html(t['why2_tags'])}</div>
      <p>{t['why2_p']}</p>
      <p class="italic">{t['why2_italic']}</p>
    </div>
  </div>
</section>

<section class="why-block wrap" style="border-bottom:none;">
  <div class="why-grid">
    <div class="why-img"><img decoding="async" src="/assets/img/products/dustro/desc-3.png?v=2" alt="{html_lib.escape(t['why3_alt'])}" loading="lazy" onerror="this.src='/assets/img/placeholder.svg'"></div>
    <div>
      <div class="num-eyebrow">{t['why3_eyebrow']}</div>
      <h3>{t['why3_h3']}</h3>
      <div class="tag-row">{tags_html(t['why3_tags'])}</div>
      <p>{t['why3_p']}</p>
      <p class="italic">{t['why3_italic']}</p>
    </div>
  </div>
</section>

<section class="compare">
  <div class="compare__inner">
  <div class="section-label">{t['compare_label']}</div>
  <h2>{t['compare_h2']}</h2>
  <table>
    <tr><th></th><th>{html_lib.escape(t['compare_col_old'])}</th><th class="highlight">Dustro™</th></tr>
    {compare_rows_html(t['compare_rows'], now)}
  </table>
  </div>
</section>

<section class="testimonials">
  <div class="wrap">
    <div class="section-heading">
      <span class="eyebrow">{t['reviews_eyebrow']}</span>
      <h2>{t['reviews_h2']}</h2>
    </div>
    <div class="t-grid">
      <div class="testimonial">
        <img decoding="async" class="t-photo" src="/assets/img/reviews/dustro/review-1.png?v=2" alt="{html_lib.escape(t['rev1_alt'])}" loading="lazy" onerror="this.src='/assets/img/placeholder.svg'">
        <div class="t-body">
          <div class="stars">★★★★★</div>
          <h4>{t['rev1_h']}</h4>
          <p>{t['rev1_p']}</p>
          <div class="author-row"><div class="author">{html_lib.escape(t['rev1_author'])}</div></div>
        </div>
      </div>
      <div class="testimonial">
        <img decoding="async" class="t-photo" src="/assets/img/reviews/dustro/review-2.png?v=2" alt="{html_lib.escape(t['rev2_alt'])}" loading="lazy" onerror="this.src='/assets/img/placeholder.svg'">
        <div class="t-body">
          <div class="stars">★★★★★</div>
          <h4>{t['rev2_h']}</h4>
          <p>{t['rev2_p']}</p>
          <div class="author-row"><div class="author">{html_lib.escape(t['rev2_author'])}</div></div>
        </div>
      </div>
      <div class="testimonial">
        <img decoding="async" class="t-photo" src="/assets/img/reviews/dustro/review-3.png?v=4" alt="{html_lib.escape(t['rev3_alt'])}" loading="lazy" onerror="this.src='/assets/img/placeholder.svg'">
        <div class="t-body">
          <div class="stars">★★★★★</div>
          <h4>{t['rev3_h']}</h4>
          <p>{t['rev3_p']}</p>
          <div class="author-row"><div class="author">{html_lib.escape(t['rev3_author'])}</div></div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="kit-section wrap">
  <div class="section-heading">
    <span class="eyebrow">{t['kit_eyebrow']}</span>
    <h2>{t['kit_h2']}</h2>
  </div>
  <div class="kit-box">
    <img decoding="async" src="/assets/img/products/dustro/kit.png?v=3" alt="{html_lib.escape(t['kit_alt'])}" loading="lazy" onerror="this.src='/assets/img/placeholder.svg'">
    <div class="kit-content">
      <div class="price-block" style="margin-bottom:16px;">
        <span class="was">{was}</span>
        <span class="now">{now}</span>
        <span class="pct">-70%</span>
      </div>
      <ul>
        {kit_items_html(t['kit_items'])}
      </ul>
      <a href="#order-form" class="cta-btn">{t['cta']}</a>
    </div>
  </div>
</section>

<section class="faq wrap">
  <div class="section-heading">
    <span class="eyebrow">{t['faq_eyebrow']}</span>
    <h2>{t['faq_h2']}</h2>
  </div>
  {faqs_html(t['faqs'])}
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
        <h4 class="site-footer__heading">{t['footer_info']}</h4>
        <ul class="site-footer__list">
          <li><a href="/{geo}/about-us.html">{t['footer_about']}</a></li>
          <li><a href="/{geo}/contact-us.html">{t['footer_contact_link']}</a></li>
          <li><a href="/{geo}/privacy-policy.html">{t['footer_privacy']}</a></li>
          <li><a href="/{geo}/terms-conditions.html">{t['footer_terms']}</a></li>
          <li><a href="/{geo}/cookie-policy.html">{t['footer_cookie']}</a></li>
          <li><a href="/{geo}/shipping-policy.html">{t['footer_shipping']}</a></li>
          <li><a href="/{geo}/refund-policy.html">{t['footer_refund']}</a></li>
        </ul>
      </div>
      <div>
        <h4 class="site-footer__heading">{t['footer_contact']}</h4>
        <ul class="site-footer__list">
          <li><strong>The Media Scalers LTD</strong></li>
          <li>Agiou Andreou, 3, Pallouriotissa</li>
          <li>Lefkosia 1040</li>
          <li>Cyprus</li>
          <li><a href="mailto:info@shopbrelon.com">info@shopbrelon.com</a></li>
        </ul>
      </div>
    </div>
    <div class="site-footer__bottom">
      © <span data-year>2026</span> <strong>The Media Scalers LTD</strong> — {t['footer_rights']}
      <a href="/">shopbrelon.com</a>
    </div>
  </div>
</footer>

<script src="/assets/js/glacierair-landing.js" defer></script>
<script>
  document.querySelectorAll('[data-year]').forEach(function (el) {{
    el.textContent = String(new Date().getFullYear());
  }});
</script>
</body>
</html>
"""


def render_index(geo: str, slug: str, lang: str) -> str:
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
<link rel="canonical" href="https://shopbrelon.com{path}">
</head>
<body>
<p><a href="{path}">Dustro™</a></p>
</body>
</html>
"""


def render_thank_you(offer_id: str, cfg: dict, t: dict) -> str:
    geo = cfg["geo"]
    slug = f"dustro-{offer_id}"
    price = cfg["price"]
    currency = cfg["currency"]
    # reuse styles from EN dustro thank-you via reading file once
    style = THANKYOU_STYLE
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
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html_lib.escape(t['ty_title'])}</title>
<meta name="description" content="{html_lib.escape(t['ty_description'])}">
<meta name="contact" content="info@shopbrelon.com">
<meta name="theme-color" content="#16a34a">
<meta name="robots" content="noindex, nofollow">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800;900&display=swap">
<link rel="stylesheet" href="/assets/css/variables.css">
<link rel="stylesheet" href="/assets/css/reset.css">
<link rel="stylesheet" href="/assets/css/components.css">

<style>
{style}
</style>

<script>
window.SITE_CONFIG = {{
  GEO: '{geo}',
  PRODUCT_SLUG: '{slug}',
  CURRENCY: '{currency}',
  PRICE: {price},
  META_PIXEL_ID: '',
  GOOGLE_TAG_ID: '',
  GOOGLE_ADS_CONVERSION_ID: '',
  TY_CONVERSION_LABEL: '',
  COOKIE_TEXT: '{esc_js(t['cookie_text'])}',
  COOKIE_ACCEPT: '{esc_js(t['cookie_accept'])}',
  COOKIE_LEARN: '{esc_js(t['cookie_learn'])}'
}};
</script>
<script src="/assets/js/tracking.js" defer></script>
<script src="/assets/js/main.js" defer></script>
<script>
window.addEventListener('load', function () {{
  if (window.trackPurchase) window.trackPurchase({price}, '{currency}');
}});
</script>
</head>
<body>

<header class="site-header">
  <div class="site-header__inner">
    <a href="/" class="site-logo" aria-label="shopbrelon home">
      <span class="site-logo__text"><span class="site-logo__text-primary">shopbrelon</span><span class="site-logo__text-accent">.com</span></span>
    </a>
  </div>
</header>

<main class="ty-page">

  <div class="ty-check" aria-hidden="true">✓</div>

  <h1 class="ty-headline">{t['ty_headline']}</h1>
  <p class="ty-subhead">{t['ty_subhead']}</p>

  <figure class="ty-hero">
    <img src="/assets/img/site/thank_you_draftin.png" alt="{html_lib.escape(t['ty_hero_alt'])}" width="2848" height="1331" loading="lazy" decoding="async">
  </figure>

  <section class="ty-action">
    <div class="ty-action__eyebrow">{t['ty_action_eyebrow']}</div>
    <h2 class="ty-action__title">{t['ty_action_title']}</h2>
    <p class="ty-action__body">{t['ty_action_body']}</p>
    <p class="ty-action__warning">{t['ty_action_warning']}</p>
  </section>

  <section class="ty-box">
    <div class="ty-box__header">{t['ty_hours_header']}</div>
    <div class="ty-box__body">
      <div class="ty-hours-line">{t['ty_hours_line']}</div>
    </div>
  </section>

  <section class="ty-box">
    <div class="ty-box__header">{t['ty_next_header']}</div>
    <div class="ty-box__body">
      <ol class="ty-steps-list">
        <li>{t['ty_step1']}</li>
        <li>{t['ty_step2']}</li>
        <li>{t['ty_step3']}</li>
      </ol>
    </div>
  </section>

  <div class="ty-trust">
    <span class="ty-trust__badge">{t['ty_badge_cod']}</span>
    <span class="ty-trust__badge">{t['ty_badge_warranty']}</span>
    <span class="ty-trust__badge">{t['ty_badge_ssl']}</span>
  </div>

</main>

<footer class="site-footer"><div class="container">
  <div class="site-footer__grid">
    <div>
      <a href="/" class="site-logo">
        <span class="site-logo__text" style="display:inline"><span class="site-logo__text-primary">shopbrelon</span><span class="site-logo__text-accent">.com</span></span>
      </a>
    
        <p class="site-footer__blurb">Some images on this site were created or edited with AI and are for illustration only. They may not accurately reflect the product's appearance, dimensions, colors, features, or performance.</p></div>
    <div>
      <h4 class="site-footer__heading">{t['footer_info']}</h4>
      <ul class="site-footer__list">
        <li><a href="/{geo}/about-us.html">{t['footer_about']}</a></li>
        <li><a href="/{geo}/contact-us.html">{t['footer_contact_link']}</a></li>
        <li><a href="/{geo}/privacy-policy.html">{t['footer_privacy']}</a></li>
        <li><a href="/{geo}/terms-conditions.html">{t['footer_terms']}</a></li>
        <li><a href="/{geo}/cookie-policy.html">{t['footer_cookie']}</a></li>
        <li><a href="/{geo}/shipping-policy.html">{t['footer_shipping']}</a></li>
        <li><a href="/{geo}/refund-policy.html">{t['footer_refund']}</a></li>
      </ul>
    </div>
    <div>
      <h4 class="site-footer__heading">{t['footer_contact']}</h4>
      <ul class="site-footer__list">
        <li><strong>The Media Scalers LTD</strong></li>
        <li>Agiou Andreou, 3, Pallouriotissa, Lefkosia 1040, Cyprus</li>
        <li><a href="mailto:info@shopbrelon.com">info@shopbrelon.com</a></li>
      </ul>
    </div>
  </div>
  <div class="site-footer__bottom">© <span data-year>2026</span> <strong>The Media Scalers LTD</strong> — {t['footer_rights']} <a href="/">shopbrelon.com</a></div>
</div></footer>

<!-- Event snippet for CONVERSIONI ACC - 1217 - MARYNA conversion page -->
<script>
  gtag('event', 'conversion', {{
      'send_to': 'AW-18460426465/y8WRCJmyucQdEOGBz-JE',
      'value': 15.0,
      'currency': 'USD',
      'transaction_id': ''
      // 'new_customer': true /* calculate dynamically, populate with true/false */,
  }});
</script>

</body>
</html>
"""


THANKYOU_STYLE = """
body { background: #f8fafc; }

.ty-page {
  max-width: 540px;
  margin: 0 auto;
  padding: 1.5rem 1rem 3rem;
}

.ty-check {
  width: 64px;
  height: 64px;
  border-radius: 9999px;
  background: #fff;
  border: 2px solid var(--color-primary);
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 1rem auto 1.5rem;
  font-size: 2rem;
  color: var(--color-primary);
  font-weight: 800;
  box-shadow: 0 4px 12px -4px rgba(22,163,74,0.25);
}

.ty-headline {
  font-size: 1.625rem;
  font-weight: 800;
  line-height: 1.2;
  text-align: center;
  margin-bottom: 0.875rem;
  letter-spacing: -0.02em;
}
.ty-subhead {
  text-align: center;
  color: var(--color-text-muted);
  font-size: 1rem;
  line-height: 1.5;
  margin-bottom: 1.5rem;
  max-width: 440px;
  margin-left: auto;
  margin-right: auto;
}
@media (min-width: 480px) { .ty-headline { font-size: 1.875rem; } }

.ty-hero {
  border-radius: 0.75rem;
  overflow: hidden;
  aspect-ratio: 2848 / 1331;
  background: var(--color-bg-alt);
  margin-bottom: 1.5rem;
  box-shadow: 0 4px 16px -8px rgba(0,0,0,0.15);
}
.ty-hero img { width: 100%; height: 100%; object-fit: cover; object-position: center; display: block; }

.ty-action {
  background: #fef9e7;
  border: 1.5px solid #f5d07a;
  border-radius: 0.75rem;
  padding: 1.25rem 1.25rem 1.5rem;
  margin-bottom: 1rem;
}
.ty-action__eyebrow {
  font-size: 0.7rem;
  font-weight: 800;
  letter-spacing: 0.15em;
  text-transform: uppercase;
  color: #92400e;
  margin-bottom: 0.625rem;
  text-align: center;
}
.ty-action__title {
  font-size: 1.25rem;
  font-weight: 800;
  text-align: center;
  margin-bottom: 0.625rem;
  color: var(--color-text);
}
.ty-action__body {
  text-align: center;
  color: var(--color-text-muted);
  font-size: 0.95rem;
  line-height: 1.5;
  margin-bottom: 0.75rem;
}
.ty-action__warning {
  text-align: center;
  color: var(--color-urgency);
  font-weight: 700;
  font-size: 0.9rem;
  line-height: 1.45;
}

.ty-box {
  background: #fff;
  border: 1px solid var(--color-border);
  border-radius: 0.5rem;
  margin-bottom: 0.75rem;
  overflow: hidden;
}
.ty-box__header {
  padding: 0.625rem 1rem;
  background: #f8fafc;
  border-bottom: 1px solid var(--color-border);
  font-size: 0.7rem;
  font-weight: 800;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--color-text-muted);
  display: flex;
  align-items: center;
  gap: 0.5rem;
}
.ty-box__body {
  padding: 0.75rem 1rem;
  font-size: 0.95rem;
}

.ty-hours-line {
  font-size: 0.95rem;
  color: var(--color-text);
}
.ty-hours-line strong { font-weight: 700; }

.ty-steps-list {
  list-style: none;
  padding: 0;
  margin: 0;
  counter-reset: ty-step;
}
.ty-steps-list li {
  display: flex;
  gap: 0.625rem;
  padding: 0.625rem 0;
  border-bottom: 1px solid var(--color-border);
  font-size: 0.9rem;
  line-height: 1.45;
  counter-increment: ty-step;
}
.ty-steps-list li:last-child { border-bottom: none; padding-bottom: 0; }
.ty-steps-list li::before {
  content: counter(ty-step) ".";
  font-weight: 800;
  color: var(--color-primary);
  flex-shrink: 0;
  min-width: 1.25rem;
}

.ty-trust {
  display: flex;
  gap: 0.5rem;
  flex-wrap: wrap;
  justify-content: center;
  margin-top: 1.25rem;
}
.ty-trust__badge {
  background: #fff;
  border: 1px solid var(--color-border);
  border-radius: 9999px;
  padding: 0.4rem 0.875rem;
  font-size: 0.75rem;
  font-weight: 600;
  color: var(--color-text-muted);
  white-space: nowrap;
}
""".strip()


def update_sitemap(paths: list[str]) -> None:
    sitemap = ROOT / "sitemap.xml"
    text = sitemap.read_text(encoding="utf-8")
    marker = "</urlset>"
    if marker not in text:
        raise SystemExit("sitemap.xml missing </urlset>")
    existing = set()
    for p in paths:
        loc = f"https://shopbrelon.com/{p}"
        existing.add(loc)
        if loc in text:
            continue
        entry = (
            f'  <url><loc>{loc}</loc><lastmod>2026-08-12</lastmod>'
            f"<changefreq>weekly</changefreq><priority>0.95</priority></url>\n"
        )
        text = text.replace(marker, entry + marker)
    sitemap.write_text(text, encoding="utf-8")


def main() -> None:
    translations = load_translations()
    forms_mod = load_forms()
    written = []
    for offer_id, cfg in GEOS.items():
        t = translations[cfg["tr"]]
        slug = f"dustro-{offer_id}"
        out_dir = ROOT / cfg["geo"] / slug
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "landing.html").write_text(
            render_landing(offer_id, cfg, t, forms_mod), encoding="utf-8"
        )
        (out_dir / "thank-you.html").write_text(render_thank_you(offer_id, cfg, t), encoding="utf-8")
        (out_dir / "index.html").write_text(render_index(cfg["geo"], slug, cfg["lang"]), encoding="utf-8")
        written.append(f"{cfg['geo']}/{slug}/landing.html")
        net = forms_mod.FORMS[offer_id]
        print(
            f"OK {cfg['geo']}/{slug} → {fmt_price(cfg['price'], cfg['currency'])} "
            f"lp={net['lp']} fields={net['fields']}"
        )
    update_sitemap(written)
    print(f"Generated {len(written)} landings + sitemap")


if __name__ == "__main__":
    main()
