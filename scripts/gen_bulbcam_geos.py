#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate BulbCam lamp-camera landing + thank-you pages for campaign geos."""
from __future__ import annotations

import html as html_lib
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

UID = "019e5073-c6e8-761d-ba43-d95167a20c29"
WEBHOOK = "https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"
FORM_ACTION = "https://offers.adricenetwork.com/forms/html/"
FORM_SCRIPT = "https://offers.adricenetwork.com/forms/html/js-v2/"

OFFERS = [
    {"geo": "es", "offer": "3535", "currency": "EUR", "price": 69, "lang": "es"},
    {"geo": "pt", "offer": "3536", "currency": "EUR", "price": 66, "lang": "pt"},
    {"geo": "de", "offer": "3797", "currency": "EUR", "price": 79, "lang": "de"},
    {"geo": "lt", "offer": "3798", "currency": "EUR", "price": 59, "lang": "lt"},
    {"geo": "pl", "offer": "3799", "currency": "PLN", "price": 249, "lang": "pl"},
    {"geo": "sk", "offer": "3800", "currency": "EUR", "price": 69, "lang": "sk"},
    {"geo": "cz", "offer": "3801", "currency": "CZK", "price": 1499, "lang": "cs"},
    {"geo": "lv", "offer": "3802", "currency": "EUR", "price": 79, "lang": "lv"},
]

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
<p><a href="/{geo}/{slug}/landing.html">BulbCam™</a></p>
</body>
</html>
"""


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


_bulbcam_forms = load_module(
    "bulbcam_network_forms",
    Path(__file__).with_name("bulbcam_network_forms.py"),
)
FORMS = _bulbcam_forms.FORMS
CPA_EUR = _bulbcam_forms.CPA_EUR


def slug_for(offer: str) -> str:
    return f"lamp-camera-{offer}"


def was_amount(now: int | float) -> int:
    return int(now) * 2


def fmt_price(amount: int | float, currency: str) -> str:
    if currency == "CZK":
        whole = int(round(amount))
        return f"{whole:,}".replace(",", ".") + " Kč"
    if currency == "PLN":
        return f"{int(round(amount))} zł"
    return f"{int(round(amount))} €"


def esc_js(s: str) -> str:
    return s.replace("\\", "\\\\").replace("'", "\\'")


def tags_html(tags: list[str]) -> str:
    return "".join(f'<span class="tag">{html_lib.escape(t)}</span>' for t in tags)


def compare_rows_html(rows: list[tuple[str, str, str]], was: str, now: str) -> str:
    out = []
    for label, basic, win in rows:
        out.append(
            f"<tr><td>{html_lib.escape(label)}</td>"
            f"<td>{basic.format(was=was, now=now)}</td>"
            f'<td class="win">{win.format(was=was, now=now)}</td></tr>'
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


def render_form(offer: str, geo: str, slug: str, t: dict) -> str:
    fd = FORMS[offer]
    ty = f"https://shopbrelon.com/{geo}/{slug}/thank-you.html"
    lbl_name = t.get("lbl_name", t["ph_name"])
    lbl_addr = t.get("lbl_addr", t["ph_addr"])
    lbl_tel = t.get("lbl_tel", t["ph_tel"])
    return f"""      <form class="tm-order-form order-form" action="{FORM_ACTION}" method="post">
        <label for="name">{html_lib.escape(lbl_name)}*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="{html_lib.escape(t['ph_name'])}" required><br>
        <label for="street-address">{html_lib.escape(lbl_addr)}*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="{html_lib.escape(t['ph_addr'])}" required><br>
        <label for="tel">{html_lib.escape(lbl_tel)}*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="{html_lib.escape(t['ph_tel'])}" required><br>
        <input name="uid" type="hidden" value="{UID}">
        <input name="offer" type="hidden" value="{offer}">
        <input name="lp" type="hidden" value="{fd['lp']}">
        <input name="thankyoupage" type="hidden" value="{ty}">
        <input name="webhook" type="hidden" value="{WEBHOOK}">
        <input name="_key" type="hidden" value="{fd['key']}">
        <div style="margin-top: 10px; text-align: center">
          <button name="submit" type="submit" class="cta-btn">{html_lib.escape(t['cta_submit'])}</button>
        </div>
        <script src="{FORM_SCRIPT}" async></script>
      </form>"""


def render_landing(cfg: dict, t: dict) -> str:
    geo = cfg["geo"]
    offer = cfg["offer"]
    slug = slug_for(offer)
    was = fmt_price(was_amount(cfg["price"]), cfg["currency"])
    now = fmt_price(cfg["price"], cfg["currency"])
    live_init = t["live_count_tpl"].format(n="38")
    price_js = int(cfg["price"])
    compare_rows = compare_rows_html(t["compare_rows"], was, now)

    reviews_html = ""
    for i, r in enumerate(t["reviews"], 1):
        reviews_html += f"""
      <div class="testimonial">
        <img decoding="async" class="t-photo" src="/assets/img/reviews/bulbcam/review-{i}.jpg" alt="{html_lib.escape(r['photo_alt'])}" loading="lazy">
        <div class="t-body">
          <div class="stars">★★★★★</div>
          <h4>{r['h4']}</h4>
          <p>{r['quote']}</p>
          <div class="author-row"><div class="author">{r['author']}</div></div>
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
<title>{html_lib.escape(t['title'])}</title>
<meta name="description" content="{html_lib.escape(t['meta_desc'])}">
<meta name="contact" content="info@shopbrelon.com">
<meta name="theme-color" content="#14181f">
<link rel="canonical" href="https://shopbrelon.com/{geo}/{slug}/landing.html">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/template-3-beneficii.css?v=2">
<link as="image" fetchpriority="high" href="/assets/img/products/bulbcam/hero.jpg" rel="preload">
<script>
window.SITE_CONFIG = {{
  GEO: '{geo}',
  PRODUCT_SLUG: '{slug}',
  CURRENCY: '{cfg['currency']}',
  PRICE: {price_js},
  OFFER_NAME: 'BulbCam {offer}',
  LP_ID: '{geo}-{offer}',
  SUBMITTING_LABEL: '…',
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
    <h1 class="h1-mobile-only">{t['hero_h1']}</h1>
    <h1 class="h1-desktop-only">{t['hero_h1']}</h1>
    <p class="lead">{t['hero_lead']}</p>
    <div class="hero-image hero-image-mobile-only">
      <img decoding="async" src="/assets/img/products/bulbcam/hero.jpg" alt="{html_lib.escape(t['hero_alt'])}" loading="eager" fetchpriority="high">
    </div>
    <div class="price-block">
      <span class="was">{was}</span>
      <span class="now">{now}</span>
      <span class="pct">-50%</span>
    </div>
    <a href="#order-form" class="cta-btn">{t['cta']}</a>
    <p class="form-note">{t['form_note']}</p>
  </div>
  <div class="hero-image hero-image-desktop-only">
    <img decoding="async" src="/assets/img/products/bulbcam/hero.jpg" alt="{html_lib.escape(t['hero_alt'])}" loading="eager" fetchpriority="high">
  </div>
</section>

<div class="wrap">
  <div class="feature-row">
    <div class="feature-item"><div class="ico">🚚</div><h4>{t['feat_ship_h']}</h4><p>{t['feat_ship_p']}</p></div>
    <div class="feature-item"><div class="ico">💳</div><h4>{t['feat_cod_h']}</h4><p>{t['feat_cod_p']}</p></div>
    <div class="feature-item"><div class="ico">🛡️</div><h4>{t['feat_warranty_h']}</h4><p>{t['feat_warranty_p']}</p></div>
    <div class="feature-item"><div class="ico">💡</div><h4>{t['feat_install_h']}</h4><p>{t['feat_install_p']}</p></div>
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
        <div class="stock-label">
          <span class="left">{t['stock_left']}</span>
          <span class="right">{t['stock_right']}</span>
        </div>
        <div class="stock-bar"><div class="stock-bar-fill"></div></div>
      </div>
      <div class="live-row">
        <span class="dot"></span>
        <span id="liveCount" data-live="{html_lib.escape(t['live_count_tpl'], quote=True)}">{live_init}</span>
      </div>
    </div>

    <div class="order-card">
      <h2>{t['order_h2']}</h2>
      <p>{t['order_p']}</p>
{render_form(offer, geo, slug, t)}
      <p class="form-note">{t['form_note']}</p>
    </div>
  </div>
</section>

<section class="why-block wrap">
  <div class="why-grid">
    <div class="why-img">
      <video autoplay muted loop playsinline poster="/assets/img/products/bulbcam/hero.jpg">
        <source src="/assets/img/products/bulbcam/desc-1-video.webm" type="video/webm">
      </video>
    </div>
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
    <div class="why-img"><img decoding="async" src="/assets/img/products/bulbcam/desc-2.jpg" alt="{html_lib.escape(t['why02_alt'])}" loading="lazy"></div>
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
    <div class="why-img"><img decoding="async" src="/assets/img/products/bulbcam/desc-3.jpg" alt="{html_lib.escape(t['why03_alt'])}" loading="lazy"></div>
    <div>
      <div class="num-eyebrow">{t['why03_eyebrow']}</div>
      <h3>{t['why03_h3']}</h3>
      <div class="tag-row">{tags_html(t['why03_tags'])}</div>
      <p>{t['why03_p']}</p>
      <p class="italic">{t['why03_italic']}</p>
      <a href="#order-form" class="cta-btn cta-inline">{t['cta']}</a>
    </div>
  </div>
</section>

<section class="compare wrap">
  <div class="section-label">{t['compare_label']}</div>
  <h2>{t['compare_h2']}</h2>
  <table>
    <tr><th></th><th>{t['compare_trad']}</th><th class="highlight">{t['compare_col_bc']}</th></tr>
    {compare_rows}
  </table>
</section>

<section class="testimonials">
  <div class="wrap">
    <div class="section-heading">
      <h2>{t['testimonials_h2']}</h2>
    </div>
    <div class="t-grid">{reviews_html}
    </div>
    <a href="#order-form" class="cta-btn cta-inline">{t['cta']}</a>
  </div>
</section>

<section class="kit-section wrap">
  <div class="section-heading">
    <span class="eyebrow">{t['kit_eyebrow']}</span>
    <h2>{t['kit_h2']}</h2>
  </div>
  <div class="kit-box">
    <img decoding="async" src="/assets/img/products/bulbcam/kit.jpg" alt="{html_lib.escape(t['kit_alt'])}" loading="lazy">
    <div class="kit-content">
      <div class="price-block" style="margin-bottom:16px;">
        <span class="was">{was}</span>
        <span class="now">{now}</span>
        <span class="pct">-50%</span>
      </div>
      <ul>
        {kit_items}
      </ul>
      <a href="#order-form" class="cta-btn">{t['cta']}</a>
    </div>
  </div>
</section>

<section class="faq wrap">
  <div class="section-heading"><h2>{t['faq_h2']}</h2></div>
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
          <li><a href="/{geo}/cookie-policy.html">{t['cookie_pol']}</a></li>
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
      © <span data-year>2026</span> <strong>The Media Scalers LTD</strong> — {t['rights']}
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


def render_thank_you(cfg: dict, t: dict) -> str:
    geo = cfg["geo"]
    offer = cfg["offer"]
    slug = slug_for(offer)
    price_js = int(cfg["price"])
    cpa = CPA_EUR[offer]
    steps = "\n        ".join(f"<li>{s}</li>" for s in t["ty_steps"])
    badges = "\n    ".join(f'<span class="ty-trust__badge">{b}</span>' for b in t["ty_badges"])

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
<meta name="description" content="{html_lib.escape(t['ty_desc'])}">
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
body {{ background: #f8fafc; }}
.ty-page {{ max-width: 540px; margin: 0 auto; padding: 1.5rem 1rem 3rem; }}
.ty-check {{ width: 64px; height: 64px; border-radius: 9999px; background: #fff; border: 2px solid var(--color-primary); display: flex; align-items: center; justify-content: center; margin: 1rem auto 1.5rem; font-size: 2rem; color: var(--color-primary); font-weight: 800; box-shadow: 0 4px 12px -4px rgba(22,163,74,0.25); }}
.ty-headline {{ font-size: 1.625rem; font-weight: 800; line-height: 1.2; text-align: center; margin-bottom: 0.875rem; letter-spacing: -0.02em; }}
.ty-subhead {{ text-align: center; color: var(--color-text-muted); font-size: 1rem; line-height: 1.5; margin-bottom: 1.5rem; max-width: 440px; margin-left: auto; margin-right: auto; }}
@media (min-width: 480px) {{ .ty-headline {{ font-size: 1.875rem; }} }}
.ty-hero {{ border-radius: 0.75rem; overflow: hidden; aspect-ratio: 2848 / 1331; background: var(--color-bg-alt); margin-bottom: 1.5rem; box-shadow: 0 4px 16px -8px rgba(0,0,0,0.15); }}
.ty-hero img {{ width: 100%; height: 100%; object-fit: cover; object-position: center; display: block; }}
.ty-action {{ background: #fef9e7; border: 1.5px solid #f5d07a; border-radius: 0.75rem; padding: 1.25rem 1.25rem 1.5rem; margin-bottom: 1rem; }}
.ty-action__eyebrow {{ font-size: 0.7rem; font-weight: 800; letter-spacing: 0.15em; text-transform: uppercase; color: #92400e; margin-bottom: 0.625rem; text-align: center; }}
.ty-action__title {{ font-size: 1.25rem; font-weight: 800; text-align: center; margin-bottom: 0.625rem; color: var(--color-text); }}
.ty-action__body {{ text-align: center; color: var(--color-text-muted); font-size: 0.95rem; line-height: 1.5; margin-bottom: 0.75rem; }}
.ty-action__warning {{ text-align: center; color: var(--color-urgency); font-weight: 700; font-size: 0.9rem; line-height: 1.45; }}
.ty-box {{ background: #fff; border: 1px solid var(--color-border); border-radius: 0.5rem; margin-bottom: 0.75rem; overflow: hidden; }}
.ty-box__header {{ padding: 0.625rem 1rem; background: #f8fafc; border-bottom: 1px solid var(--color-border); font-size: 0.7rem; font-weight: 800; letter-spacing: 0.12em; text-transform: uppercase; color: var(--color-text-muted); }}
.ty-box__body {{ padding: 0.75rem 1rem; font-size: 0.95rem; }}
.ty-hours-line {{ font-size: 0.95rem; color: var(--color-text); }}
.ty-steps-list {{ list-style: none; padding: 0; margin: 0; counter-reset: ty-step; }}
.ty-steps-list li {{ display: flex; gap: 0.625rem; padding: 0.625rem 0; border-bottom: 1px solid var(--color-border); font-size: 0.9rem; line-height: 1.45; counter-increment: ty-step; }}
.ty-steps-list li:last-child {{ border-bottom: none; padding-bottom: 0; }}
.ty-steps-list li::before {{ content: counter(ty-step) "."; font-weight: 800; color: var(--color-primary); flex-shrink: 0; min-width: 1.25rem; }}
.ty-trust {{ display: flex; gap: 0.5rem; flex-wrap: wrap; justify-content: center; margin-top: 1.25rem; }}
.ty-trust__badge {{ background: #fff; border: 1px solid var(--color-border); border-radius: 9999px; padding: 0.4rem 0.875rem; font-size: 0.75rem; font-weight: 600; color: var(--color-text-muted); white-space: nowrap; }}
</style>

<script>
window.SITE_CONFIG = {{
  GEO: '{geo}',
  PRODUCT_SLUG: '{slug}',
  CURRENCY: '{cfg['currency']}',
  PRICE: {price_js},
  COOKIE_TEXT: '{esc_js(t['cookie_text'])}',
  COOKIE_ACCEPT: '{esc_js(t['cookie_accept'])}',
  COOKIE_LEARN: '{esc_js(t['cookie_learn'])}'
}};
</script>
<script src="/assets/js/tracking.js" defer></script>
<script src="/assets/js/main.js" defer></script>
<script>
window.addEventListener('load', function () {{
  if (window.trackPurchase) window.trackPurchase({price_js}, '{cfg['currency']}');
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
  <h1 class="ty-headline">{t['ty_h1']}</h1>
  <p class="ty-subhead">{t['ty_sub']}</p>
  <figure class="ty-hero">
    <img src="/assets/img/site/thank_you_draftin.png" alt="{html_lib.escape(t['ty_alt'])}" width="2848" height="1331" loading="lazy" decoding="async">
  </figure>
  <section class="ty-action">
    <div class="ty-action__eyebrow">{t['ty_eyebrow']}</div>
    <h2 class="ty-action__title">{t['ty_action_title']}</h2>
    <p class="ty-action__body">{t['ty_action_body']}</p>
    <p class="ty-action__warning">{t['ty_action_warn']}</p>
  </section>
  <section class="ty-box">
    <div class="ty-box__header">{t['ty_hours_h']}</div>
    <div class="ty-box__body">
      <div class="ty-hours-line">{t['ty_hours']}</div>
    </div>
  </section>
  <section class="ty-box">
    <div class="ty-box__header">{t['ty_next_h']}</div>
    <div class="ty-box__body">
      <ol class="ty-steps-list">
        {steps}
      </ol>
    </div>
  </section>
  <div class="ty-trust">
    {badges}
  </div>
</main>

<footer class="site-footer"><div class="container">
  <div class="site-footer__bottom">© <span data-year>2026</span> <strong>The Media Scalers LTD</strong> — <a href="/">shopbrelon.com</a>
        <p class="site-footer__blurb">Some images on this site were created or edited with AI and are for illustration only. They may not accurately reflect the product's appearance, dimensions, colors, features, or performance.</p></div>
</div></footer>

<script>
  gtag('event', 'conversion', {{
      'send_to': 'AW-18369062499/9FfVCL3IloEdEOPMhrdE',
      'value': {cpa}.0,
      'currency': 'EUR',
      'transaction_id': ''
  }});
</script>
</body>
</html>
"""


def main() -> None:
    i18n = load_module("_bulbcam_i18n", Path(__file__).with_name("_bulbcam_i18n.py"))
    landing_urls: list[str] = []
    thankyou_urls: list[str] = []

    for cfg in OFFERS:
        lang = cfg["lang"]
        if lang not in i18n.TRANSLATIONS:
            raise KeyError(f"Missing translations for lang={lang}")
        t = i18n.TRANSLATIONS[lang]
        geo = cfg["geo"]
        slug = slug_for(cfg["offer"])
        out = ROOT / geo / slug
        out.mkdir(parents=True, exist_ok=True)
        (out / "landing.html").write_text(render_landing(cfg, t), encoding="utf-8")
        (out / "thank-you.html").write_text(render_thank_you(cfg, t), encoding="utf-8")
        (out / "index.html").write_text(
            INDEX_TMPL.format(lang=lang, geo=geo, slug=slug),
            encoding="utf-8",
        )
        base = f"https://shopbrelon.com/{geo}/{slug}"
        landing_urls.append(f"{base}/landing.html")
        thankyou_urls.append(f"{base}/thank-you.html")
        print(f"Wrote {geo}/{slug}/ ({fmt_price(cfg['price'], cfg['currency'])})")

    print("\n--- Landing URLs ---")
    for u in landing_urls:
        print(u)
    print("\n--- Thank-you URLs ---")
    for u in thankyou_urls:
        print(u)


if __name__ == "__main__":
    main()
