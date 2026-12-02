# -*- coding: utf-8 -*-
"""Thermoris™ — Italian HTML substring replacements for campaign geos."""

from __future__ import annotations

from thermoris_locale_data import DESC_COUNTRY, FOOTER_COUNTRY, FOOTER_LABELS

DOMAIN = "https://shopbrelon.com"

CAMPAIGNS: list[dict] = [
    {"geo": "ro", "offer_id": 763, "price": 379, "currency": "RON", "lang": "ro"},
    {"geo": "cz", "offer_id": 1077, "price": 1799, "currency": "CZK", "lang": "cs"},
    {"geo": "si", "offer_id": 1078, "price": 69.99, "currency": "EUR", "lang": "sl"},
    {"geo": "sk", "offer_id": 1079, "price": 69.99, "currency": "EUR", "lang": "sk"},
    {"geo": "pl", "offer_id": 1262, "price": 299, "currency": "PLN", "lang": "pl"},
    {"geo": "pt", "offer_id": 1673, "price": 89, "currency": "EUR", "lang": "pt"},
    {"geo": "gr", "offer_id": 1737, "price": 89, "currency": "EUR", "lang": "el"},
    {"geo": "hr", "offer_id": 1851, "price": 99, "currency": "EUR", "lang": "hr"},
    {"geo": "es", "offer_id": 2283, "price": 89, "currency": "EUR", "lang": "es"},
    {"geo": "de", "offer_id": 2285, "price": 89, "currency": "EUR", "lang": "de"},
    {"geo": "hu", "offer_id": 2919, "price": 29999, "currency": "HUF", "lang": "hu"},
    {"geo": "lt", "offer_id": 3343, "price": 99, "currency": "EUR", "lang": "lt"},
    {"geo": "lv", "offer_id": 3426, "price": 99, "currency": "EUR", "lang": "lv"},
]

PHONE_PLACEHOLDER: dict[str, str] = {
    "ro": "+40 712 345 678",
    "cz": "+420 601 123 456",
    "si": "+386 31 234 567",
    "sk": "+421 912 345 678",
    "pl": "+48 512 345 678",
    "pt": "+351 912 345 678",
    "gr": "+30 691 234 5678",
    "hr": "+385 91 234 5678",
    "es": "+34 612 345 678",
    "de": "+49 151 23456789",
    "hu": "+36 30 123 4567",
    "lt": "+370 612 34567",
    "lv": "+371 2123 4567",
}

_NAME_PLACEHOLDER: dict[str, str] = {
    "ro": "Ion Popescu",
    "cz": "Marie Nováková",
    "si": "Ana Novak",
    "sk": "Mária Nováková",
    "pl": "Anna Kowalska",
    "pt": "Ana Silva",
    "gr": "Μαρία Παπαδοπούλου",
    "hr": "Ana Horvat",
    "es": "María García",
    "de": "Anna Müller",
    "hu": "Kovács Anna",
    "lt": "Ona Petrauskienė",
    "lv": "Līga Bērziņa",
}

_ADDRESS_PLACEHOLDER: dict[str, str] = {
    "ro": "Strada Victoriei 10, București",
    "cz": "Václavské náměstí 10, 110 00 Praha",
    "si": "Slovenska cesta 10, 1000 Ljubljana",
    "sk": "Hlavná 10, 811 01 Bratislava",
    "pl": "ul. Marszałkowska 10, 00-590 Warszawa",
    "pt": "Rua Augusta 10, 1100-053 Lisboa",
    "gr": "Οδός Ερμού 10, 105 63 Αθήνα",
    "hr": "Ilica 10, 10000 Zagreb",
    "es": "Calle Mayor 10, 28013 Madrid",
    "de": "Hauptstraße 10, 10115 Berlin",
    "hu": "Fő utca 10., 1051 Budapest",
    "lt": "Gedimino pr. 10, 01103 Vilnius",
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


def _fmt_eur(amount: float) -> str:
    if abs(amount - round(amount)) < 0.001:
        return f"{int(round(amount))} €"
    s = f"{amount:.2f}".replace(".", ",")
    return f"{s} €"


def fmt_now(now: float | int, currency: str) -> str:
    amount = float(now)
    if currency == "EUR":
        return _fmt_eur(amount)
    if currency == "PLN":
        return f"{int(round(amount))} zł"
    if currency == "HUF":
        return f"{_space_thousands(int(round(amount)))} Ft"
    if currency == "CZK":
        return f"{_space_thousands(int(round(amount)))} Kč"
    if currency == "RON":
        return f"{int(round(amount))} lei"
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


def _price_pairs(campaign: dict) -> list[tuple[str, str]]:
    now_s = fmt_now(campaign["price"], campaign["currency"])
    was_s = fmt_was(campaign["price"], campaign["currency"])
    return [
        ("138 €", was_s),
        ("69 €", now_s),
    ]


def _footer_lang(geo: str) -> str:
    if geo == "cz":
        return "cs"
    if geo == "si":
        return "sl"
    if geo == "gr":
        return "el"
    return geo


def _pairs_from_map(mapping: dict[str, str]) -> list[tuple[str, str]]:
    return sorted(mapping.items(), key=lambda x: -len(x[0]))


def build_landing_map(geo: str, L: dict) -> dict[str, str]:
    from thermoris_i18n_constants import (
        COMPARE_IT,
        FAQ_IT,
        KIT_ITEMS_IT,
        LIVE_JS_IT,
        WHY1_TAGS_IT,
        WHY2_TAGS_IT,
        WHY3_TAGS_IT,
    )

    country = DESC_COUNTRY[geo]
    it_desc = (
        "Thermoris™: clima confortevole in casa tutto l'anno in circa 10 minuti. "
        "Classe A+++, filtri HEPA H13 e carboni attivi. Quattro funzioni senza unità esterna. "
        "Pagamento alla consegna in Italia."
    )

    rows: dict[str, str] = {
        "Thermoris™ — Sistema climatico 4-in-1 | −50% Solo Oggi": L["title"],
        it_desc: L["description"],
        "Invio in corso...": L["submitting"],
        "Usiamo cookie tecnici e di terze parti per migliorare la tua esperienza e per analisi.": L["cookie_text"],
        "Accetta": L["cookie_accept"],
        "Scopri di più": L["cookie_learn"],
        "🔥 SOLO OGGI: −50% + SPEDIZIONE GRATUITA — PAGAMENTO ALLA CONSEGNA 🔥": L["topbar"],
        "<strong>4,8/5</strong> — Oltre <strong>10.000 clienti soddisfatti</strong>": L["rating"],
        "🌡️ Regolazione intelligente + 🌬️ Filtrazione multilivello + ⚡ Classe A+++": L["gift_strip"],
        "PERCHÉ DEVI SOFFRIRE IL FREDDO IN CASA TUA E ASPETTARE CHE ACCENDANO IL RISCALDAMENTO?": L["h1"],
        '<p class="lead">Dimentica le stanze fredde, le stufe aggiuntive e le bollette del riscaldamento troppo alte! <strong>Thermoris™</strong> riscalda rapidamente la tua casa fino a 90 m² in soli 10 minuti e regola automaticamente la potenza per evitare inutili sprechi di energia! <strong>Classe A+++ e 4 funzioni in un unico dispositivo!</strong> Riscalda d\'inverno, raffresca d\'estate, deumidifica e purifica l\'aria — senza unità esterna né installazioni complicate!</p>': L[
            "lead"
        ],
        "Thermoris™ — sistema climatico 4-in-1 per la casa": L["hero_alt"],
        "VOGLIO THERMORIS™ SUBITO →": L["cta_hero"],
        "🔒 Nessun pagamento anticipato · Nessuna carta richiesta · Paghi solo alla consegna": L["form_note_hero"],
        "Consegna in 24-48 ore": L["feat1_h"],
        "Spedizione rapida in tutta Italia": L["feat1_p"],
        "Pagamento alla consegna": L["feat2_h"],
        "Paghi solo quando ricevi il prodotto": L["feat2_p"],
        "Garanzia di 2 anni": L["feat3_h"],
        "Copertura ufficiale inclusa": L["feat3_p"],
        "Reso entro 30 giorni": L["feat4_h"],
        "Rimborso semplice e gratuito.": L["feat4_p"],
        "⏰ LO SCONTO DEL 50% TERMINA TRA": L["countdown_label"],
        "Ore": L["cd_h"],
        "Min": L["cd_m"],
        "Sec": L["cd_s"],
        '<span class="left">Disponibilità:</span>': L["stock_left"],
        '<span class="right">Ultimi pezzi al prezzo promozionale</span>': L["stock_right"],
        "<strong>41 persone</strong> stanno guardando Thermoris™ in questo momento": L["live_html"],
        "Prenota Thermoris™ al prezzo scontato": L["order_h2"],
        "Compila il modulo. Un operatore ti contatterà per confermare l'ordine e organizzare la spedizione del kit.": L[
            "order_sub"
        ],
        "Nome e Cognome*": L["label_name"],
        "Numero di Telefono*": L["label_phone"],
        "Indirizzo di consegna*": L["label_address"],
        'placeholder="Marco Rossi"': f'placeholder="{_NAME_PLACEHOLDER[geo]}"',
        "+39 333 123 4567": PHONE_PLACEHOLDER[geo],
        "Via Roma 10, 00100 Roma": _ADDRESS_PLACEHOLDER[geo],
        "ORDINA THERMORIS™ CON −50% →": L["cta_order"],
        "🔒 Senza pagamento anticipato · Consegna in 24–48 ore · Pagamento alla consegna": L["form_note_order"],
        "01 — Efficienza A+++ con risparmio fino al 93% sull'energia": L["why1_eye"],
        "Il comfort che desideri in 10 minuti, con meno dispersioni": L["why1_h3"],
        WHY1_TAGS_IT: L["why1_tags"],
        "Thermoris™ modula da solo la potenza e porta l'ambiente alla temperatura impostata in pochi minuti, senza restare costantemente al massimo.": L[
            "why1_p1"
        ],
        "<strong>Temperatura ideale in 10 minuti. Clima costante. Consumi più contenuti.</strong>": L["why1_p2"],
        "Mantiene per tutta la giornata le impostazioni scelte, utilizzando solo l'energia effettivamente necessaria.": L[
            "why1_p3"
        ],
        "Thermoris™ classe energetica A+++": L["why1_alt"],
        "02 — Una soluzione per tutto l'anno, in ogni stagione": L["why2_eye"],
        "Quattro funzioni in un'unica unità": L["why2_h3"],
        WHY2_TAGS_IT: L["why2_tags"],
        "Un solo sistema 4-in-1 che raffredda, scalda, deumidifica e purifica l'aria per tutto il calendario.": L[
            "why2_p1"
        ],
        "<strong>Obiettivo termico in 10 minuti, con umidità e qualità dell'aria sempre sotto controllo.</strong>": L[
            "why2_p2"
        ],
        "Sostituisce più apparecchi separati e si regola da solo in base alle condizioni della stanza.": L["why2_p3"],
        "Thermoris™ — 4 modalità di funzionamento": L["why2_alt"],
        "03 — Ambiente più salubre, lontano da polvere, pollini e odori": L["why3_eye"],
        "Filtrazione a più livelli per il benessere di tutti i giorni": L["why3_h3"],
        WHY3_TAGS_IT: L["why3_tags"],
        "Thermoris™ gestisce il clima e, nello stesso momento, depura l'aria: il pre-filtro trattiene polvere, capelli, pollini e peli; l'HEPA H13 blocca particelle fini e PM2.5; i carboni attivi riducono fumo e cattivi odori.": L[
            "why3_p1"
        ],
        'Con un solo apparecchio coordini <strong>temperatura, umidità e qualità dell\'aria</strong>.': L["why3_p2"],
        "Thermoris™ rende la casa più confortevole senza affollare l'ambiente con dispositivi diversi.": L["why3_p3"],
        "Thermoris™ — filtrazione multilivello": L["why3_alt"],
        "Confronto rapido": L["compare_label"],
        "PERCHÉ THERMORIS™ SOSTITUISCE PIÙ APPARECCHI IN UNO": L["compare_h2"],
        "Condizionatore tradizionale": L["compare_th_old"],
        "CONSIGLIATO DAI NOSTRI CLIENTI": L["reviews_h2"],
        "Valutazione eccellente: 4,8/5 su oltre 2.476 recensioni verificate": L["reviews_sub"],
        "«Cercavo un unico apparecchio per tutte le stagioni. La stanza si scalda o si raffredda in fretta e dal telefono comando tutto. Lo accendiamo quasi ogni giorno.»": L[
            "rev1_p"
        ],
        "Andrea Conti — Milano, Acquisto verificato": L["rev1_a"],
        "Recensione Thermoris™ Andrea": L["rev1_alt"],
        "«All'inizio l'avevamo preso per la camera da letto, ma ora lo utilizziamo anche nelle altre stanze. Davvero pratico: raffresca, riscalda e toglie l'umidità in eccesso. Si usa in modo semplicissimo.»": L[
            "rev2_p"
        ],
        "Giulia Ricci — Lugano, Acquisto verificato": L["rev2_a"],
        "Recensione Thermoris™ Giulia": L["rev2_alt"],
        "«In casa accumuliamo spesso umidità, e la deumidificazione è utilissima. L'aria ora è più gradevole e gestirlo dallo smartphone è comodissimo. Un acquisto di cui sono contento.»": L[
            "rev3_p"
        ],
        "Paolo Ferrari — San Marino, Acquisto verificato": L["rev3_a"],
        "Recensione Thermoris™ Paolo": L["rev3_alt"],
        '<span class="eyebrow">Nella confezione.</span>': L["kit_eye"],
        "THERMORIS™ — UN DISPOSITIVO AL POSTO DI QUATTRO": L["kit_h2"],
        "Kit completo Thermoris™ in promozione": L["kit_h3"],
        "Kit completo Thermoris™ in promozione": L["kit_alt"],
        "RAFFRESCAMENTO + RISCALDAMENTO + DEUMIDIFICAZIONE + PURIFICAZIONE DELL'ARIA": L["kit_promo1"],
        "4 FUNZIONI. 1 THERMORIS™. COMFORT IN OGNI STAGIONE.": L["kit_promo2"],
        '<p class="accent">−50% SOLO OGGI</p>': f'<p class="accent">{L["kit_promo_accent"]}</p>',
        "DOMANDE FREQUENTI": L["faq_h2"],
        "Prodotti utili per la vita quotidiana, consegna in 24-48 ore con pagamento alla consegna.": L["footer_blurb"],
        "Alcune immagini presenti in questa pagina sono state generate o modificate con l’ausilio dell’intelligenza artificiale e sono utilizzate esclusivamente a scopo illustrativo. Potrebbero non rappresentare fedelmente l’aspetto reale, le dimensioni, i colori, le caratteristiche o le prestazioni del prodotto.": L[
            "footer_ai"
        ],
        '<h4 class="site-footer__heading">Informazioni</h4>': L["footer_info_h"],
        '<h4 class="site-footer__heading">Contatti</h4>': L["footer_contact_h"],
        "— Tutti i diritti riservati.": L["footer_rights"],
        "Estados Unidos": FOOTER_COUNTRY[_footer_lang(geo)],
        LIVE_JS_IT: L["live_js"],
        "Pagamento alla consegna in Italia.": f"Pagamento alla consegna {country}.",
    }
    for (it_row, it_old, it_win), (loc_row, loc_old, loc_win) in zip(COMPARE_IT, L["compare_rows"]):
        rows[it_row] = loc_row
        rows[it_old] = loc_old
        rows[it_win] = loc_win
    for it_item, loc_item in zip(KIT_ITEMS_IT, L["kit_items"]):
        rows[it_item] = loc_item
    for (it_q, it_a), (loc_q, loc_a) in zip(FAQ_IT, L["faq_pairs"]):
        rows[f"<span>{it_q}</span>"] = f"<span>{loc_q}</span>"
        rows[f"<p>{it_a}</p>"] = f"<p>{loc_a}</p>"
    for it_link, loc_link in _footer_nav(geo, L["nav_labels"]):
        rows[it_link] = loc_link
    return rows


def get_landing_replacements(geo: str) -> list[tuple[str, str]]:
    from thermoris_all_pairs import locale_strings

    c = _campaign(geo)
    L = locale_strings(geo, c)
    mapping = build_landing_map(geo, L)
    for old, new in _price_pairs(c):
        mapping[old] = new
    return _pairs_from_map(mapping)


def get_ty_replacements(geo: str) -> list[tuple[str, str]]:
    from thermoris_all_pairs import locale_strings, ty_strings

    c = _campaign(geo)
    L = locale_strings(geo, c)
    mapping = dict(ty_strings(geo))
    mapping["Usiamo cookie tecnici e di terze parti per migliorare la tua esperienza e per analisi."] = L[
        "cookie_text"
    ]
    mapping["Accetta"] = L["cookie_accept"]
    mapping["Scopri di più"] = L["cookie_learn"]
    labels = FOOTER_LABELS[_footer_lang(geo)]
    for it_link, loc_link in _ty_footer_nav(geo, labels):
        mapping[it_link] = loc_link
    return _pairs_from_map(mapping)
