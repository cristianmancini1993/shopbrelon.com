# -*- coding: utf-8 -*-
"""Zerovex™ steam cleaner — Italian HTML substring replacements for campaign geos."""

from __future__ import annotations

from zerovex_locale_data import FOOTER_LABELS

DOMAIN = "https://shopbrelon.com"
FORM_ENDPOINT = "https://hook.eu2.make.com/5jm1wr067prhbwd892h9foji65o67us5"

CAMPAIGNS: list[dict] = [
    {"geo": "es", "offer_id": 4388, "price": 69, "currency": "EUR", "lang": "es"},
    {"geo": "pt", "offer_id": 4389, "price": 69, "currency": "EUR", "lang": "pt"},
    {"geo": "de", "offer_id": 4390, "price": 79, "currency": "EUR", "lang": "de"},
    {"geo": "pl", "offer_id": 4391, "price": 299, "currency": "PLN", "lang": "pl"},
    {"geo": "hu", "offer_id": 4392, "price": 29999, "currency": "HUF", "lang": "hu"},
    {"geo": "sk", "offer_id": 4393, "price": 69, "currency": "EUR", "lang": "sk"},
    {"geo": "cz", "offer_id": 4394, "price": 1599, "currency": "CZK", "lang": "cs"},
    {"geo": "lv", "offer_id": 4395, "price": 79, "currency": "EUR", "lang": "lv"},
]

PHONE_PLACEHOLDER: dict[str, str] = {
    "es": "+34 612 345 678",
    "pt": "+351 912 345 678",
    "de": "+49 151 23456789",
    "pl": "+48 512 345 678",
    "hu": "+36 30 123 4567",
    "sk": "+421 912 345 678",
    "cz": "+420 601 123 456",
    "lv": "+371 2123 4567",
}

_NAME_PLACEHOLDER: dict[str, str] = {
    "es": "María García",
    "pt": "Ana Silva",
    "de": "Anna Müller",
    "pl": "Anna Kowalska",
    "hu": "Kovács Anna",
    "sk": "Mária Nováková",
    "cz": "Marie Nováková",
    "lv": "Līga Bērziņa",
}

_ADDRESS_PLACEHOLDER: dict[str, str] = {
    "es": "Calle Mayor 10, 28013 Madrid",
    "pt": "Rua Augusta 10, 1100-053 Lisboa",
    "de": "Hauptstraße 10, 10115 Berlin",
    "pl": "ul. Marszałkowska 10, 00-590 Warszawa",
    "hu": "Fő utca 10., 1051 Budapest",
    "sk": "Hlavná 10, 811 01 Bratislava",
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
    raise ValueError(f"Unsupported currency: {currency}")


def fmt_was(now: float | int, currency: str) -> str:
    return fmt_now(float(now) * 2, currency)


def _faq_cash_ready(price_fmt: str) -> str:
    return f"<strong>{price_fmt}</strong>"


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
    price = campaign["price"]
    currency = campaign["currency"]
    now_s = fmt_now(price, currency)
    was_s = fmt_was(price, currency)
    now_compact = now_s.replace(" ", "")
    return [
        ("158 €", was_s),
        ("79 €", now_s),
        ("<strong>79€</strong>", _faq_cash_ready(now_compact)),
    ]


def _footer_lang(geo: str) -> str:
    return "cs" if geo == "cz" else geo


def _pairs_from_map(mapping: dict[str, str]) -> list[tuple[str, str]]:
    return sorted(mapping.items(), key=lambda x: -len(x[0]))


def build_landing_map(geo: str, L: dict) -> dict[str, str]:
    from zerovex_i18n_constants import (
        COMPARE_IT,
        FAQ_IT,
        KIT_ITEMS_IT,
        REVIEWS_EYE_IT,
        WHY1_TAGS_IT,
        WHY2_TAGS_IT,
        WHY3_TAGS_IT,
        WHY4_TAGS_IT,
    )

    rows: dict[str, str] = {
        "Zerovex™ — Pulitore a vapore 2500 W | −50% solo oggi": L["title"],
        "Zerovex™: pulitore a vapore multifunzione da 2500 W, serbatoio da 1200 ml, 6 livelli di vapore. Pagamento alla consegna, spedizione gratuita.": L[
            "description"
        ],
        "Invio in corso...": L["submitting"],
        "Utilizziamo cookie tecnici e di terze parti per migliorare la tua esperienza e per analisi.": L["cookie_text"],
        "Accetta": L["cookie_accept"],
        "Scopri di più": L["cookie_learn"],
        "🔥 SOLO OGGI: −50% + SPEDIZIONE GRATUITA — PAGAMENTO ALLA CONSEGNA 🔥": L["topbar"],
        "<strong>Zerovex™ — il potente pulitore a vapore contro il grasso incrostato e lo sporco più ostinato</strong>": L[
            "rating"
        ],
        "⚡ 2500 W · 💧 Serbatoio da 1200 ml · 🌿 Senza detergenti chimici aggressivi": L["gift_strip"],
        "BASTA PASSARE ORE A STROFINARE GRASSO INCROSTATO E SPORCO — PULISCI CON LA POTENZA DEL VAPORE!": L["h1"],
        '<span class="hl">Zerovex™</span> è un pulitore a vapore multifunzione da <strong>2500 W</strong>, pronto in <strong>15 secondi</strong> e dotato di <strong>6 livelli di erogazione del vapore</strong>. Rimuove grasso incrostato, sporco ostinato e macchie da superfici della cucina, piastrelle, bagno, mobili e rivestimenti compatibili con il vapore.': L[
            "lead"
        ],
        "Zerovex™ pulisce un divano": L["hero_alt"],
        "SÌ, VOGLIO ZEROVEX™ →": L["cta"],
        "SÌ, VOGLIO ZEROVEX™ CON IL 50% DI SCONTO →": L["cta_kit"],
        "🔒 Nessun anticipo · Nessuna carta di credito · Paghi solo alla consegna": L["form_note"],
        "Spedizione gratuita": L["feat1_h"],
        "Consegna comoda in tutta Italia": L["feat1_p"],
        "Pagamento alla consegna": L["feat2_h"],
        "Nessun anticipo, nessuna carta": L["feat2_p"],
        "Garanzia ufficiale": L["feat3_h"],
        "Supporto e tutela del tuo acquisto": L["feat3_p"],
        "Reso entro 30 giorni": L["feat4_h"],
        "Rimborso come da condizioni del negozio": L["feat4_p"],
        "⏰ Lo sconto del −50% resta attivo ancora per": L["countdown_label"],
        "Ore": L["cd_h"],
        "Min": L["cd_m"],
        "Sec": L["cd_s"],
        "Disponibilità in magazzino:": L["stock_left"],
        "⚠️ Solo 9 pezzi rimasti": L["stock_right"],
        "Blocca Zerovex™ al 50% di sconto!": L["order_h2"],
        "Inserisci i tre campi qui sotto: un operatore ti richiamerà per confermare l'ordine e fissare la consegna.": L[
            "order_sub"
        ],
        "Nome e cognome*": L["label_name"],
        "Inserisci nome e cognome (almeno 3 caratteri)": L["err_name"],
        "Numero di telefono*": L["label_phone"],
        "Inserisci un numero di telefono valido": L["err_phone"],
        "Indirizzo di consegna*": L["label_address"],
        "Inserisci un indirizzo completo (almeno 10 caratteri)": L["err_address"],
        "INVIA IL TUO ORDINE →": L["cta_submit"],
        "01 — POTENZA MASSIMA SU GRASSO BRUCIATO E SPORCO DIFFICILE": L["why1_eye"],
        "2500 W, sei regolazioni di vapore e pronto all'uso in appena 15 secondi": L["why1_h3"],
        WHY1_TAGS_IT: L["why1_tags"],
        "Con <strong>sei livelli selezionabili</strong> adatti l'intensità del getto, il <strong>serbatoio da 1200 ml</strong> ti permette sessioni lunghe senza fermarti per riempire e in <strong>15 secondi</strong> sei già operativo.": L[
            "why1_p"
        ],
        "Piani cottura, forno, cappa, piastrelle e angoli stretti: una sola macchina per una pulizia davvero efficace.": L[
            "why1_i"
        ],
        "Zerovex™ rimuove il grasso incrostato sui fornelli": L["why1_alt"],
        "02 — TUTTA LA CASA CON UN UNICO APPARECCHIO": L["why2_eye"],
        "Sei accessori dedicati — dalla cucina ingrassata alle macchie sui tessuti e allo sporco negli angoli": L[
            "why2_h3"
        ],
        WHY2_TAGS_IT: L["why2_tags"],
        "<strong>Gli accessori inclusi e il tubo flessibile</strong> aiutano a sciogliere grasso, sporco secco e aloni anche dove la mano non arriva comodamente.": L[
            "why2_p"
        ],
        "Cucina, bagno, divani, mobili e auto: la stessa potenza di vapore in ogni ambiente!": L["why2_i"],
        "Zerovex™ pulisce un divano o un rivestimento": L["why2_aria"],
        "03 — COMODITÀ AL MASSIMO, SFORZO AL MINIMO": L["why3_eye"],
        "Tanica da 1200 ml e 6 livelli — lavori a lungo senza continue pause": L["why3_h3"],
        WHY3_TAGS_IT: L["why3_tags"],
        "<strong>Il generoso serbatoio da 1200 ml</strong> riduce i rabbocchi, mentre <strong>le sei impostazioni di vapore</strong> ti permettono di passare dal delicato allo sporco più ostinato.": L[
            "why3_p"
        ],
        "Meno pause, meno fatica: finisci prima e con meno sforzo in tutta la casa!": L["why3_i"],
        "Zerovex™ durante le pulizie di casa": L["why3_alt"],
        "04 — PULIZIA PROFONDA SENZA PRODOTTI CHIMICI FORTI": L["why4_eye"],
        "Il vapore caldo intenso scioglie grasso, calcare e sporco senza sgrassanti aggressivi!": L["why4_h3"],
        WHY4_TAGS_IT: L["why4_tags"],
        "<strong>Zerovex™ usa solo acqua</strong>, trasformandola in un flusso di vapore caldo che ammorbidisce le incrostazioni più dure senza ricorrere a chimici forti.": L[
            "why4_p"
        ],
        "Meno prodotti in casa, niente odori di sgrassante: igiene profonda in ogni stanza!": L["why4_i"],
        "Zerovex™ pulisce con semplice acqua senza detergenti": L["why4_alt"],
        "CONFRONTO DIRETTO": L["compare_label"],
        "Perché insistere con spugne e sgrassanti quando Zerovex™ sfrutta la forza del vapore caldo?": L["compare_h2"],
        "Pulizia tradizionale": L["compare_th_old"],
        "Cosa dicono di Zerovex™": L["reviews_h2"],
        REVIEWS_EYE_IT: L["reviews_eye"],
        "Recensione Zerovex™ — cucina": L["rev1_alt"],
        "Finalmente ho pulito bene i fornelli": L["rev1_h"],
        "«Non riuscivo mai a togliere bene il grasso vicino ai fornelli. Con il vapore è venuto via molto più facilmente. Ho pulito anche la cappa».": L[
            "rev1_p"
        ],
        "Elena — recensione verificata": L["rev1_a"],
        "Recensione Zerovex™ — divano": L["rev2_alt"],
        "Il divano è molto più pulito": L["rev2_h"],
        "«L'ho preso per il divano, perché con i bambini si sporca sempre. Anche le macchie vecchie sono venute via facilmente e ora il divano sembra molto più pulito. Sono davvero soddisfatta».": L[
            "rev2_p"
        ],
        "Natalia — recensione verificata": L["rev2_a"],
        "Recensione Zerovex™ — bagno": L["rev3_alt"],
        "Pulisce bene le fughe del bagno": L["rev3_h"],
        "«Prima perdevo un sacco di tempo a strofinare le fughe con la spazzola. Con questo pulitore faccio molta meno fatica, anche lo sporco vecchio viene via».": L[
            "rev3_p"
        ],
        "Maria — recensione verificata": L["rev3_a"],
        "TUTTO PRONTO NELLA CONFEZIONE": L["kit_eye"],
        "Set completo Zerovex™ — potenza di pulizia per ogni stanza": L["kit_h2"],
        "Kit completo Zerovex™ con tutti gli accessori": L["kit_alt"],
        "Domande frequenti": L["faq_h2"],
        "Prodotti utili per la vita quotidiana, consegna in 24-48 ore con pagamento alla consegna.": L["footer_blurb"],
        '<h4 class="site-footer__heading">Informazioni</h4>': L["footer_info_h"],
        '<h4 class="site-footer__heading">Contatti</h4>': L["footer_contact_h"],
        "— Tutti i diritti riservati.": L["footer_rights"],
        "+39 333 123 4567": PHONE_PLACEHOLDER[geo],
        "Mario Rossi": _NAME_PLACEHOLDER[geo],
        "Via Roma 10, 00100 Roma": _ADDRESS_PLACEHOLDER[geo],
    }
    for (it_row, it_old, it_win), (loc_row, loc_old, loc_win) in zip(COMPARE_IT, L["compare_rows"], strict=True):
        rows[it_row] = loc_row
        rows[it_old] = loc_old
        rows[it_win] = loc_win
    for it_item, loc_item in zip(KIT_ITEMS_IT, L["kit_items"], strict=True):
        rows[it_item] = loc_item
    for (q_it, a_it), (q_loc, a_loc) in zip(FAQ_IT, L["faqs"], strict=True):
        rows[q_it] = q_loc
        rows[a_it] = a_loc
    for it_link, loc_link in _footer_nav(geo, L["nav_labels"]):
        rows[it_link] = loc_link
    return rows


def get_landing_replacements(geo: str) -> list[tuple[str, str]]:
    from zerovex_all_pairs import locale_strings

    c = _campaign(geo)
    L = locale_strings(geo, c)
    mapping = build_landing_map(geo, L)
    for old, new in _price_pairs(c):
        mapping[old] = new
    return _pairs_from_map(mapping)


def get_ty_replacements(geo: str) -> list[tuple[str, str]]:
    from zerovex_all_pairs import ty_strings

    mapping = dict(ty_strings(geo))
    labels = FOOTER_LABELS[_footer_lang(geo)]
    for it_link, loc_link in _ty_footer_nav(geo, labels):
        mapping[it_link] = loc_link
    return _pairs_from_map(mapping)

