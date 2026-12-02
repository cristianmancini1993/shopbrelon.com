#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Emit native Autronix pack modules (si, cz, es, pt, pl, de, sk, lv)."""
from __future__ import annotations

from pathlib import Path

from autronix_langs._pack_util import faq_block, live_html, ty_pack

ROOT = Path(__file__).resolve().parent

KEYS = [
    "title", "meta_desc_tpl", "og_title", "og_desc_tpl", "submitting", "cookie_text",
    "cookie_accept", "cookie_learn", "topbar", "h1", "hero_lead", "hero_desc", "hero_kit",
    "hero_reviews", "hero_rating_score", "hero_alt", "cta", "form_note", "feat1_h", "feat1_p",
    "feat2_h", "feat2_p", "feat3_h", "feat3_p", "feat4_h", "feat4_p", "countdown_label",
    "cd_h", "cd_m", "cd_s", "stock_left", "stock_right", "order_h2_tpl", "order_sub",
    "label_name", "label_phone", "label_address", "err_name", "err_phone", "err_address",
    "cta_submit", "form_note_short", "why1_eye", "why1_h3", "why1_tags", "why1_p1", "why1_p2",
    "why1_alt", "why2_eye", "why2_h3", "why2_tags", "why2_p1", "why2_p2", "why2_alt",
    "why3_eye", "why3_h3", "why3_tags", "why3_p1", "why3_p2", "why3_alt", "compare_label",
    "compare_h2", "compare_th_old", "cmp_row1_label", "cmp_row1_old", "cmp_row1_new",
    "cmp_row2_label", "cmp_row2_old", "cmp_row2_new", "cmp_row3_label", "cmp_row3_old",
    "cmp_row3_new", "cmp_row4_label", "cmp_row4_old", "cmp_row4_new", "cmp_row5_label",
    "cmp_row5_old", "cmp_row5_new", "cmp_row6_label", "cmp_row6_old", "cmp_row6_new",
    "reviews_h2", "reviews_sub", "rev1_h", "rev1_p", "rev1_alt", "rev1_name", "rev1_loc_suffix",
    "rev2_h", "rev2_p", "rev2_alt", "rev2_name", "rev2_loc_suffix", "rev3_h", "rev3_p",
    "rev3_alt", "rev3_name", "rev3_loc_suffix", "kit_eye", "kit_h2", "kit_alt", "kit_li1",
    "kit_li2", "kit_li3", "kit_li4", "kit_li5", "kit_li6", "faq_h2", "footer_blurb",
    "footer_ai", "footer_info_h", "footer_contact_h", "footer_rights",
]

LIVE = {
    "si": ("oseb", "trenutno si ogleduje to prevleko za avto v živo"),
    "cz": ("lidí", "si právě prohlíží tento autopotah v reálném čase"),
    "es": ("personas", "están consultando esta funda para coche en tiempo real"),
    "pt": ("pessoas", "estão a ver esta capa para carro em tempo real"),
    "pl": ("osób", "właśnie ogląda ten pokrowiec na samochód na żywo"),
    "de": ("Personen", "sehen sich diese Autoschutzhülle gerade live an"),
    "sk": ("ľudí", "si práve prezera túto autopotah v reálnom čase"),
    "lv": ("cilvēki", "pašlaik apskatā šo auto pārvalku reāllaikā"),
}

REV = {
    "si": (
        ("Luka Kranjc", " — Ljubljana, preverjen kupec."),
        ("Marko Horvat", " — Maribor, preverjen kupec."),
        ("Ana Novak", " — Celje, preverjen kupec."),
    ),
    "cz": (
        ("Jan Dvořák", " — Praha, ověřený zákazník."),
        ("Petr Novák", " — Brno, ověřený zákazník."),
        ("Marie Svobodová", " — Ostrava, ověřený zákazník."),
    ),
    "es": (
        ("Carlos Ruiz", " — Madrid, cliente verificado."),
        ("Laura Fernández", " — Barcelona, cliente verificado."),
        ("Javier Soto", " — Valencia, cliente verificado."),
    ),
    "pt": (
        ("João Costa", " — Lisboa, cliente verificado."),
        ("Sofia Martins", " — Porto, cliente verificado."),
        ("Rui Almeida", " — Braga, cliente verificado."),
    ),
    "pl": (
        ("Tomasz Wiśniewski", " — Warszawa, zweryfikowany klient."),
        ("Katarzyna Nowak", " — Kraków, zweryfikowany klient."),
        ("Piotr Kowalczyk", " — Wrocław, zweryfikowany klient."),
    ),
    "de": (
        ("Thomas Weber", " — Berlin, verifizierter Kunde."),
        ("Julia Schneider", " — München, verifizierter Kunde."),
        ("Michael Hoffmann", " — Hamburg, verifizierter Kunde."),
    ),
    "sk": (
        ("Ján Horváth", " — Bratislava, overený zákazník."),
        ("Peter Kováč", " — Košice, overený zákazník."),
        ("Zuzana Vargová", " — Žilina, overený zákazník."),
    ),
    "lv": (
        ("Jānis Kalniņš", " — Rīga, verificēts pircējs."),
        ("Elīna Ozola", " — Daugavpils, verificēts pircējs."),
        ("Artūrs Liepiņš", " — Liepāja, verificēts pircējs."),
    ),
}


def _landing(vals: list[str]) -> dict[str, str]:
    assert len(vals) == len(KEYS)
    return dict(zip(KEYS, vals))


def _emit(geo: str, landing: dict[str, str], faq: list[tuple[str, str]], ty: dict[str, str]) -> None:
    n, p = LIVE[geo]
    land = dict(landing)
    for i, (name, suffix) in enumerate(REV[geo], 1):
        land[f"rev{i}_name"] = name
        land[f"rev{i}_loc_suffix"] = suffix
    land["live_html"] = live_html(n, p)
    land.update(faq_block(faq))
    text = f"# -*- coding: utf-8 -*-\nLANDING = {land!r}\n\nTY = {ty!r}\n"
    (ROOT / f"{geo}.py").write_text(text, encoding="utf-8")
    print("wrote", geo, len(land), "keys")


def main() -> None:
    from autronix_langs.packs import native_locale_data as d

    for geo in ("si", "cz", "es", "pt", "pl", "de", "sk", "lv"):
        vals, faq, ty_kw = d.bundle(geo)
        _emit(geo, _landing(vals), faq, ty_pack(**ty_kw))


if __name__ == "__main__":
    main()