#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Native Slovak vx/sk.json from Slovenian si template."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sk = json.loads((ROOT / "ventarix_langs/vx/sk.json").read_text(encoding="utf-8"))

OVERRIDE: dict[str, object] = {
    "title": "Ventarix™ — Výkonné kúrenie a úspora energie | −50%",
    "description": (
        "Ventarix™: silná teplota za 10 minút pre plochu až 90 m², trieda A+++ a inteligentné ovládanie. "
        "Štyri funkcie v jednom zariadení. Doprava zadarmo a platba na dobierku."
    ),
    "topbar": "🔥 LEN DNES: −50% + DOPRAVA ZDARMA — PLATBA NA DOBIERKU 🔥",
    "rating": "<strong>4,8/5</strong> — Viac než <strong>10 000 spokojných zákazníkov</strong>",
    "gift_strip": "🤖 Ovládanie AI + 🔄 4 funkcie v 1 + ⚡ Trieda A+++",
    "h1": "PRESTAŇTE TRPIEŤ CHLADOM V DOMOVE A VYSOKÝMI ÚČTAMI ZA KÚRENIE — ZVOĽTE VENTARIX™!",
    "lead": (
        '<p class="lead hero-lead-intro"><strong>Elektrická klimatizácia novej generácie — rýchle kúrenie '
        "za 10 minút pre priestory do 90 m²!</strong> Energetická účinnosť A+++, automatické udržiavanie "
        "teploty, inteligentné riadenie spotreby a ovládanie cez smartfón, diaľkový ovládač alebo dotykový displej.</p>"
    ),
    "hero_alt": "Ventarix™ — produkt a dotykové rozhranie",
    "cta": "OBJEDNAJTE VENTARIX™ SO 50% ZĽAVOU →",
    "form_note_hero": "🔒 Bez zálohy · Karta nie je povinná · Platíte až pri prevzatí",
    "section_benefits": "HLAVNÉ VÝHODY",
    "feat1_h": "DOPRAVA ZDARMA",
    "feat1_p": "Rýchle doručenie do 24–48 hodín",
    "feat2_h": "PLATBA NA DOBIERKU",
    "feat2_p": "Bez zálohy, bez povinnej karty",
    "feat3_h": "4-ROČNÁ ZÁRUKA",
    "feat3_p": "Ochrana nákupu počas 48 mesiacov",
    "feat4_h": "TEPLO ZA 10 MINÚT",
    "feat4_p": "Pohodlné kúrenie bez vonkajšej jednotky",
    "section_limited": "OBMEDZENÁ PONUKA",
    "countdown_label": "⏰ 50% ZĽAVA KONČÍ O",
    "cd_h": "Hod",
    "live_html": "<strong>41 ľudí</strong> si práve pozerá Ventarix™",
    "live_js": "el.innerHTML = '<strong>' + count + ' ľudí</strong> si práve pozerá Ventarix™';",
    "order_h2": "Rezervujte Ventarix™ za akciovú cenu",
    "order_sub": "Vyplňte formulár: operátor vám zavolá a potvrdí objednávku a doručenie setu.",
    "label_name": "Meno a priezvisko*",
    "label_phone": "Telefónne číslo*",
    "label_address": "Adresa doručenia*",
    "form_note_order": "🔒 Bez zálohy · Doručenie do 24–48 h · Platba na dobierku",
    "why1_eye": "01 — TEPLOTNÝ VÝKON A ÚČINNOSŤ",
    "why1_h3": "TEPLO ZA 10 MINÚT — AŽ 90 M² BEZ VYSOKÝCH ÚČTOV!",
    "why1_tags": '<span class="tag">A+++</span><span class="tag">10 minút</span><span class="tag">Do 90 m²</span>',
    "why1_p": (
        "Koniec zariadeniam, ktoré málo kúria a zvyšujú účty! <strong>Ventarix™ sa rýchlo zahreje, "
        "rovnomerne rozloží teplo a udržiava komfort aj v mrazivých dňoch!</strong> Trieda A+++ "
        "umožňuje inteligentné riadenie spotreby. <strong>Viac tepla, menej plytvania!</strong>"
    ),
    "why1_alt": "Ventarix™ — výkonné kúrenie a úspora energie",
    "why2_eye": "02 — INTELIGENTNÁ TECHNOLÓGIA PRE POHODLIE",
    "why2_h3": "RIADENIE TELOTY S AI — OVLÁDAJTE TEPLко Z TELEFÓNU, DIAĽKOVKY ALEBO DOTYKOVÉHO DISPLAJA!",
    "why2_tags": (
        '<span class="tag">Ovládanie AI</span><span class="tag">Dotykový displej</span>'
        '<span class="tag">Wi-Fi</span><span class="tag">Diaľkové ovládanie</span>'
    ),
    "why2_p1": "<strong>Ovládanie AI · Dotykový displej · Wi-Fi · Diaľkové ovládanie</strong>",
    "why2_p2": (
        "<strong>Žiadne nekonečné ručné nastavovanie!</strong> Ventarix™ si sám udržiava nastavenú teplotu "
        "a <strong>aplikácia v telefóne, diaľkové ovládanie a dotykový displej</strong> vám umožnia "
        "jednoducho spravovať každý režim. <strong>Maximálne pohodlie jedným dotykom!</strong>"
    ),
    "why2_alt": "Ventarix™ — inteligentné ovládanie s AI",
    "why3_eye": "03 — ŠTYRI FUNKCIE V JEDNOM TELE",
    "why3_h3": "PREČO KUPOVAŤ 4 ZARIADENIA, KEĎ VENTARIX™ ZHŔŇA VŠETKO?",
    "why3_tags": (
        '<span class="tag">4 v 1</span><span class="tag">Dvojité HEPA + aktívne uhlie</span>'
        '<span class="tag">Jednoduchá inštalácia</span>'
    ),
    "why3_p": (
        "Prestaňte investovať do samostatných zariadení každú sezónu! <strong>Ventarix™ spája kúrenie, "
        "chladenie, odvlhčovanie a čistenie vzduchu</strong> v jednom kompaktnom tele. "
        "<strong>Dvojitý HEPA filter a aktívne uhlie zadržia prach a zmiernia nepríjemné pachy.</strong> "
        "Bez vonkajšej jednotky a zložitej montáže! <strong>Jedno zariadenie na celoročný komfort a čistejší vzduch!</strong>"
    ),
    "why3_alt": "Ventarix™ — 4 funkcie v jednom zariadení",
    "compare_label": "RÝCHLE POROVNANIE",
    "compare_h2": "PREČO PLATIŤ VIAC ZA TRADIČNÚ KLIMU, KEĎ VENTARIX™ PONÚKA VIAC?",
    "compare_th_old": "Tradičná klimatizácia",
    "reviews_h2": "ODPORÚČAJÚ NAŠI ZÁKAZNÍCI",
    "reviews_sub": "Výborné hodnotenie: 4,8/5 z viac než 2476 overených recenzií",
    "kit_eye": "4 FUNKCIE PRE KOMFORT V KAŽDEJ ROČNEJ OBDOBÍ",
    "kit_h2": "VENTARIX™ — SILNÉ TE PLO A INTELIGENTNÉ OVLÁDANIE V JEDNOM ZARIADENÍ!",
    "kit_h3": "KOMPLETNÝ SET VENTARIX™ SO 50% ZĽAVOU",
    "kit_alt": "Kompletný set Ventarix™ so 50% zľavou",
    "kit_promo1": "PRESTAŇTE PREPLÁCAŤ KÚRENIE — VOLITE INTELIGENTNÝ KOMFORT!",
    "kit_promo_accent_tpl": "50% ZĽAVA — LEN {now} NAMIESTO {was}!",
    "footer_blurb": "Užitočné produkty na každý deň, doručenie do 24–48 hodín s platbou na dobierku.",
    "footer_info_h": '<h4 class="site-footer__heading">Informácie</h4>',
    "footer_contact_h": '<h4 class="site-footer__heading">Kontakt</h4>',
    "footer_rights": "— Všetky práva vyhradené.",
    "rev1_h": "Recenzia — Giulia",
    "rev2_h": "Recenzia — Marco",
    "rev3_h": "Recenzia — Anna",
    "rev1_a": "Giulia Ricci — Overený nákup",
    "rev2_a": "Marco Rossi — Overený nákup",
    "rev3_a": "Anna Moretti — Overený nákup",
    "rev1_alt": "Recenzia Ventarix™ — kúrenie",
    "rev2_alt": "Recenzia Ventarix™ — Marco",
    "rev3_alt": "Recenzia Ventarix™ — Anna",
}

sk.update(OVERRIDE)
sk["compare_rows"] = [
    ["Kúrenie a chladenie", "Závisí od modelu", "✔ Áno"],
    ["Odvlhčovanie", "Závisí od modelu", "✔ Áno"],
    ["Čistenie vzduchu", "Závisí od modelu", "✔ HEPA H13 + aktívne uhlie"],
    ["Energetická trieda A+++", "Závisí od modelu", "✔ A+++"],
    ["Pohodlie za 10 minút", "Závisí od podmienok", "✔ 10 minút"],
    ["Ovládanie AI z telefónu", "Závisí od modelu", "✔ Áno"],
    ["Bez vonkajšej jednotky", "Zvyčajne nie", "✔ Áno"],
]
sk["kit_items"] = [
    "Účinné kúrenie za 10 minút",
    "Pokrytie až 90 m²",
    "4 funkcie: teplo, chlad, odvlhčovanie a čistenie",
    "Energetická trieda A+++",
    "Inteligentné ovládanie s AI",
    "Automatická stabilizácia teploty",
    "Moderný dotykový displej",
    "Ovládanie cez aplikáciu v smartfóne",
    "Diaľkové ovládanie v balení",
    "Dvojnásobná filtrácia HEPA H13 + aktívne uhlie",
    "Bez vonkajšej jednotky a zložitej montáže",
    "Doprava zadarmo",
    "Platba na dobierku",
    "4-ročná záruka",
]

# fix typo in why2_h3
sk["why2_h3"] = sk["why2_h3"].replace("TEPLко", "TEPLO")
sk["kit_h2"] = "VENTARIX™ — SILNÉ TEPLO A INTELIGENTNÉ OVLÁDANIE V JEDNOM ZARIADENÍ!"

(ROOT / "ventarix_langs/vx/sk.json").write_text(json.dumps(sk, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote sk.json")
