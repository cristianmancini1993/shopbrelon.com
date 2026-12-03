#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate Skyvora landing + thank-you pages for campaign geos."""
from __future__ import annotations

import html as html_lib
import importlib.util
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SLUG = "skyvora"


def path_slug(offer_id: str) -> str:
    return f"{offer_id}-{SLUG}"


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
<p><a href="/{geo}/{slug}/landing.html">Skyvora™</a></p>
</body>
</html>
"""

GEOS = {
    "187": {"geo": "hr", "lang": "hr", "tr": "hr", "price": 69.99, "currency": "EUR"},
    "189": {"geo": "cz", "lang": "cs", "tr": "cs", "price": 1749, "currency": "CZK"},
    "186": {"geo": "hu", "lang": "hu", "tr": "hu", "price": 26999, "currency": "HUF"},
    "191": {"geo": "pl", "lang": "pl", "tr": "pl", "price": 299, "currency": "PLN"},
    "183": {"geo": "pt", "lang": "pt", "tr": "pt", "price": 79.99, "currency": "EUR"},
    "185": {"geo": "ro", "lang": "ro", "tr": "ro", "price": 349, "currency": "RON"},
    "190": {"geo": "sk", "lang": "sk", "tr": "sk", "price": 69.99, "currency": "EUR"},
    "188": {"geo": "si", "lang": "sl", "tr": "sl", "price": 69.99, "currency": "EUR"},
    "184": {"geo": "es", "lang": "es", "tr": "es", "price": 69.99, "currency": "EUR"},
}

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
    if abs(amount - round(amount)) < 0.01:
        whole = int(round(amount))
        return f"{whole} €"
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
            f'<span>{html_lib.escape(q)}</span><span class="arrow">▾</span></button>\n'
            f'    <div class="faq-a"><p>{a.format(now=now)}</p></div></div>'
        )
    return "\n  ".join(blocks)


def render_landing(offer_id: str, cfg: dict, t: dict, forms_mod) -> str:
    geo = cfg["geo"]
    slug = path_slug(offer_id)
    was = fmt_price(was_price(cfg["price"]), cfg["currency"])
    now = fmt_price(cfg["price"], cfg["currency"])
    net = forms_mod.FORMS.get(offer_id, {"lp": offer_id, "key": "TODO"})
    live_init = t["live_count_tpl"].format(n="15")
    order_h2 = t["order_h2_tpl"].format(price=now)
    reviews_html = ""
    for i, r in enumerate(t["reviews"], 1):
        reviews_html += f"""
      <div class="testimonial">
        <img decoding="async" class="t-photo" src="/assets/img/reviews/skyvora/review-{i}.webp" alt="Skyvora™ — {html_lib.escape(r['author_name'])}" loading="lazy">
        <div class="t-body">
          <div class="stars">★★★★★</div>
          <h4>{r['h4']}</h4>
          <p>{r['quote']}</p>
          <div class="author-row">
            <img class="avatar" src="/assets/img/reviews/skyvora/avatar-{i}.webp" alt="{html_lib.escape(r['author_name'])}" width="42" height="42" loading="lazy">
            <div class="author">{r['author_name']} — {r['author_label']}</div>
          </div>
        </div>
      </div>"""

    kit_items = "\n        ".join(f"<li>{item}</li>" for item in t["kit_items"])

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
<meta name="description" content="{html_lib.escape(t['meta_desc'])}">
<meta name="contact" content="info@shopbrelon.com">
<meta name="theme-color" content="#14181f">
<link rel="canonical" href="https://shopbrelon.com/{geo}/{slug}/landing.html">
<meta property="og:type" content="product">
<meta property="og:title" content="{html_lib.escape(t['title'])}">
<meta property="og:description" content="{html_lib.escape(t['meta_desc'][:160])}">
<meta property="og:image" content="https://shopbrelon.com/assets/img/products/skyvora/hero.webp">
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
  OFFER_NAME: 'Skyvora {offer_id}',
  LP_ID: '{geo}-{slug}',
  FORM_ENDPOINT: 'https://TODO-network-endpoint.com/api/lead',
  SUBMITTING_LABEL: '{esc_js(t['submitting_label'])}',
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
    <h1>{t['hero_h1']}<span class="hl">{t['hero_h1_hl']}</span></h1>
    <p class="lead">{t['hero_lead']}</p>
    <div class="hero-image hero-image-mobile-only">
      <img decoding="async" src="/assets/img/products/skyvora/hero.webp" alt="{html_lib.escape(t['hero_alt'])}" width="560" height="560" loading="eager" fetchpriority="high">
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
    <img decoding="async" src="/assets/img/products/skyvora/hero.webp" alt="{html_lib.escape(t['hero_alt'])}" width="560" height="560" loading="eager" fetchpriority="high">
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
        <div class="stock-bar"><div class="stock-bar-fill" style="width:92%"></div></div>
      </div>
      <div class="live-row">
        <span class="dot"></span>
        <span id="liveCount" data-live="{html_lib.escape(t['live_count_tpl'], quote=True)}">{live_init}</span>
      </div>
    </div>

    <div class="order-card">
      <h2>{order_h2}</h2>
      <p>{t['order_p']}</p>
      <form class="tm-order-form order-form" action="{forms_mod.ACTION}" method="post">
        <label for="name">{net['label_name']}</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="{html_lib.escape(net['ph_name'])}" required><br>
        <label for="tel">{net['label_phone']}</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="{html_lib.escape(net['ph_phone'])}" required><br>
        <label for="street-address">{net['label_address']}</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="{html_lib.escape(net['ph_address'])}" required><br>
        <input name="uid" type="hidden" value="{forms_mod.UID}">
        <input name="offer" type="hidden" value="{offer_id}">
        <input name="lp" type="hidden" value="{net['lp']}">
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/{geo}/{slug}/thank-you.html">
        <input name="webhook" type="hidden" value="{forms_mod.WEBHOOK}">
        <input name="_key" type="hidden" value="{net['key']}">
{forms_mod.FORM_TRACKING.format(submit_btn=net['submit_btn'], tmfp_script=forms_mod.TMFP_SCRIPT, form_script=forms_mod.SCRIPT)}
      </form>
      <p class="form-note">{t['form_note']}</p>
    </div>
  </div>
</section>

<section class="why-block wrap">
  <div class="why-grid">
    <div class="why-img"><video src="/assets/img/products/skyvora/desc-1.mp4" width="560" height="560" autoplay muted loop playsinline preload="metadata" poster="/assets/img/products/skyvora/hero.webp" aria-label="{html_lib.escape(t['hero_alt'])}" title="Skyvora™"></video></div>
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
    <div class="why-img"><img decoding="async" src="/assets/img/products/skyvora/desc-2.webp" alt="{html_lib.escape(t['why02_alt'])}" loading="lazy"></div>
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
    <div class="why-img"><img decoding="async" src="/assets/img/products/skyvora/desc-3.webp" alt="{html_lib.escape(t['why03_alt'])}" loading="lazy"></div>
    <div>
      <div class="num-eyebrow">{t['why03_eyebrow']}</div>
      <h3>{t['why03_h3']}</h3>
      <div class="tag-row">{tags_html(t['why03_tags'])}</div>
      <p>{t['why03_p']}</p>
      <p class="italic">{t['why03_italic']}</p>
    </div>
  </div>
</section>

<section class="compare">
  <div class="compare__inner">
  <div class="section-label">{t['compare_label']}</div>
  <h2>{t['compare_h2']}</h2>
  <table>
    <tr><th></th><th>{html_lib.escape(t['compare_traditional'])}</th><th class="highlight">Skyvora™</th></tr>
    {compare_rows_html(t['compare_rows'], was, now)}
  </table>
  </div>
</section>

<section class="testimonials">
  <div class="wrap">
    <div class="section-heading">
      <h2>{t['testimonials_h2']}</h2>
      <p class="sub">{t['testimonials_sub']}</p>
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
    <img decoding="async" src="/assets/img/products/skyvora/kit.webp" alt="Skyvora™" loading="lazy">
    <div class="kit-content">
      <div class="price-block" style="margin-bottom:16px;">
        <span class="was">{was}</span>
        <span class="now">{now}</span>
        <span class="pct">-70%</span>
      </div>
      <ul>
        {kit_items}
      </ul>
      <a href="#order-form" class="cta-btn">{t['kit_cta']}</a>
    </div>
  </div>
</section>

<section class="faq wrap">
  <div class="section-heading">
    <h2>❓ FAQ</h2>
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


def render_thank_you(offer_id: str, cfg: dict, t: dict, forms_mod, en_ty: str) -> str:
    geo = cfg["geo"]
    slug = path_slug(offer_id)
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
    html = html.replace("PRODUCT_SLUG: 'skyvora'", f"PRODUCT_SLUG: '{slug}'")
    html = html.replace("CURRENCY: 'EUR'", f"CURRENCY: '{cfg['currency']}'")
    html = re.sub(r"PRICE:\s*69,?", f"PRICE: {cfg['price']},", html)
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
        "Great — your Skyvora™ order is being processed. Just <strong>one last step</strong> to complete it and start shipping.",
        t["ty_sub"],
    )
    html = html.replace("shopbrelon team: COD call center and logistics", t["ty_alt"])
    html = html.replace("👇 What you need to do now", t["ty_eyebrow"])
    html = html.replace("📞 Answer the confirmation call", t["ty_action_title"])
    html = html.replace(
        "One of our operators will contact you <strong>within the next few hours</strong> to confirm your order.",
        t["ty_action_body"],
    )
    html = html.replace(
        "If you don't answer the call, the order will be automatically cancelled.",
        t["ty_action_warn"],
    )
    html = html.replace("🕒 Contact hours", t["ty_hours_h"])
    html = html.replace("<strong>Monday – Saturday</strong> · 9:00 AM – 6:00 PM", t["ty_hours"])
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
    cpa = forms_mod.CPA.get(offer_id, 18.0)
    html = re.sub(r"'value':\s*[0-9.]+", f"'value': {cpa}", html)
    return html


def main() -> None:
    i18n = load_module("_skyvora_i18n", Path(__file__).with_name("_skyvora_i18n.py"))
    forms = load_module("skyvora_network_forms", Path(__file__).with_name("skyvora_network_forms.py"))
    en_ty = (ROOT / "en/skyvora/thank-you.html").read_text(encoding="utf-8")

    for offer_id, cfg in GEOS.items():
        t = i18n.TRANSLATIONS[cfg["tr"]]
        geo = cfg["geo"]
        slug = path_slug(offer_id)
        out = ROOT / geo / slug
        out.mkdir(parents=True, exist_ok=True)
        (out / "landing.html").write_text(
            render_landing(offer_id, cfg, t, forms), encoding="utf-8"
        )
        (out / "index.html").write_text(
            INDEX_TMPL.format(lang=cfg["lang"], geo=geo, slug=slug), encoding="utf-8"
        )
        (out / "thank-you.html").write_text(
            render_thank_you(offer_id, cfg, t, forms, en_ty), encoding="utf-8"
        )
        legacy = ROOT / geo / SLUG
        if legacy.is_dir() and legacy != out:
            shutil.rmtree(legacy)
        print(f"Wrote {geo}/{slug}/ (#{offer_id}) — {fmt_price(cfg['price'], cfg['currency'])}")


if __name__ == "__main__":
    main()
