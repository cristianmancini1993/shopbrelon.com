#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build text_tables.py with native Thermoris copy for all campaign langs."""
from __future__ import annotations

from copy import deepcopy
from pathlib import Path

from thermoris_langs.pack_defs.text_data import _RO

OUT = Path(__file__).with_name("text_tables.py")


def ov(**kwargs):
    d = deepcopy(_RO)
    d.update(kwargs)
    return d


def mutate(src: dict, **kwargs) -> dict:
    d = deepcopy(src)
    d.update(kwargs)
    return d


# --- Czech (master for SK) ---
CS = ov(
    title="Thermoris™ — Klimatický systém 4 v 1 | −50 % jen dnes",
    submitting="Odesílání...",
    cookie_text="Používáme technické cookies a cookies třetích stran ke zlepšení zážitku a pro analýzu.",
    cookie_accept="Přijmout",
    cookie_learn="Zjistit více",
    topbar="🔥 JEN DNES: −50 % + DOPRAVA ZDARMA — PLATBA DOBÍRKOU 🔥",
    rating="<strong>4,8/5</strong> — Více než <strong>10 000 spokojených zákazníků</strong>",
    gift_strip="🌡️ Chytrá regulace + 🌬️ Víceúrovňová filtrace + ⚡ Třída A+++",
    h1="VYHŘEJTE DOMOV AŽ 90 M² ZA 10 MINUT A UŠETŘETE ZA VYTÁPĚNÍ!",
    lead='<p class="lead"><strong>Thermoris™</strong> rychle vyhřívá prostory do 90 m² a automaticky reguluje výkon, aby se neplýtvalo energií! Třída <strong>A+++</strong> — maximální účinnost při minimální spotřebě. V létě chladí, odvlhčuje a čistí vzduch. 4 funkce v jednom — bez venkovní jednotky a složité montáže!</p>',
    hero_alt="Thermoris™ — klimatický systém 4 v 1 pro domácnost",
    cta_hero="CHCI THERMORIS™ HNED →",
    form_note_hero="🔒 Bez platby předem · Bez karty · Platíte až při doručení",
    feat1_h="Doručení za 24–48 hodin",
    feat1_p="Rychlé doručení po celé České republice",
    feat2_h="Platba dobírkou",
    feat2_p="Platíte až po převzetí zboží",
    feat3_h="Záruka 2 roky",
    feat3_p="Oficiální servisní krytí",
    feat4_h="Vrácení do 30 dnů",
    feat4_p="Jednoduchá a bezplatná refundace.",
    countdown_label="⏰ SLEVA 50 % KONČÍ ZA",
    cd_h="Hod",
    cd_m="Min",
    cd_s="Sek",
    stock_left='<span class="left">Dostupnost:</span>',
    stock_right='<span class="right">Poslední kusy za akční cenu</span>',
    live_html="<strong>41 lidí</strong> si právě prohlíží Thermoris™",
    live_js="el.innerHTML = '<strong>' + count + ' lidí</strong> si právě prohlíží Thermoris™';",
    order_h2="Rezervujte Thermoris™ za zvýhodněnou cenu",
    order_sub="Vyplňte formulář: operátor vám zavolá, potvrdí objednávku a domluví doručení.",
    label_name="Jméno a příjmení*",
    label_phone="Telefon*",
    label_address="Doručovací adresa*",
    form_note_order="🔒 Bez platby předem · Doručení 24–48 h · Dobírka",
    cta_order="OBJEDNAT THERMORIS™ SE SVOU −50% →",
    why1_eye="01 — Účinnost A+++ s úsporou až 93 % energie",
    why1_h3="Komfort, který chcete za 10 minut, s menšími ztrátami",
    why1_tags='<span class="tag">Třída A+++</span><span class="tag">Chytrá regulace</span><span class="tag">Stabilní teplota</span>',
    why1_p1="Thermoris™ sám moduluje výkon a během pár minut dosáhne nastavené teploty, aniž by běžel neustále na maximum.",
    why1_p2="<strong>Ideální teplota za 10 minut. Stálé klima. Nižší spotřeba.</strong>",
    why1_p3="Udrží zvolené nastavení po celý den a využívá jen potřebnou energii.",
    why1_alt="Thermoris™ energetická třída A+++",
    why2_eye="02 — Řešení na celý rok, v každé sezóně",
    why2_h3="Čtyři funkce v jedné jednotce",
    why2_tags='<span class="tag">Chlazení</span><span class="tag">Vytápění</span><span class="tag">Odvlhčování</span><span class="tag">Čištění vzduchu</span>',
    why2_p1="Jeden systém 4 v 1, který chladí, topí, odvlhčuje a čistí vzduch po celý rok.",
    why2_p2="<strong>Tepelný komfort za 10 minut — vlhkost i kvalita vzduchu pod kontrolou.</strong>",
    why2_p3="Nahradí více přístrojů a sám se přizpůsobuje podmínkám v místnosti.",
    why2_alt="Thermoris™ — 4 provozní režimy",
    why3_eye="03 — Zdravější prostředí bez prachu, pylu a pachů",
    why3_h3="Víceúrovňová filtrace pro každodenní pohodu",
    why3_tags='<span class="tag">HEPA H13</span><span class="tag">Aktivní uhlí</span><span class="tag">Až 99,8 % nečistot</span>',
    why3_p1="Thermoris™ řídí klima a současně čistí vzduch: předfiltr zachytí prach, chlupy a pyl; HEPA H13 jemné částice a PM2.5; aktivní uhlí snižuje kouř a zápach.",
    why3_p2="Jedním přístrojem sladíte <strong>teplotu, vlhkost i kvalitu vzduchu</strong>.",
    why3_p3="Thermoris™ zpříjemní domov bez hromady dalších zařízení.",
    why3_alt="Thermoris™ — víceúrovňová filtrace",
    compare_label="Rychlé srovnání",
    compare_h2="PROČ THERMORIS™ NAHRAZÍ VÍCE PŘÍSTROJŮ NAJEDNOU",
    compare_th_old="Klasická klimatizace",
    reviews_h2="DOPORUČUJÍ NAŠI ZÁKAZNÍCI",
    reviews_sub="Vynikající hodnocení: 4,8/5 z více než 2 476 ověřených recenzí",
    rev1_p="«Hledal jsem jeden přístroj na všechny sezóny. Místnost se rychle vyhřeje nebo ochladí a z telefonu ovládám vše. Používáme ho skoro denně.»",
    rev1_a="Andrea Conti — Praha, ověřený nákup",
    rev1_alt="Recenze Thermoris™ Andrea",
    rev2_p="«Nejdřív pro ložnici, teď ve všech pokojích. Praktické: chladí, topí a odvádí přebytečnou vlhkost. Velmi jednoduché.»",
    rev2_a="Giulia Ricci — Brno, ověřený nákup",
    rev2_alt="Recenze Thermoris™ Giulia",
    rev3_p="«Doma často vlhkost, odvlhčování je super. Vzduch je příjemnější a z telefonu ovládám snadno. Spokojený nákup.»",
    rev3_a="Paolo Ferrari — Ostrava, ověřený nákup",
    rev3_alt="Recenze Thermoris™ Paolo",
    kit_eye='<span class="eyebrow">V balení.</span>',
    kit_h2="THERMORIS™ — JEDNO ZAŘÍZENÍ MÍSTO ČTYŘ",
    kit_h3="Kompletní sada Thermoris™ v akci",
    kit_alt="Kompletní sada Thermoris™ v akci",
    kit_promo1="CHLAZENÍ + VYTÁPĚNÍ + ODVLHČOVÁNÍ + ČIŠTĚNÍ VZDUCHU",
    kit_promo2="4 FUNKCE. 1 THERMORIS™. POHODA V KAŽDÉ SEZÓNĚ.",
    kit_promo_accent_tpl="−50 % JEN DNES",
    faq_h2="ČASTÉ DOTAZY",
    footer_blurb="Užitečné produkty pro každodenní život, doručení za 24–48 hodin s dobírkou.",
    footer_ai="Některé obrázky na této stránce byly vytvořeny nebo upraveny s pomocí umělé inteligence a slouží pouze k ilustraci. Nemusí věrně odpovídat skutečnému vzhledu, rozměrům, barvám, vlastnostem ani výkonu produktu.",
    footer_info_h='<h4 class="site-footer__heading">Informace</h4>',
    footer_contact_h='<h4 class="site-footer__heading">Kontakt</h4>',
    footer_rights="— Všechna práva vyhrazena.",
)

SK = mutate(
    CS,
    stock_left='<span class="left">Dostupnosť:</span>',
    title="Thermoris™ — Klimatický systém 4 v 1 | −50 % len dnes",
    submitting="Odosielanie...",
    cookie_accept="Prijať",
    cookie_learn="Zistiť viac",
    topbar="🔥 LEN DNES: −50 % + DOPRAVA ZDARMA — PLATBA NA DOBIERKU 🔥",
    feat1_p="Rýchle doručenie po celom Slovensku",
    feat2_h="Platba na dobierku",
    live_html="<strong>41 ľudí</strong> si práve pozerá Thermoris™",
    live_js="el.innerHTML = '<strong>' + count + ' ľudí</strong> si práve pozerá Thermoris™';",
    order_sub="Vyplňte formulár: operátor vám zavolá a potvrdí objednávku aj doručenie.",
    cta_order="OBJEDNAŤ THERMORIS™ SO −50% →",
    compare_h2="PREČO THERMORIS™ NAHRAZUJE VIAC PRÍSTROJOV NARAZ",
    reviews_h2="ODPORÚČAJÚ NAŠI ZÁKAZNÍCI",
    rev1_a="Andrea Conti — Bratislava, overený nákup",
    rev2_a="Giulia Ricci — Košice, overený nákup",
    rev3_a="Paolo Ferrari — Žilina, overený nákup",
    kit_eye='<span class="eyebrow">V balení.</span>',
    faq_h2="ČASTÉ OTÁZKY",
    footer_rights="— Všetky práva vyhradené.",
)

from thermoris_langs.pack_defs.lt_el_tables import EL, LT  # noqa: E402
from thermoris_langs.pack_defs.south_eu_tables import HR, HU, LV, SI  # noqa: E402
from thermoris_langs.pack_defs.western_tables import DE, ES, PL, PT  # noqa: E402
from thermoris_langs.pack_defs import text_tables_extra as extra  # noqa: E402

LANG_TABLES = {
    "cs": CS,
    "sk": SK,
    "de": DE,
    "es": ES,
    "pl": PL,
    "pt": PT,
    "hr": HR,
    "hu": HU,
    "sl": SI,
    "lv": LV,
    "lt": LT,
    "el": EL,
    **extra.LANG_TABLES,
}


def main() -> None:
    body = "# -*- coding: utf-8 -*-\nfrom __future__ import annotations\n\nLANG_TABLES = "
    body += repr(LANG_TABLES)
    body += "\n"
    OUT.write_text(body, encoding="utf-8")
    print("wrote", OUT, "langs", sorted(LANG_TABLES))


if __name__ == "__main__":
    main()
