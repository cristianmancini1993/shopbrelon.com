# -*- coding: utf-8 -*-
"""Autronix™ — campaigns and Italian→locale replacement builder."""

from __future__ import annotations

from autronix_locale_data import FOOTER_LABELS

DOMAIN = "https://shopbrelon.com"

CAMPAIGNS: list[dict] = [
    {"geo": "hu", "offer_id": 1919, "price": 20900, "currency": "HUF", "lang": "hu"},
    {"geo": "si", "offer_id": 2765, "price": 89, "currency": "EUR", "lang": "sl"},
    {"geo": "cz", "offer_id": 3283, "price": 1199, "currency": "CZK", "lang": "cs"},
    {"geo": "es", "offer_id": 3566, "price": 56, "currency": "EUR", "lang": "es"},
    {"geo": "pt", "offer_id": 3567, "price": 56, "currency": "EUR", "lang": "pt"},
    {"geo": "pl", "offer_id": 3569, "price": 249, "currency": "PLN", "lang": "pl"},
    {"geo": "de", "offer_id": 3694, "price": 79, "currency": "EUR", "lang": "de"},
    {"geo": "sk", "offer_id": 3695, "price": 59, "currency": "EUR", "lang": "sk"},
    {"geo": "lv", "offer_id": 3696, "price": 69, "currency": "EUR", "lang": "lv"},
]

PHONE_PLACEHOLDER: dict[str, str] = {
    "hu": "+36 30 123 4567",
    "si": "+386 31 234 567",
    "cz": "+420 601 123 456",
    "es": "+34 612 345 678",
    "pt": "+351 912 345 678",
    "pl": "+48 512 345 678",
    "de": "+49 151 23456789",
    "sk": "+421 912 345 678",
    "lv": "+371 2123 4567",
}

_NAME_PLACEHOLDER: dict[str, str] = {
    "hu": "Kovács Anna",
    "si": "Ana Novak",
    "cz": "Marie Nováková",
    "es": "María García",
    "pt": "Ana Silva",
    "pl": "Anna Kowalska",
    "de": "Anna Müller",
    "sk": "Mária Nováková",
    "lv": "Līga Bērziņa",
}

_ADDRESS_PLACEHOLDER: dict[str, str] = {
    "hu": "Fő utca 10., 1051 Budapest",
    "si": "Slovenska cesta 10, 1000 Ljubljana",
    "cz": "Václavské náměstí 10, 110 00 Praha",
    "es": "Calle Mayor 10, 28013 Madrid",
    "pt": "Rua Augusta 10, 1100-053 Lisboa",
    "pl": "ul. Marszałkowska 10, 00-590 Warszawa",
    "de": "Hauptstraße 10, 10115 Berlin",
    "sk": "Hlavná 10, 811 01 Bratislava",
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
    raise ValueError(f"Unsupported currency: {currency}")


def fmt_was(now: float | int, currency: str) -> str:
    return fmt_now(float(now) * 2, currency)


def _footer_lang(geo: str) -> str:
    if geo == "cz":
        return "cs"
    if geo == "si":
        return "sl"
    return geo


def _pairs_from_map(mapping: dict[str, str]) -> list[tuple[str, str]]:
    return sorted(mapping.items(), key=lambda x: -len(x[0]))


def build_landing_map(geo: str, L: dict) -> dict[str, str]:
    fl = _footer_lang(geo)
    nav = FOOTER_LABELS[fl]
    about, contact, _privacy, terms, cookie, ship, refund = nav[:7]
    privacy = nav[2] if len(nav) > 2 else "Privacy Policy"

    rows: dict[str, str] = {
        "Autronix™ — Telo copriauto antigrandine universale | −50% Solo Oggi": L["title"],
        "Autronix™: telo copriauto con protezione multistrato e tecnologia 4-Way Stretch. Installazione in 5 minuti, resistente da −30 °C a +60 °C. 69 € con pagamento alla consegna e spedizione gratuita.": L[
            "meta_desc"
        ],
        "Autronix™ — Telo copriauto antigrandine | −50%": L["og_title"],
        "Copri la tua auto in 5 minuti. Protezione multistrato contro grandine e maltempo. 69 € pagamento alla consegna.": L[
            "og_desc"
        ],
        "Invio in corso...": L["submitting"],
        "Utilizziamo cookie tecnici e di terze parti per migliorare la tua esperienza sul sito e analizzare il traffico.": L[
            "cookie_text"
        ],
        "Accetta": L["cookie_accept"],
        "Scopri di più": L["cookie_learn"],
        "🔥 SOLO OGGI: −50% + SPEDIZIONE GRATUITA — PAGAMENTO ALLA CONSEGNA 🔥": L["topbar"],
        "COPRI LA TUA AUTO IN 5 MINUTI: PROTEZIONE IMMEDIATA DA GRANDINE, PIOGGIA E MALTEMPO!": L["h1"],
        "<strong>Autronix™ — proteggi la tua auto in soli 5 minuti! Stendi il telo, fissa le cinghie e affronta il maltempo senza paura di costose riparazioni!</strong>": L[
            "hero_lead"
        ],
        "La struttura multistrato attutisce la grandine, mentre il 4-Way Stretch aderisce perfettamente alla carrozzeria. Respinge la pioggia, resta saldo col vento e mantiene l'elasticità da −30 °C a +60 °C. Si ripiega in un attimo nella borsa compatta!": L[
            "hero_desc"
        ],
        "<span>NEL KIT: telo copriauto universale, cinghie di fissaggio resistenti, elementi riflettenti, pratica borsa per il trasporto e guida rapida all'installazione!</span>": L[
            "hero_kit"
        ],
        "(Oltre 3.200 recensioni dei clienti)": L["hero_reviews"],
        "4,8 su 5": L["hero_rating_score"],
        "Telo protettivo Autronix™ con borsa per il trasporto": L["hero_alt"],
        "SÌ, VOGLIO Autronix™ →": L["cta"],
        "🔒 Nessun anticipo · Nessuna carta di credito · Paghi solo alla consegna": L["form_note"],
        "Protezione multistrato": L["feat1_h"],
        "Attutisce la grandine e protegge dalle ammaccature.": L["feat1_p"],
        "Installazione in 5 minuti": L["feat2_h"],
        "Lo stendi, lo fissi e la tua auto è protetta!": L["feat2_p"],
        "Misura universale": L["feat3_h"],
        "4-Way Stretch: aderisce a berline, SUV e pick-up.": L["feat3_p"],
        "Contanti alla consegna": L["feat4_h"],
        "Spedizione express · Zero anticipi.": L["feat4_p"],
        "⏰ L'OFFERTA DEL −50% SCADE TRA": L["countdown_label"],
        "Ore": L["cd_h"],
        "Min": L["cd_m"],
        "Sec": L["cd_s"],
        '<span class="left">Disponibilità:</span>': L["stock_left"],
        '<span class="right">scorte limitate a prezzo promozionale</span>': L["stock_right"],
        '<span id="liveCount" data-live="&lt;strong&gt;{n} persone&lt;/strong&gt; stanno consultando questo telo copriauto in tempo reale"><strong>41 persone</strong> stanno consultando questo telo copriauto in tempo reale</span>': L[
            "live_html"
        ],
        "Completa l'ordine — Autronix a 69 €": L["order_h2"],
        "Inserisci nome, telefono e indirizzo — ti contatteremo per confermare i dettagli.": L["order_sub"],
        "Nome e cognome*": L["label_name"],
        "Numero di telefono*": L["label_phone"],
        "Indirizzo di consegna*": L["label_address"],
        "Inserisci nome e cognome (almeno 3 caratteri)": L["err_name"],
        "Inserisci un numero di telefono valido": L["err_phone"],
        "Inserisci un indirizzo di consegna completo": L["err_address"],
        "ORDINA ADESSO": L["cta_submit"],
        "🔒 Nessun anticipo · Nessuna carta · Paghi solo alla consegna": L["form_note_short"],
        "01 — MISURA UNIVERSALE": L["why1_eye"],
        "Un solo telo per berline, SUV e pick-up!": L["why1_h3"],
        '<span class="tag">4-Way Stretch</span><span class="tag">Aderenza stabile</span><span class="tag">Design elastico</span>': L[
            "why1_tags"
        ],
        'Grazie alla tecnologia <strong>4-Way Stretch</strong>, il tessuto si allunga in <strong>quattro direzioni</strong> e aderisce alle curve della carrozzeria, riducendo i movimenti causati dal vento. Un\'unica soluzione elastica per diversi modelli di auto, senza complicate misurazioni.': L[
            "why1_p1"
        ],
        "Dalla berlina al SUV: lo stendi, lo fissi e la tua auto è pronta ad affrontare il maltempo!": L["why1_p2"],
        "Autronix™ su berlina, SUV e pick-up — misura universale": L["why1_alt"],
        "02 — PROTEZIONE MULTISTRATO": L["why2_eye"],
        "La grandine colpisce il telo, non la tua auto!": L["why2_h3"],
        '<span class="tag">Idrorepellente</span><span class="tag">Nucleo ammortizzante</span><span class="tag">Fodera morbida</span>': L[
            "why2_tags"
        ],
        'La struttura <strong>multistrato</strong> combina un rivestimento <strong>idrorepellente</strong> che respinge la pioggia, un <strong>nucleo ammortizzante</strong> che attutisce gli impatti della grandine e una <strong>fodera morbida</strong> che aiuta a prevenire graffi sulla vernice. Meno rischi per la carrozzeria, meno spese impreviste!': L[
            "why2_p1"
        ],
        "Dai temporali improvvisi alle grandinate: una barriera in più contro i danni che possono costarti caro!": L["why2_p2"],
        "Struttura multistrato Autronix™ contro la grandine": L["why2_alt"],
        "03 — FISSAGGIO SICURO": L["why3_eye"],
        "Il vento forte non porterà via facilmente la tua protezione!": L["why3_h3"],
        '<span class="tag">Cinghie elastiche</span><span class="tag">−30 °C a +60 °C</span><span class="tag">Borsa compatta</span>': L[
            "why3_tags"
        ],
        'Le <strong>cinghie elastiche</strong> mantengono il telo ben fissato anche durante le raffiche, mentre il materiale conserva la sua flessibilità da <strong>−30 °C a +60 °C</strong>. Si installa rapidamente e si ripiega in una <strong>borsa compatta</strong>, pronta da tenere nel bagagliaio.': L[
            "why3_p1"
        ],
        "Dal vento improvviso al gelo invernale: lo fissi in pochi minuti e lo porti ovunque senza ingombro!": L["why3_p2"],
        "Installazione Autronix™ in tre passaggi con cinghie elastiche": L["why3_alt"],
        "CONFRONTO DIRETTO": L["compare_label"],
        "Telo tradizionale vs Autronix™": L["compare_h2"],
        "Telo tradizionale": L["compare_th_old"],
        "Aderenza": L["cmp_row1_label"],
        "Si allenta e si solleva col vento": L["cmp_row1_old"],
        "Aderisce perfettamente alla carrozzeria": L["cmp_row1_new"],
        "Protezione dalla grandine": L["cmp_row2_label"],
        "Attutisce pochissimo gli urti": L["cmp_row2_old"],
        "Ammortizza gli impatti della grandine": L["cmp_row2_new"],
        "Misura": L["cmp_row3_label"],
        "Serve la taglia esatta": L["cmp_row3_old"],
        "Universale con 4-Way Stretch": L["cmp_row3_new"],
        "Temperature": L["cmp_row4_label"],
        "Si irrigidisce e si deforma": L["cmp_row4_old"],
        "Elastico da −30 °C a +60 °C": L["cmp_row4_new"],
        "Installazione": L["cmp_row5_label"],
        "Lenta e complicata": L["cmp_row5_old"],
        "Solo 5 minuti, senza attrezzi": L["cmp_row5_new"],
        "Conservazione": L["cmp_row6_label"],
        "Ingombrante e scomodo": L["cmp_row6_old"],
        "Borsa compatta inclusa": L["cmp_row6_new"],
        "Cosa dicono gli automobilisti che proteggono la propria auto con Autronix™": L["reviews_h2"],
        "★ 4,8/5 · Acquisti verificati": L["reviews_sub"],
        "Dopo una forte grandinata, nemmeno un'ammaccatura!": L["rev1_h"],
        "«Ho coperto l'auto prima del temporale. Il telo è rimasto ben saldo anche con il vento forte. Dopo la grandine ho controllato la carrozzeria: nessun danno! Sono davvero soddisfatto!»": L[
            "rev1_p"
        ],
        "Auto protetta dal telo dopo un temporale": L["rev1_alt"],
        "Luca R.": L["rev1_name"],
        " — Milano, Cliente verificato.": L["rev1_loc_suffix"],
        "Sul mio SUV calza alla perfezione!": L["rev2_h"],
        "«Ho un SUV grande, ma il telo lo copre perfettamente! Aderisce bene, non si sposta ed è facilissimo da mettere e togliere. Ripiegato nella borsa occupa pochissimo spazio. Ottimo acquisto!»": L[
            "rev2_p"
        ],
        "Telo ripiegato nella borsa compatta": L["rev2_alt"],
        "Marco B.": L["rev2_name"],
        " — Bologna, Cliente verificato.": L["rev2_loc_suffix"],
        "Rimane fermo anche quando tira un vento fortissimo!": L["rev3_h"],
        "«Lascio sempre l'auto all'aperto e questo telo la protegge benissimo! Le cinghie lo tengono fermo anche con vento forte e le strisce riflettenti sono molto utili di sera. Acquisto azzeccato!»": L[
            "rev3_p"
        ],
        "Auto coperta con Autronix™ parcheggiata in cortile": L["rev3_alt"],
        "Andrea M.": L["rev3_name"],
        " — Verona, Cliente verificato.": L["rev3_loc_suffix"],
        '<span class="eyebrow">CONTENUTO DELLA CONFEZIONE</span>': L["kit_eye"],
        "Kit completo Autronix™ — tutto il necessario per proteggere la tua auto!": L["kit_h2"],
        "Kit Autronix™ con telo, cinghie elastiche e borsa": L["kit_alt"],
        "<strong>1 telo antigrandine Autronix™</strong> — protezione multistrato con struttura elastica universale.": L[
            "kit_li1"
        ],
        "<strong>1 borsa compatta</strong> — facile da riporre e trasportare nel bagagliaio.": L["kit_li2"],
        "<strong>Cinghie elastiche di fissaggio</strong> — mantengono il telo aderente e ne limitano i movimenti con il vento.": L[
            "kit_li3"
        ],
        "<strong>Bande riflettenti</strong> — rendono l'auto coperta più visibile al buio.": L["kit_li4"],
        "<strong>Guida rapida</strong> — installazione semplice in tre passaggi.": L["kit_li5"],
        "<strong>Garanzia di 14 giorni</strong> — possibilità di reso secondo le condizioni del venditore.": L["kit_li6"],
        "Domande frequenti": L["faq_h2"],
        "Prodotti utili per la vita quotidiana, consegna rapida in 24–48 ore e comodo pagamento alla consegna.": L[
            "footer_blurb"
        ],
        "Alcune immagini presenti in questa pagina sono state generate o modificate con l’ausilio dell’intelligenza artificiale e sono utilizzate esclusivamente a scopo illustrativo. Potrebbero non rappresentare fedelmente l’aspetto reale, le dimensioni, i colori, le caratteristiche o le prestazioni del prodotto.": L[
            "footer_ai"
        ],
        "<h4 class=\"site-footer__heading\">Informazioni</h4>": f'<h4 class="site-footer__heading">{L["footer_info_h"]}</h4>',
        "<h4 class=\"site-footer__heading\">Contatti</h4>": f'<h4 class="site-footer__heading">{L["footer_contact_h"]}</h4>',
        "— Tutti i diritti riservati.": L["footer_rights"],
        'placeholder="Mario Rossi"': f'placeholder="{_NAME_PLACEHOLDER[geo]}"',
        'placeholder="+39 312 345 6789"': f'placeholder="{PHONE_PLACEHOLDER[geo]}"',
        'placeholder="Via Roma 45, Interno 12, 00100 Roma"': f'placeholder="{_ADDRESS_PLACEHOLDER[geo]}"',
        f'https://gadgetpickbay.com/it/': f"https://gadgetpickbay.com/{fl}/",
        f"<li><a href=\"https://gadgetpickbay.com/it/about-us.html\">Chi siamo</a></li>": f'<li><a href="https://gadgetpickbay.com/{fl}/about-us.html">{about}</a></li>',
        f"<li><a href=\"https://gadgetpickbay.com/it/contact-us.html\">Contattaci</a></li>": f'<li><a href="https://gadgetpickbay.com/{fl}/contact-us.html">{contact}</a></li>',
        f"<li><a href=\"https://gadgetpickbay.com/it/privacy-policy.html\">Privacy Policy</a></li>": f'<li><a href="https://gadgetpickbay.com/{fl}/privacy-policy.html">{privacy}</a></li>',
        f"<li><a href=\"https://gadgetpickbay.com/it/terms-conditions.html\">Termini e Condizioni</a></li>": f'<li><a href="https://gadgetpickbay.com/{fl}/terms-conditions.html">{terms}</a></li>',
        f"<li><a href=\"https://gadgetpickbay.com/it/cookie-policy.html\">Cookie Policy</a></li>": f'<li><a href="https://gadgetpickbay.com/{fl}/cookie-policy.html">{cookie}</a></li>',
        f"<li><a href=\"https://gadgetpickbay.com/it/shipping-policy.html\">Politica di spedizione</a></li>": f'<li><a href="https://gadgetpickbay.com/{fl}/shipping-policy.html">{ship}</a></li>',
        f"<li><a href=\"https://gadgetpickbay.com/it/refund-policy.html\">Politica di reso</a></li>": f'<li><a href="https://gadgetpickbay.com/{fl}/refund-policy.html">{refund}</a></li>',
    }

    for i, (q_it, a_it) in enumerate(L["faq_pairs_it"], start=1):
        q_key = f"faq_q{i}"
        a_key = f"faq_a{i}"
        if q_key in L and a_key in L:
            rows[q_it] = L[q_key]
            rows[a_it] = L[a_key]

    campaign = _campaign(geo)
    rows["138 €"] = fmt_was(campaign["price"], campaign["currency"])
    rows["69 €"] = fmt_now(campaign["price"], campaign["currency"])

    return rows


def get_landing_replacements(geo: str, L: dict) -> list[tuple[str, str]]:
    return _pairs_from_map(build_landing_map(geo, L))


def get_ty_replacements(geo: str, ty: dict[str, str]) -> list[tuple[str, str]]:
    fl = _footer_lang(geo)
    nav = FOOTER_LABELS[fl]
    about, contact, privacy, terms, cookie, ship, refund = nav[:7]
    extra = {
        "https://gadgetpickbay.com/it/": f"https://gadgetpickbay.com/{fl}/",
        '<li><a href="https://gadgetpickbay.com/it/about-us.html">Chi siamo</a></li>': f'<li><a href="https://gadgetpickbay.com/{fl}/about-us.html">{about}</a></li>',
        '<li><a href="https://gadgetpickbay.com/it/contact-us.html">Contattaci</a></li>': f'<li><a href="https://gadgetpickbay.com/{fl}/contact-us.html">{contact}</a></li>',
        '<li><a href="https://gadgetpickbay.com/it/privacy-policy.html">Privacy Policy</a></li>': f'<li><a href="https://gadgetpickbay.com/{fl}/privacy-policy.html">{privacy}</a></li>',
        '<li><a href="https://gadgetpickbay.com/it/terms-conditions.html">Termini e Condizioni</a></li>': f'<li><a href="https://gadgetpickbay.com/{fl}/terms-conditions.html">{terms}</a></li>',
        '<li><a href="https://gadgetpickbay.com/it/cookie-policy.html">Cookie Policy</a></li>': f'<li><a href="https://gadgetpickbay.com/{fl}/cookie-policy.html">{cookie}</a></li>',
        '<li><a href="https://gadgetpickbay.com/it/shipping-policy.html">Politica di spedizione</a></li>': f'<li><a href="https://gadgetpickbay.com/{fl}/shipping-policy.html">{ship}</a></li>',
        '<li><a href="https://gadgetpickbay.com/it/refund-policy.html">Politica di reso</a></li>': f'<li><a href="https://gadgetpickbay.com/{fl}/refund-policy.html">{refund}</a></li>',
    }
    merged = {**ty, **extra}
    return _pairs_from_map(merged)