#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate Fresha landings + thank-you pages for campaign geos."""
from __future__ import annotations

import html as html_lib
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

GEOS = {
    "3431": {
        "geo": "hu",
        "lang": "hu",
        "tr": "hu",
        "price": 39900,
        "currency": "HUF",
        "hour_cost": "40 Ft/óra",
        "gift_value": "7.500 Ft",
    },
    "3587": {
        "geo": "es",
        "lang": "es",
        "tr": "es",
        "price": 79,
        "currency": "EUR",
        "hour_cost": "0,10 €/hora",
        "gift_value": "19 €",
    },
    "3588": {
        "geo": "pt",
        "lang": "pt",
        "tr": "pt",
        "price": 89,
        "currency": "EUR",
        "hour_cost": "0,10 €/hora",
        "gift_value": "19 €",
    },
    "3589": {
        "geo": "sk",
        "lang": "sk",
        "tr": "sk",
        "price": 69,
        "currency": "EUR",
        "hour_cost": "0,10 €/hodinu",
        "gift_value": "19 €",
    },
    "3590": {
        "geo": "cz",
        "lang": "cs",
        "tr": "cz",
        "price": 1799,
        "currency": "CZK",
        "hour_cost": "2,50 Kč/hodinu",
        "gift_value": "470 Kč",
    },
    "4241": {
        "geo": "lv",
        "lang": "lv",
        "tr": "lv",
        "price": 89,
        "currency": "EUR",
        "hour_cost": "0,10 €/stundā",
        "gift_value": "19 €",
    },
}


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def was_price(now: float) -> float:
    return round(now / 0.3)


def fmt_price(amount: float, currency: str) -> str:
    if currency == "CZK":
        whole = int(round(amount))
        whole_s = f"{whole:,}".replace(",", ".")
        return f"{whole_s} Kč"
    if currency == "HUF":
        whole = int(round(amount))
        whole_s = f"{whole:,}".replace(",", ".")
        return f"{whole_s} Ft"
    # EUR — whole euros like existing Fresha pages
    whole = int(round(amount))
    return f"{whole} €"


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


def tags_html(tags: list[str]) -> str:
    return "".join(f'<span class="tag">{html_lib.escape(t)}</span>' for t in tags)


def compare_rows_html(rows: list[tuple[str, str, str]]) -> str:
    out = []
    for label, basic, win in rows:
        out.append(
            f"<tr><td>{html_lib.escape(label)}</td>"
            f"<td>{html_lib.escape(basic)}</td>"
            f'<td class="win">{html_lib.escape(win)}</td></tr>'
        )
    return "\n    ".join(out)


def kit_items_html(items: list[str], gift_value: str) -> str:
    lines = []
    for item in items:
        lines.append(f"<li>{item.format(gift_value=gift_value)}</li>")
    return "\n        ".join(lines)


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


def render_landing(offer_id: str, cfg: dict, t: dict, forms_mod) -> str:
    geo = cfg["geo"]
    slug = f"fresha-{offer_id}"
    was = fmt_price(was_price(cfg["price"]), cfg["currency"])
    now = fmt_price(cfg["price"], cfg["currency"])
    net = forms_mod.FORMS.get(offer_id, {"lp": "TODO", "key": "TODO"})
    h1_hl = t["h1_hl"].format(hour_cost=cfg["hour_cost"])
    live = t["live"]
    live_init = live.replace("{n}", "16")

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
<meta property="og:image" content="https://shopbrelon.com/assets/img/products/fresha/hero.png?v=2">
<meta property="og:url" content="https://shopbrelon.com/{geo}/{slug}/landing.html">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/glacierair-landing.css">
{COMPARE_CSS}
<script>
window.SITE_CONFIG = {{
  GEO: '{geo}',
  PRODUCT_SLUG: '{slug}',
  CURRENCY: '{cfg['currency']}',
  PRICE: {cfg['price']},
  OFFER_NAME: 'Fresha {offer_id}',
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
    <h1>{t['h1_before']}<span class="hl">{h1_hl}</span></h1>
    <p class="lead">{t['lead']}</p>
    <div class="hero-image hero-image-mobile-only">
      <img decoding="async" src="/assets/img/products/fresha/hero.png?v=2" alt="{html_lib.escape(t['hero_alt'])}" width="560" height="560" loading="eager" fetchpriority="high">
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
    <img decoding="async" src="/assets/img/products/fresha/hero.png?v=2" alt="{html_lib.escape(t['hero_alt'])}" width="560" height="560" loading="eager" fetchpriority="high">
  </div>
</section>

<div class="wrap">
  <div class="feature-row">
    <div class="feature-item"><div class="ico">🚚</div><h4>{t['feat1_h']}</h4><p>{t['feat1_p']}</p></div>
    <div class="feature-item"><div class="ico">💳</div><h4>{t['feat2_h']}</h4><p>{t['feat2_p']}</p></div>
    <div class="feature-item"><div class="ico">🛡️</div><h4>{t['feat3_h']}</h4><p>{t['feat3_p']}</p></div>
    <div class="feature-item"><div class="ico">↩️</div><h4>{t['feat4_h']}</h4><p>{t['feat4_p']}</p></div>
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
        <div class="stock-bar"><div class="stock-bar-fill" style="width:92%"></div></div>
      </div>
      <div class="live-row">
        <span class="dot"></span>
        <span id="liveCount" data-live="{html_lib.escape(live)}">{live_init}</span>
      </div>
    </div>

    <div class="order-card">
      <h2>{t['order_h2']}</h2>
      <p>{t['order_p']}</p>
      <form class="tm-order-form order-form" action="{forms_mod.ACTION}" method="post">
        <label for="name">{t['label_name']}</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="{html_lib.escape(t['ph_name'])}" required><br>
        <label for="tel">{t['label_tel']}</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="{html_lib.escape(t['ph_tel'])}" required><br>
        <label for="street-address">{t['label_addr']}</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="{html_lib.escape(t['ph_addr'])}" required><br>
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
      </form>
    </div>
  </div>
</section>

<section class="why-block wrap">
  <div class="why-grid">
    <div class="why-img"><img decoding="async" src="/assets/img/products/fresha/desc-1.png?v=2" alt="{html_lib.escape(t['why1_alt'])}" loading="lazy"></div>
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
    <div class="why-img"><img decoding="async" src="/assets/img/products/fresha/desc-2.png?v=3" alt="{html_lib.escape(t['why2_alt'])}" loading="lazy"></div>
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
    <div class="why-img"><img decoding="async" src="/assets/img/products/fresha/desc-3.png?v=2" alt="{html_lib.escape(t['why3_alt'])}" loading="lazy"></div>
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
    <tr><th></th><th>{html_lib.escape(t['compare_col_basic'])}</th><th class="highlight">Fresha™</th></tr>
    {compare_rows_html(t['compare_rows'])}
  </table>
  </div>
</section>

<section class="testimonials">
  <div class="wrap">
    <div class="section-heading">
      <h2>{t['reviews_h2']}</h2>
    </div>
    <div class="t-grid">
      <div class="testimonial">
        <img decoding="async" class="t-photo" src="/assets/img/reviews/fresha/review-1.png?v=2" alt="{html_lib.escape(t['hero_alt'])}" loading="lazy">
        <div class="t-body">
          <div class="stars">★★★★★</div>
          <h4>{t['rev1_h']}</h4>
          <p>{t['rev1_p']}</p>
          <div class="author-row">
            <div class="author">{html_lib.escape(t['rev1_author'])}</div>
          </div>
        </div>
      </div>
      <div class="testimonial">
        <img decoding="async" class="t-photo" src="/assets/img/reviews/fresha/review-2.png?v=2" alt="{html_lib.escape(t['hero_alt'])}" loading="lazy">
        <div class="t-body">
          <div class="stars">★★★★★</div>
          <h4>{t['rev2_h']}</h4>
          <p>{t['rev2_p']}</p>
          <div class="author-row">
            <div class="author">{html_lib.escape(t['rev2_author'])}</div>
          </div>
        </div>
      </div>
      <div class="testimonial">
        <img decoding="async" class="t-photo" src="/assets/img/reviews/fresha/review-3.png?v=2" alt="{html_lib.escape(t['hero_alt'])}" loading="lazy">
        <div class="t-body">
          <div class="stars">★★★★★</div>
          <h4>{t['rev3_h']}</h4>
          <p>{t['rev3_p']}</p>
          <div class="author-row">
            <div class="author">{html_lib.escape(t['rev3_author'])}</div>
          </div>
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
    <img decoding="async" src="/assets/img/products/fresha/kit.png?v=3" alt="{html_lib.escape(t['kit_alt'])}" loading="lazy">
    <div class="kit-content">
      <div class="price-block" style="margin-bottom:16px;">
        <span class="was">{was}</span>
        <span class="now">{now}</span>
        <span class="pct">-70%</span>
      </div>
      <ul>
        {kit_items_html(t['kit_items'], cfg['gift_value'])}
      </ul>
      <a href="#order-form" class="cta-btn">{t['cta']}</a>
    </div>
  </div>
</section>

<section class="faq wrap">
  <div class="section-heading">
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
          <li>Agiou Andreou, 3, Pallouriotissa</li>
          <li>Lefkosia 1040</li>
          <li>Cyprus</li>
          <li><a href="mailto:info@shopbrelon.com">info@shopbrelon.com</a></li>
        </ul>
      </div>
    </div>
    <div class="site-footer__bottom">
      © <span data-year>2026</span> <strong>The Media Scalers LTD</strong> — {t['rights']}.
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


def render_index(lang: str, geo: str, slug: str) -> str:
    return f"""<!DOCTYPE html>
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
<p><a href="/{geo}/{slug}/landing.html">Fresha™</a></p>
</body>
</html>
"""


def render_thank_you(offer_id: str, cfg: dict, t: dict, forms_mod, en_ty: str) -> str:
    """Clone EN thank-you shell and localize."""
    import re

    geo = cfg["geo"]
    slug = f"fresha-{offer_id}"
    cpa = forms_mod.CPA.get(offer_id, 16.0)
    html = en_ty
    html = html.replace('lang="en"', f'lang="{cfg["lang"]}"', 1)
    html = re.sub(r"<title>.*?</title>", f"<title>{t['ty_title']}</title>", html, count=1)
    html = re.sub(
        r'<meta name="description" content=".*?"\s*/?>',
        f'<meta name="description" content="{html_lib.escape(t["ty_desc"])}">',
        html,
        count=1,
    )
    html = html.replace("GEO: 'en'", f"GEO: '{geo}'")
    html = re.sub(r"PRODUCT_SLUG:\s*'[^']*'", f"PRODUCT_SLUG: '{slug}'", html)
    html = html.replace("CURRENCY: 'EUR'", f"CURRENCY: '{cfg['currency']}'")
    html = re.sub(r"PRICE:\s*79,?", f"PRICE: {cfg['price']},", html)
    html = re.sub(
        r"trackPurchase\([^)]+\)",
        f"trackPurchase({cfg['price']}, '{cfg['currency']}')",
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
        "If you don’t answer the call, the order will be cancelled automatically.",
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
    en_badges = ("🔒 Cash on delivery", "🛡️ 24-month warranty", "🔐 SSL protection")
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
    html = html.replace("/en/", f"/{geo}/")
    html = re.sub(r"'value':\s*[0-9.]+", f"'value': {cpa}", html)
    return html


def update_sitemap(offer_ids: list[str]) -> None:
    path = ROOT / "sitemap.xml"
    text = path.read_text(encoding="utf-8")
    entries = []
    for oid in offer_ids:
        cfg = GEOS[oid]
        geo = cfg["geo"]
        slug = f"fresha-{oid}"
        loc = f"https://shopbrelon.com/{geo}/{slug}/landing.html"
        if loc in text:
            continue
        entries.append(
            f'  <url><loc>{loc}</loc><lastmod>2026-08-11</lastmod>'
            f"<changefreq>weekly</changefreq><priority>0.95</priority></url>"
        )
    if not entries:
        return
    marker = "  <url><loc>https://shopbrelon.com/it/fresha/landing.html</loc>"
    if marker in text:
        text = text.replace(marker, "\n".join(entries) + "\n" + marker)
    else:
        text = text.replace("</urlset>", "\n".join(entries) + "\n</urlset>")
    path.write_text(text, encoding="utf-8")


def main(only: set[str] | None = None) -> None:
    i18n = load_module("_fresha_i18n", Path(__file__).with_name("_fresha_i18n.py"))
    forms = load_module("fresha_network_forms", Path(__file__).with_name("fresha_network_forms.py"))
    en_ty = (ROOT / "en/fresha/thank-you.html").read_text(encoding="utf-8")
    written = []

    for offer_id, cfg in GEOS.items():
        if only is not None and offer_id not in only:
            continue
        t = i18n.TRANSLATIONS[cfg["tr"]]
        geo = cfg["geo"]
        slug = f"fresha-{offer_id}"
        out = ROOT / geo / slug
        out.mkdir(parents=True, exist_ok=True)
        (out / "landing.html").write_text(render_landing(offer_id, cfg, t, forms), encoding="utf-8")
        (out / "index.html").write_text(
            render_index(cfg["lang"], geo, slug), encoding="utf-8"
        )
        (out / "thank-you.html").write_text(
            render_thank_you(offer_id, cfg, t, forms, en_ty), encoding="utf-8"
        )
        written.append(offer_id)
        print(f"Wrote {geo}/{slug}/ (#{offer_id}) — {fmt_price(cfg['price'], cfg['currency'])}")

    update_sitemap(written)


if __name__ == "__main__":
    import sys

    only = set(sys.argv[1:]) if len(sys.argv) > 1 else None
    main(only)
