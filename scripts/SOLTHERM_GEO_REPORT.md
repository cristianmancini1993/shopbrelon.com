# Soltherm™ GEO localization report

Generated: 2026-11-29  
Template: `it/soltherm-alt/` (Italian source)  
Backup: `it/soltherm-alt/.backup/landing.html`, `thank-you.html`  
Pipeline: `gen_soltherm_geos.py` → `soltherm_audit.py`

**Git push:** not performed (per task).

## Summary

| Geo | Offer | Price | Slug | Status | Landing URL |
|-----|------:|-------|------|--------|-------------|
| RO | 1298 | 549 RON | `soltherm-1298` | OK | https://shopbrelon.com/ro/soltherm-1298/landing.html?offer_id=1298 |
| ES | 3061 | 96 EUR | `soltherm-3061` | OK | https://shopbrelon.com/es/soltherm-3061/landing.html?offer_id=3061 |
| DE | 3063 | 109 EUR | `soltherm-3063` | OK | https://shopbrelon.com/de/soltherm-3063/landing.html?offer_id=3063 |
| PL | 3065 | 369 PLN | `soltherm-3065` | OK | https://shopbrelon.com/pl/soltherm-3065/landing.html?offer_id=3065 |
| HU | 3066 | 29999 HUF | `soltherm-3066` | OK | https://shopbrelon.com/hu/soltherm-3066/landing.html?offer_id=3066 |
| SK | 3292 | 99 EUR | `soltherm-3292` | OK | https://shopbrelon.com/sk/soltherm-3292/landing.html?offer_id=3292 |
| SI | 3293 | 99 EUR | `soltherm-3293` | OK | https://shopbrelon.com/si/soltherm-3293/landing.html?offer_id=3293 |
| HR | 3294 | 109 EUR | `soltherm-3294` | OK | https://shopbrelon.com/hr/soltherm-3294/landing.html?offer_id=3294 |
| PT | 3344 | 89 EUR | `soltherm-3344` | OK | https://shopbrelon.com/pt/soltherm-3344/landing.html?offer_id=3344 |
| CZ | 3354 | 2390 CZK | `soltherm-3354` | OK | https://shopbrelon.com/cz/soltherm-3354/landing.html?offer_id=3354 |
| LV | 4243 | 99 EUR | `soltherm-4243` | OK | https://shopbrelon.com/lv/soltherm-4243/landing.html?offer_id=4243 |
| IT | 3957 | 119,99 EUR | `soltherm-alt` | OK (source IT) | https://shopbrelon.com/it/soltherm-alt/landing.html?offer_id=3957 |

Each geo also has `thank-you.html` and `index.html` under the same folder.

## Deliverables checklist

1. **Backup** — `it/soltherm-alt/.backup/` contains `landing.html` and `thank-you.html`.
2. **Scripts** — `soltherm_faq_it.py`, `soltherm_i18n.py`, `soltherm_all_pairs.py`, `soltherm_langs/_shared.py`, `soltherm_langs/{ro,es,de,pl,hu,sk,si,hr,pt,cz,lv}.py`, `gen_soltherm_geos.py`, `soltherm_audit.py`.
3. **Generated pages** — 12 campaigns × 3 files = 36 HTML outputs.
4. **Audit** — `python3 scripts/soltherm_audit.py` exit code **0**; block counts match IT on all geos.

## Landing requirements (verified sample)

- `lang` attribute set per geo (`html lang="…"`).
- `body class="soltherm-landing"` on all landings.
- `/assets/css/soltherm-hero-mobile.css` linked on all landings.
- Hero imagery uses IT paths: `/assets/img/products/soltherm/hero-local/it.webp` (same as template).
- Footer policy links: `https://shopbrelon.com/{geo}/about-us.html` (and sibling policy pages).
- Hidden form `offer` = numeric `offer_id` string; `SITE_CONFIG` `GEO`, `PRICE`, `CURRENCY`, `LP_ID`, `DEFAULT_OFFER_ID` updated per campaign.
- `liveCount` `data-live` localized (native string with `{n}` placeholder).
- **Was price** = promo price × 2 via `fmt_was()` in `soltherm_i18n.py` (regenerated into `.was` spans).

## Audit output (last run)

```
IT structure: {'h1': 1, 'h2': 5, 'h3': 3, 'h4': 9, 'p': 27, 'faq-item': 5, 'testimonial': 3, 'why-block': 3, 'feature-item': 4, 'table_tr': 7, 'li': 19}

OK on all 12 geos — structure match IT, no Italian markers on non-IT geos.
```

## Warnings / untranslated fragments

| Geo | Notes |
|-----|--------|
| All non-IT | No Italian audit markers; no `gen_soltherm_geos` leftover warnings. |
| IT | Intentionally Italian (template locale); offer **3957**, price **119,99 €**, slug **soltherm-alt**. |

**Untranslated fragments (non-IT):** none detected in probe (`freddo`, `consegna`, `condizionatore`, `riscalda`, `bolletta`, `verificata`, `spedizione`).

## Regenerate locally

```bash
python3 scripts/gen_soltherm_geos.py
python3 scripts/soltherm_audit.py
```