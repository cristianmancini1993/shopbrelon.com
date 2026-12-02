#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verify Thermoris GEO landings match Italian structure (no IT leaks, Thermoris reviews)."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from thermoris_i18n import CAMPAIGNS, build_landing_map  # noqa: E402
from thermoris_i18n_constants import FAQ_IT, KIT_ITEMS_IT  # noqa: E402

# Italian source keys from build_landing_map (exclude placeholders replaced per-geo)
_SKIP_IT_KEYS = frozenset(
    {
        "Estados Unidos",
        "Pagamento alla consegna in Italia.",
    }
)

VENTARIX_REV_PATTERNS = [
    re.compile(r"für das Wohnzimmer gekauft", re.I),
    re.compile(r"HÖREN SIE AUF, UNTER DER KÄLTE", re.I),
    re.compile(r"HÖREN SIE AUF, FÜR HEIZUNG ZU VIEL", re.I),
    re.compile(r"Marco Rossi — Verifizierter Kauf"),
    re.compile(r"Anna Moretti — Verifizierter Kauf"),
    re.compile(r"KI-Steuerung · Touchscreen", re.I),
    re.compile(r"WÄRMELEISTUNG UND WIRKUNGSGRAD"),
]

REVIEW_NAMES = ("Andrea Conti", "Giulia Ricci", "Paolo Ferrari")


def _italian_source_keys() -> list[str]:
    keys: list[str] = []
    dummy = {
        k: f"__{k}__"
        for k in (
            "title",
            "description",
            "submitting",
            "cookie_text",
            "cookie_accept",
            "cookie_learn",
            "topbar",
            "rating",
            "gift_strip",
            "h1",
            "lead",
            "hero_alt",
            "cta_hero",
            "form_note_hero",
            "feat1_h",
            "feat1_p",
            "feat2_h",
            "feat2_p",
            "feat3_h",
            "feat3_p",
            "feat4_h",
            "feat4_p",
            "countdown_label",
            "cd_h",
            "cd_m",
            "cd_s",
            "stock_left",
            "stock_right",
            "live_html",
            "live_js",
            "order_h2",
            "order_sub",
            "label_name",
            "label_phone",
            "label_address",
            "form_note_order",
            "cta_order",
            "why1_eye",
            "why1_h3",
            "why1_tags",
            "why1_p1",
            "why1_p2",
            "why1_p3",
            "why1_alt",
            "why2_eye",
            "why2_h3",
            "why2_tags",
            "why2_p1",
            "why2_p2",
            "why2_p3",
            "why2_alt",
            "why3_eye",
            "why3_h3",
            "why3_tags",
            "why3_p1",
            "why3_p2",
            "why3_p3",
            "why3_alt",
            "compare_label",
            "compare_h2",
            "compare_th_old",
            "reviews_h2",
            "reviews_sub",
            "rev1_p",
            "rev1_a",
            "rev1_alt",
            "rev2_p",
            "rev2_a",
            "rev2_alt",
            "rev3_p",
            "rev3_a",
            "rev3_alt",
            "kit_eye",
            "kit_h2",
            "kit_h3",
            "kit_alt",
            "kit_promo1",
            "kit_promo2",
            "kit_promo_accent",
            "faq_h2",
            "footer_blurb",
            "footer_ai",
            "footer_info_h",
            "footer_contact_h",
            "footer_rights",
            "compare_rows",
            "kit_items",
            "faq_pairs",
            "nav_labels",
        )
    }
    dummy["compare_rows"] = [("__r__", "__o__", "__w__")] * 6
    dummy["kit_items"] = ["__kit__"] * len(KIT_ITEMS_IT)
    dummy["faq_pairs"] = [("__q__", "__a__")] * len(FAQ_IT)
    dummy["kit_promo_accent"] = "−50%"
    dummy["nav_labels"] = ("__nav__",) * 7
    m = build_landing_map("cz", dummy)  # type: ignore[arg-type]
    for it in m:
        if it.startswith("__") or it in _SKIP_IT_KEYS:
            continue
        if len(it) < 12:
            continue
        keys.append(it)
    return sorted(set(keys), key=len, reverse=True)


def _check_reviews(html: str, label: str) -> list[str]:
    issues: list[str] = []
    positions = []
    for name in REVIEW_NAMES:
        m = re.search(re.escape(name), html)
        if not m:
            issues.append(f"{label}: missing reviewer {name!r}")
            continue
        positions.append(m.start())
    if len(positions) == 3 and not (positions[0] < positions[1] < positions[2]):
        issues.append(f"{label}: reviewers not in Andrea → Giulia → Paolo order")
    return issues


def main() -> int:
    it_keys = _italian_source_keys()
    issues: list[str] = []

    for c in CAMPAIGNS:
        geo = c["geo"]
        slug = f"thermoris-{c['offer_id']}"
        path = ROOT / geo / slug / "landing.html"
        if not path.exists():
            issues.append(f"missing {path.relative_to(ROOT)}")
            continue
        html = path.read_text(encoding="utf-8", errors="replace")
        label = path.relative_to(ROOT).as_posix()

        for it in it_keys:
            if it in html:
                issues.append(f"{label}: unreplaced IT key {it[:60]!r}…")

        issues.extend(_check_reviews(html, label))

        for pat in VENTARIX_REV_PATTERNS:
            if pat.search(html):
                issues.append(f"{label}: Ventarix-style copy ({pat.pattern[:40]})")

    if issues:
        print("PARITY FAIL")
        for line in sorted(set(issues)):
            print(line)
        return 1
    print("PARITY OK — all Thermoris geos match IT structure")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
