# -*- coding: utf-8 -*-
"""Ventarix™ — Italian HTML substring replacements for campaign geos."""

from __future__ import annotations

from ventarix_locale_data import FOOTER_COUNTRY, FOOTER_LABELS

DOMAIN = "https://shopbrelon.com"

CAMPAIGNS: list[dict] = [
    {"geo": "ro", "offer_id": 1298, "price": 549, "currency": "RON", "lang": "ro"},
    {"geo": "es", "offer_id": 3061, "price": 96, "currency": "EUR", "lang": "es"},
    {"geo": "de", "offer_id": 3063, "price": 109, "currency": "EUR", "lang": "de"},
    {"geo": "pl", "offer_id": 3065, "price": 369, "currency": "PLN", "lang": "pl"},
    {"geo": "hu", "offer_id": 3066, "price": 29999, "currency": "HUF", "lang": "hu"},
    {"geo": "sk", "offer_id": 3292, "price": 99, "currency": "EUR", "lang": "sk"},
    {"geo": "si", "offer_id": 3293, "price": 99, "currency": "EUR", "lang": "sl"},
    {"geo": "hr", "offer_id": 3294, "price": 109, "currency": "EUR", "lang": "hr"},
    {"geo": "pt", "offer_id": 3344, "price": 89, "currency": "EUR", "lang": "pt"},
    {"geo": "cz", "offer_id": 3354, "price": 2390, "currency": "CZK", "lang": "cs"},
    {"geo": "lv", "offer_id": 4243, "price": 99, "currency": "EUR", "lang": "lv"},
]

PHONE_PLACEHOLDER: dict[str, str] = {
    "ro": "+40 712 345 678",
    "es": "+34 612 345 678",
    "de": "+49 151 23456789",
    "pl": "+48 512 345 678",
    "hu": "+36 30 123 4567",
    "sk": "+421 912 345 678",
    "si": "+386 31 234 567",
    "hr": "+385 91 234 5678",
    "pt": "+351 912 345 678",
    "cz": "+420 601 123 456",
    "lv": "+371 2123 4567",
}

_NAME_PLACEHOLDER: dict[str, str] = {
    "ro": "Ion Popescu",
    "es": "María García",
    "de": "Anna Müller",
    "pl": "Anna Kowalska",
    "hu": "Kovács Anna",
    "sk": "Mária Nováková",
    "si": "Ana Novak",
    "hr": "Ana Horvat",
    "pt": "Ana Silva",
    "cz": "Marie Nováková",
    "lv": "Līga Bērziņa",
}

_ADDRESS_PLACEHOLDER: dict[str, str] = {
    "ro": "Strada Victoriei 10, București",
    "es": "Calle Mayor 10, 28013 Madrid",
    "de": "Hauptstraße 10, 10115 Berlin",
    "pl": "ul. Marszałkowska 10, 00-590 Warszawa",
    "hu": "Fő utca 10., 1051 Budapest",
    "sk": "Hlavná 10, 811 01 Bratislava",
    "si": "Slovenska cesta 10, 1000 Ljubljana",
    "hr": "Ilica 10, 10000 Zagreb",
    "pt": "Rua Augusta 10, 1100-053 Lisboa",
    "cz": "Václavské náměstí 10, 110 00 Praha",
    "lv": "Brīvības iela 10, LV-1010 Rīga",
}

_CAMPAIGN_BY_GEO = {c["geo"]: c for c in CAMPAIGNS}


def _campaign(geo: str) -> dict:
    try:
        return _CAMPAIGN_BY_GEO[geo]
    except KeyError:
        raise KeyError(f"Unknown geo: {geo}") from None


def _space_thousands(n: int) -> str:
    return f"{n:,}".replace(",", " ")


def fmt_now(now: float | int, currency: str) -> str:
    amount = int(round(float(now)))
    if currency == "EUR":
        return f"{amount} €"
    if currency == "PLN":
        return f"{amount} zł"
    if currency == "HUF":
        return f"{_space_thousands(amount)} Ft"
    if currency == "CZK":
        return f"{_space_thousands(amount)} Kč"
    if currency == "RON":
        return f"{amount} lei"
    raise ValueError(f"Unsupported currency: {currency}")


def fmt_was(now: float | int, currency: str) -> str:
    return fmt_now(float(now) * 2, currency)


def _footer_nav(geo: str, labels: tuple[str, ...]) -> list[tuple[str, str]]:
    about, contact, privacy, terms, cookie, ship, refund = labels
    return [
        ('<li><a href="/it/about-us.html">Chi siamo</a></li>', f'<li><a href="/{geo}/about-us.html">{about}</a></li>'),
        ('<li><a href="/it/contact-us.html">Contattaci</a></li>', f'<li><a href="/{geo}/contact-us.html">{contact}</a></li>'),
        ('<li><a href="/it/privacy-policy.html">Privacy Policy</a></li>', f'<li><a href="/{geo}/privacy-policy.html">{privacy}</a></li>'),
        ('<li><a href="/it/terms-conditions.html">Termini e Condizioni</a></li>', f'<li><a href="/{geo}/terms-conditions.html">{terms}</a></li>'),
        ('<li><a href="/it/cookie-policy.html">Cookie Policy</a></li>', f'<li><a href="/{geo}/cookie-policy.html">{cookie}</a></li>'),
        ('<li><a href="/it/shipping-policy.html">Politica di spedizione</a></li>', f'<li><a href="/{geo}/shipping-policy.html">{ship}</a></li>'),
        ('<li><a href="/it/refund-policy.html">Politica di reso</a></li>', f'<li><a href="/{geo}/refund-policy.html">{refund}</a></li>'),
    ]


def _ty_footer_nav(geo: str, labels: tuple[str, ...]) -> list[tuple[str, str]]:
    about, contact, privacy, terms, cookie, ship, refund = labels
    return [
        ('<li><a href="/it/about-us.html">Chi siamo</a></li>', f'<li><a href="/{geo}/about-us.html">{about}</a></li>'),
        ('<li><a href="/it/contact-us.html">Contattaci</a></li>', f'<li><a href="/{geo}/contact-us.html">{contact}</a></li>'),
        ('<li><a href="/it/privacy-policy.html">Privacy Policy</a></li>', f'<li><a href="/{geo}/privacy-policy.html">{privacy}</a></li>'),
        ('<li><a href="/it/terms-conditions.html">Termini e Condizioni</a></li>', f'<li><a href="/{geo}/terms-conditions.html">{terms}</a></li>'),
        ('<li><a href="/it/cookie-policy.html">Cookie Policy</a></li>', f'<li><a href="/{geo}/cookie-policy.html">{cookie}</a></li>'),
        ('<li><a href="/it/shipping-policy.html">Politica di Spedizione</a></li>', f'<li><a href="/{geo}/shipping-policy.html">{ship}</a></li>'),
        ('<li><a href="/it/refund-policy.html">Politica di Rimborso</a></li>', f'<li><a href="/{geo}/refund-policy.html">{refund}</a></li>'),
    ]


def _price_pairs(campaign: dict, L: dict) -> list[tuple[str, str]]:
    price = campaign["price"]
    currency = campaign["currency"]
    now_s = fmt_now(price, currency)
    was_s = fmt_was(price, currency)
    it_now = "99 €"
    it_was = "198 €"
    pairs = [
        (it_was, was_s),
        (it_now, now_s),
        (
            '<p><span class="accent">SCONTO 50% — SOLO €99 INVECE DI €198!</span></p>',
            f'<p><span class="accent">{L["kit_promo_accent"]}</span></p>',
        ),
    ]
    return pairs


def _footer_lang(geo: str) -> str:
    if geo == "cz":
        return "cs"
    if geo == "si":
        return "sl"
    return geo


def _pairs_from_map(mapping: dict[str, str]) -> list[tuple[str, str]]:
    return sorted(mapping.items(), key=lambda x: -len(x[0]))


def build_landing_map(geo: str, L: dict) -> dict[str, str]:
    from ventarix_i18n_constants import COMPARE_IT, KIT_ITEMS_IT, LIVE_JS_IT, WHY1_TAGS_IT, WHY2_TAGS_IT, WHY3_TAGS_IT

    rows: dict[str, str] = {
        "Ventarix™ — Riscaldamento potente e risparmio energia | −50%": L["title"],
        "Ventarix™: calore potente in 10 minuti fino a 90 m², classe A+++ e controllo intelligente. Quattro funzioni in un solo dispositivo. Spedizione gratuita e pagamento alla consegna.": L[
            "description"
        ],
        "Invio in corso...": L["submitting"],
        "Usiamo cookie tecnici e di terze parti per migliorare la tua esperienza e per analisi.": L["cookie_text"],
        "Accetta": L["cookie_accept"],
        "Scopri di più": L["cookie_learn"],
        "🔥 SOLO OGGI: −50% + SPEDIZIONE GRATUITA — PAGAMENTO ALLA CONSEGNA 🔥": L["topbar"],
        "<strong>4,8/5</strong> — Più di <strong>10.000 clienti soddisfatti</strong>": L["rating"],
        "🤖 Controllo AI + 🔄 4 funzioni in 1 + ⚡ Classe A+++": L["gift_strip"],
        "BASTA SOFFRIRE IL FREDDO IN CASA E PAGARE BOLLETTE DEL RISCALDAMENTO ESAGERATE — SCEGLI VENTARIX™!": L["h1"],
        '<p class="lead hero-lead-intro"><strong>Condizionatore elettrico di nuova generazione — calore rapido in soli 10 minuti per ambienti fino a 90 m²!</strong> Efficienza energetica A+++, mantenimento automatico della temperatura, regolazione intelligente dei consumi e controllo tramite smartphone, telecomando o display touchscreen.</p>': L[
            "lead"
        ],
        "Ventarix™ — prodotto e interfaccia touchscreen": L["hero_alt"],
        "ORDINA VENTARIX™ CON IL 50% DI SCONTO →": L["cta"],
        "🔒 Nessun pagamento anticipato · Nessuna carta richiesta · Paghi solo alla consegna": L["form_note_hero"],
        "VANTAGGI PRINCIPALI": L["section_benefits"],
        "CONSEGNA GRATUITA": L["feat1_h"],
        "Arrivo rapido entro 24–48 ore": L["feat1_p"],
        "PAGAMENTO IN CONTRASSEGNO": L["feat2_h"],
        "Nessun anticipo, nessuna carta obbligatoria": L["feat2_p"],
        "GARANZIA 4 ANNI": L["feat3_h"],
        "Tutela del tuo acquisto per 48 mesi": L["feat3_p"],
        "CALDO IN 10 MINUTI": L["feat4_h"],
        "Riscaldamento confortevole senza unità esterna": L["feat4_p"],
        "OFFERTA LIMITATA": L["section_limited"],
        "⏰ LO SCONTO DEL 50% SCADE TRA": L["countdown_label"],
        "Ore": L["cd_h"],
        "Min": L["cd_m"],
        "Sec": L["cd_s"],
        '<span class="left">Disponibilità:</span>': L["stock_left"],
        '<span class="right">Ultimi pezzi al prezzo promozionale</span>': L["stock_right"],
        "<strong>41 persone</strong> stanno guardando Ventarix™ in questo momento": L["live_html"],
        "Prenota Ventarix™ al prezzo scontato": L["order_h2"],
        "Compila il modulo: un operatore ti richiamerà per confermare l'ordine e pianificare la spedizione del kit.": L[
            "order_sub"
        ],
        "Nome e Cognome*": L["label_name"],
        "Numero di Telefono*": L["label_phone"],
        "Indirizzo di consegna*": L["label_address"],
        'placeholder="Marco Rossi"': f'placeholder="{_NAME_PLACEHOLDER[geo]}"',
        "+39 333 123 4567": PHONE_PLACEHOLDER[geo],
        "Via Roma 10, 00100 Roma": _ADDRESS_PLACEHOLDER[geo],
        "🔒 Senza pagamento anticipato · Consegna in 24–48 ore · Pagamento alla consegna": L["form_note_order"],
        "01 — POTENZA TERMICA ED EFFICIENZA": L["why1_eye"],
        "CALORE IN SOLI 10 MINUTI — FINO A 90 M² SENZA BOLLETTE SALTATE!": L["why1_h3"],
        WHY1_TAGS_IT: L["why1_tags"],
        "Basta climatizzatori che scaldano poco e fanno lievitare le utenze! <strong>Ventarix™ riscalda gli spazi in tempi brevi, distribuisce il calore in modo uniforme e mantiene il comfort anche nelle giornate più rigide!</strong> L'efficienza di classe A+++ permette un controllo intelligente dei consumi. <strong>Più calore, meno sprechi!</strong>": L[
            "why1_p"
        ],
        "Ventarix™ — riscaldamento potente e risparmio energetico": L["why1_alt"],
        "02 — TECNOLOGIA SMART PER IL BENESSERE": L["why2_eye"],
        "CONTROLLO TEMPERATURA CON AI — GESTISCI IL CALORE DA SMARTPHONE, TELECOMANDO O TOUCHSCREEN!": L["why2_h3"],
        WHY2_TAGS_IT: L["why2_tags"],
        "<strong>Controllo AI · Display touchscreen · Wi-Fi · Telecomando</strong>": L["why2_p1"],
        "<strong>Addio a continue regolazioni manuali!</strong> Ventarix™ mantiene da solo la temperatura scelta, mentre <strong>l'app sullo smartphone, il telecomando e il display touchscreen</strong> ti consentono di gestire ogni modalità con facilità. <strong>Comfort massimo con un solo tocco!</strong>": L[
            "why2_p2"
        ],
        "Ventarix™ — controllo intelligente con AI": L["why2_alt"],
        "03 — QUATTRO FUNZIONI IN UN SOLO CORPO": L["why3_eye"],
        "PERCHÉ ACQUISTARE 4 APPARECCHI DIVERSI QUANDO VENTARIX™ LI RACCHIUDE TUTTI?": L["why3_h3"],
        WHY3_TAGS_IT: L["why3_tags"],
        "Smetti di investire in elettrodomestici separati a ogni stagione! <strong>Ventarix™ integra riscaldamento, raffrescamento, deumidificazione e purificazione dell'aria</strong> in un'unica unità compatta. <strong>Il doppio filtro HEPA e carbone attivo trattiene polvere e attenua gli odori sgradevoli.</strong> Senza unità esterna né installazioni complesse! <strong>Un solo dispositivo per comfort tutto l'anno e aria più pulita!</strong>": L[
            "why3_p"
        ],
        "Ventarix™ — 4 funzioni in un solo dispositivo": L["why3_alt"],
        "CONFRONTO RAPIDO": L["compare_label"],
        "PERCHÉ SPENDERE DI PIÙ PER UN CLIMA TRADIZIONALE QUANDO VENTARIX™ OFFRE DI PIÙ?": L["compare_h2"],
        "Condizionatore tradizionale": L["compare_th_old"],
        "CONSIGLIATO DAI NOSTRI CLIENTI": L["reviews_h2"],
        "Valutazione eccellente: 4,8/5 su oltre 2.476 recensioni verificate": L["reviews_sub"],
        "Recensione — Giulia": L["rev1_h"],
        "«L'ho comprato per il salotto perché d'inverno faceva sempre un po' freddo. Ora la stanza si scalda velocemente e il condizionatore è davvero silenzioso. Sono molto soddisfatta, proprio quello che cercavo!»": L[
            "rev1_p"
        ],
        "Giulia Ricci — Acquisto verificato": L["rev1_a"],
        "Recensione Ventarix™ — Riscaldamento": L["rev1_alt"],
        "Recensione — Marco": L["rev2_h"],
        "«Ottimo condizionatore! Riscalda velocemente la stanza, è silenzioso e mantiene bene la temperatura. L'ho installato senza problemi, sono davvero soddisfatto dell'acquisto!»": L[
            "rev2_p"
        ],
        "Marco Rossi — Acquisto verificato": L["rev2_a"],
        "Recensione Ventarix™ — Marco": L["rev2_alt"],
        "Recensione — Anna": L["rev3_h"],
        "«Prima dovevo regolare continuamente il vecchio condizionatore. Con questo imposto la temperatura e rimane stabile da sola. Comodissimo, soprattutto di notte!»": L[
            "rev3_p"
        ],
        "Anna Moretti — Acquisto verificato": L["rev3_a"],
        "Recensione Ventarix™ — Anna": L["rev3_alt"],
        "4 FUNZIONI PER IL COMFORT IN OGNI STAGIONE": L["kit_eye"],
        "VENTARIX™ — CALORE POTENTE E GESTIONE INTELLIGENTE IN UN SOLO DISPOSITIVO!": L["kit_h2"],
        "KIT COMPLETO VENTARIX™ CON IL 50% DI SCONTO": L["kit_h3"],
        "Kit completo Ventarix™ con sconto del 50%": L["kit_alt"],
        "BASTA PAGARE TROPPO PER IL RISCALDAMENTO — SCEGLI UN COMFORT INTELLIGENTE!": L["kit_promo1"],
        "Prodotti utili per la vita quotidiana, consegna in 24-48 ore con pagamento alla consegna.": L["footer_blurb"],
        '<h4 class="site-footer__heading">Informazioni</h4>': L["footer_info_h"],
        '<h4 class="site-footer__heading">Contatti</h4>': L["footer_contact_h"],
        "— Tutti i diritti riservati.": L["footer_rights"],
        "Estados Unidos": FOOTER_COUNTRY[_footer_lang(geo)],
        LIVE_JS_IT: L["live_js"],
    }
    for (it_row, it_old, it_win), (loc_row, loc_old, loc_win) in zip(COMPARE_IT, L["compare_rows"], strict=True):
        rows[it_row] = loc_row
        rows[it_old] = loc_old
        rows[it_win] = loc_win
    for it_item, loc_item in zip(KIT_ITEMS_IT, L["kit_items"], strict=True):
        rows[it_item] = loc_item
    for it_link, loc_link in _footer_nav(geo, L["nav_labels"]):
        rows[it_link] = loc_link
    return rows


def get_landing_replacements(geo: str) -> list[tuple[str, str]]:
    from ventarix_all_pairs import locale_strings

    c = _campaign(geo)
    L = locale_strings(geo, c)
    mapping = build_landing_map(geo, L)
    for old, new in _price_pairs(c, L):
        mapping[old] = new
    return _pairs_from_map(mapping)


def get_ty_replacements(geo: str) -> list[tuple[str, str]]:
    from ventarix_all_pairs import ty_strings

    mapping = dict(ty_strings(geo))
    labels = FOOTER_LABELS[_footer_lang(geo)]
    for it_link, loc_link in _ty_footer_nav(geo, labels):
        mapping[it_link] = loc_link
    return _pairs_from_map(mapping)
