# -*- coding: utf-8 -*-
"""Spartex™ — campaigns and Italian→locale replacement builder."""

from __future__ import annotations

from ventarix_locale_data import FOOTER_COUNTRY, FOOTER_LABELS

DOMAIN = "https://shopbrelon.com"

CAMPAIGNS: list[dict] = [
    {"geo": "si", "offer_id": 166, "price": 99, "currency": "EUR", "lang": "sl"},
    {"geo": "ro", "offer_id": 167, "price": 549, "currency": "RON", "lang": "ro"},
    {"geo": "pl", "offer_id": 168, "price": 439, "currency": "PLN", "lang": "pl"},
    {"geo": "hu", "offer_id": 169, "price": 36999, "currency": "HUF", "lang": "hu"},
    {"geo": "cz", "offer_id": 170, "price": 2449, "currency": "CZK", "lang": "cs"},
    {"geo": "sk", "offer_id": 171, "price": 99, "currency": "EUR", "lang": "sk"},
]

PHONE_PLACEHOLDER: dict[str, str] = {
    "si": "+386 31 234 567",
    "ro": "+40 712 345 678",
    "pl": "+48 512 345 678",
    "hu": "+36 30 123 4567",
    "cz": "+420 601 123 456",
    "sk": "+421 912 345 678",
}

_NAME_PLACEHOLDER: dict[str, str] = {
    "si": "Ana Novak",
    "ro": "Maria Popescu",
    "pl": "Anna Kowalska",
    "hu": "Kovács Anna",
    "cz": "Marie Nováková",
    "sk": "Mária Nováková",
}

_ADDRESS_PLACEHOLDER: dict[str, str] = {
    "si": "Slovenska cesta 10, 1000 Ljubljana",
    "ro": "Str. Victoriei 45, București 010063",
    "pl": "ul. Marszałkowska 10, 00-590 Warszawa",
    "hu": "Fő utca 10., 1051 Budapest",
    "cz": "Václavské náměstí 10, 110 00 Praha",
    "sk": "Hlavná 10, 811 01 Bratislava",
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
    if currency == "RON":
        return f"{int(round(amount))} lei"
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
        "Spartex™ — Saldatrice 8 in 1 con AI · 99 € · Pagamento alla consegna": L["title"],
        "Spartex™: salda, taglia e lavora il metallo con 8 funzioni in 1, controllo AI, display touch e alimentazione 220 V. Solo 99 €, spedizione gratuita, pagamento alla consegna.": L[
            "meta_desc"
        ],
        "Spartex™ — Saldatrice multifunzione 8 in 1 | 99 €": L["og_title"],
        "8 funzioni in un unico apparecchio. Controllo AI, display touch, 220 V. Kit completo — pagamento alla consegna.": L["og_desc"],
        "Invio ordine in corso...": L["submitting"],
        "Utilizziamo cookie tecnici e di terze parti per migliorare la tua esperienza e per finalità di analisi.": L["cookie_text"],
        "Accetta": L["cookie_accept"],
        "Scopri di più": L["cookie_learn"],
        "🔥 SOLO OGGI: −50% + SPEDIZIONE GRATUITA — PAGAMENTO ALLA CONSEGNA 🔥": L["topbar"],
        "SALDA, TAGLIA E LAVORA IL METALLO: 8 FUNZIONI IN UN SOLO POTENTE APPARECCHIO!": L["h1"],
        "<strong>Spartex™ — la saldatrice multifunzione che sostituisce diverse attrezzature costose. Salda carrozzerie, cancelli, tubi e strutture metalliche con risultati precisi e resistenti!</strong>": L[
            "hero_lead"
        ],
        "Intelligenza artificiale <strong>AI che regola automaticamente la saldatura</strong>, display touch digitale e alimentazione 220 V. Scegli la modalità e mettiti subito al lavoro, anche senza bombola del gas con filo animato compatibile!": L[
            "hero_desc"
        ],
        "<span>NEL KIT: torcia, cavi, portaelettrodo, filo per saldatura, ugelli, maschera protettiva e tutti gli accessori essenziali!</span>": L["hero_kit"],
        "4,8 su 5": L["hero_rating_score"],
        "(Oltre 3.000 clienti soddisfatti)": L["hero_reviews"],
        "Saldatrice Spartex™ 8 in 1": L["hero_alt"],
        "VOGLIO SPARTEX™ SUBITO →": L["cta_hero"],
        "🔒 Ordina ora e paga soltanto alla consegna.": L["form_note_hero"],
        "8 funzioni in 1": L["feat1_h"],
        "Salda, taglia e lavora diversi metalli": L["feat1_p"],
        "Controllo AI": L["feat2_h"],
        "Arco stabile e saldature precise": L["feat2_p"],
        "Alimentazione 220 V": L["feat3_h"],
        "Normale presa in garage o officina": L["feat3_p"],
        "Contanti alla consegna": L["feat4_h"],
        "Spedizione express · Nessun anticipo online": L["feat4_p"],
        "⏰ Lo sconto del −50% termina tra": L["countdown_label"],
        "Ore": L["cd_h"],
        "Min": L["cd_m"],
        "Sec": L["cd_s"],
        '<span class="left">Stock promozionale</span>': L["stock_left"],
        '<span class="right">Solo 5 unità rimaste</span>': L["stock_right"],
        '<span id="liveCount" data-live="&lt;strong&gt;{n} persone&lt;/strong&gt; stanno guardando Spartex ora"><strong>41 persone</strong> stanno guardando Spartex ora</span>': L[
            "live_html"
        ],
        "Completa l'ordine — Spartex™ a 99 €": L["order_h2"],
        "Inserisci nome, telefono e indirizzo — ti contatteremo per confermare i dettagli.": L["order_sub"],
        "Nome e Cognome*": L["label_name"],
        "Numero di Telefono*": L["label_phone"],
        "Indirizzo di consegna*": L["label_address"],
        "Inserisci nome e cognome (almeno 3 caratteri)": L["err_name"],
        "Inserisci un numero di telefono valido": L["err_phone"],
        "Inserisci un indirizzo di consegna completo": L["err_address"],
        "ORDINA ADESSO": L["cta_submit"],
        "🔒 Nessun anticipo · Nessuna carta · Paghi solo alla consegna": L["form_note_short"],
        "01 — 8 FUNZIONI IN 1": L["why1_eye"],
        "Salda, taglia e lavora diversi metalli con un solo apparecchio": L["why1_h3"],
        '<span class="tag">8 funzioni</span><span class="tag">Diversi metalli</span><span class="tag">Saldature resistenti</span>': L["why1_tags"],
        "Ripara carrozzerie, cancelli, recinzioni e tubi con <strong>Spartex™ 8 in 1</strong>, senza acquistare più attrezzature costose. Seleziona la modalità desiderata e realizza <strong>saldature precise e resistenti</strong> su diverse strutture metalliche.": L[
            "why1_p1"
        ],
        "Dalle piccole riparazioni ai lavori più impegnativi: un solo apparecchio, infinite possibilità.": L["why1_p2"],
        "Spartex™ — saldatura di diverse strutture metalliche": L["why1_alt"],
        "02 — CONTROLLO INTELLIGENTE AI": L["why2_eye"],
        "L'intelligenza artificiale regola la saldatura per risultati precisi": L["why2_h3"],
        '<span class="tag">Regolazione AI</span><span class="tag">Display touch</span><span class="tag">Arco stabile</span>': L["why2_tags"],
        "Seleziona la modalità sul <strong>display touch digitale</strong> e lascia che il sistema <strong>AI regoli automaticamente corrente, potenza e velocità del filo</strong>. Ottieni un arco stabile e <strong>saldature pulite e resistenti</strong>, senza continue regolazioni manuali.": L[
            "why2_p1"
        ],
        "Meno impostazioni, più precisione: risultati professionali con il minimo sforzo.": L["why2_p2"],
        "Spartex™ — display touch e controllo intelligente AI": L["why2_alt"],
        "03 — ALIMENTAZIONE 220 V": L["why3_eye"],
        "Salda ovunque con una normale presa, anche senza bombola del gas": L["why3_h3"],
        '<span class="tag">220 V</span><span class="tag">Senza gas</span><span class="tag">Protezione termica</span>': L["why3_tags"],
        "Collega <strong>Spartex™ a una normale presa da 220 V</strong> e lavora in garage, in officina o a casa senza rete industriale. Utilizza il <strong>filo animato senza bombola del gas</strong> nella modalità compatibile e lavora con la <strong>protezione dal surriscaldamento</strong> integrata.": L[
            "why3_p1"
        ],
        "Niente impianti industriali, niente bombole: collega, seleziona e inizia a saldare.": L["why3_p2"],
        "Spartex™ — alimentazione da presa 220 V": L["why3_alt"],
        "SÌ, VOGLIO Spartex™ A 99 € →": L["cta_section"],
        "🔒 Nessun anticipo · Solo 99 € in contanti · Paghi solo alla consegna": L["form_note_section"],
        "Confronto diretto": L["compare_label"],
        "SPARTEX™ 8 IN 1 A CONFRONTO CON L'ATTREZZATURA TRADIZIONALE": L["compare_h2"],
        "Caratteristica": L["compare_th_feat"],
        "Attrezzatura tradizionale": L["compare_th_old"],
        "Funzioni disponibili": L["cmp_row1_label"],
        "Dipendono dal modello": L["cmp_row1_old"],
        "Controllo intelligente AI": L["cmp_row2_label"],
        "Metalli compatibili": L["cmp_row4_label"],
        "Dipendono dalla tecnologia": L["cmp_row4_old"],
        "Diversi tipi di metallo": L["cmp_row4_new"],
        "Alimentazione": L["cmp_row5_label"],
        "220 V o 380 V": L["cmp_row5_old"],
        "Normale presa 220 V": L["cmp_row5_new"],
        "Protezione dal surriscaldamento": L["cmp_row6_label"],
        '<tr><td>Funzioni disponibili</td><td>Dipendono dal modello</td><td class="win">8 funzioni in 1</td></tr>': L["cmp_row1_html"],
        '<tr><td>Controllo intelligente AI</td><td>Non sempre presente</td><td class="win">Integrato</td></tr>': L["cmp_row2_html"],
        '<tr><td>Display touch digitale</td><td>Non sempre presente</td><td class="win">Sì</td></tr>': L["cmp_row3_html"],
        '<tr><td>Protezione dal surriscaldamento</td><td>Dipende dal modello</td><td class="win">Integrata</td></tr>': L["cmp_row6_html"],
        "Display touch digitale": L["cmp_row3_label"],
        "Cosa dicono i clienti che utilizzano Spartex™ in garage e in officina": L["reviews_h2"],
        "★ 4,9/5 · Acquisto verificato": L["reviews_sub"],
        "Perfetto per i lavori in garage": L["rev1_h"],
        "«L'ho comprato per fare delle riparazioni in garage. Ho già saldato le cerniere del cancello e sistemato uno scaffale metallico. Salda benissimo, l'arco è stabile e le giunzioni sono pulite e resistenti. I comandi sono semplici e sono davvero soddisfatto del risultato.»": L[
            "rev1_p"
        ],
        "Recensione Spartex garage": L["rev1_alt"],
        "Marco R. — Milano, cliente verificato": L["rev1_author"],
        "Facile da usare anche senza molta esperienza": L["rev2_h"],
        "«Non sono un saldatore professionista, l'ho preso per alcuni lavori a casa. Ho riparato la recinzione e diversi supporti metallici. Le impostazioni sono intuitive, salda il metallo in profondità e le giunzioni risultano molto solide. Sono pienamente soddisfatto dell'acquisto.»": L[
            "rev2_p"
        ],
        "Recensione Spartex principiante": L["rev2_alt"],
        "Andrea M. — Roma, cliente verificato": L["rev2_author"],
        "Ottima qualità a questo prezzo": L["rev3_h"],
        "«È arrivato con tutti gli accessori indicati. L'ho provato subito in officina su diversi pezzi di metallo. L'arco si accende facilmente e le saldature vengono pulite e resistenti. È compatto, potente e comodo da utilizzare. Un acquisto davvero riuscito.»": L[
            "rev3_p"
        ],
        "Recensione Spartex officina": L["rev3_alt"],
        "Luca B. — Torino, cliente verificato": L["rev3_author"],
        '<span class="eyebrow">Cosa include il pacco</span>': L["kit_eye"],
        "Spartex™ 8 in 1 + kit completo di accessori in omaggio": L["kit_h2"],
        "Kit completo Spartex™ 8 in 1": L["kit_alt"],
        "NELLA CONFEZIONE TROVI:": L["kit_heading"],
        "Saldatrice multifunzione Spartex™ 8 in 1": L["kit_li1"],
        "Torcia di saldatura con cavo": L["kit_li2"],
        "Cavo di massa con morsetto": L["kit_li3"],
        "Cavo con portaelettrodo": L["kit_li4"],
        "Set di ugelli e punte di contatto intercambiabili": L["kit_li5"],
        "Bobina di filo animato per saldatura": L["kit_li6"],
        "Maschera protettiva per saldatura": L["kit_li7"],
        "Martello-spazzola e manuale di istruzioni": L["kit_li8"],
        "ORDINA SPARTEX™ A SOLI 99 € →": L["kit_cta"],
        "🔒 Pagamento alla consegna · Spedizione gratuita · Garanzia di 2 anni": L["kit_form_note"],
        "Domande frequenti": L["faq_h2"],
        "Prodotti utili per la vita quotidiana, consegna rapida e possibilità di pagamento alla consegna.": L["footer_blurb"],
        "Alcune immagini presenti in questa pagina sono state generate o modificate con l’ausilio dell’intelligenza artificiale e sono utilizzate esclusivamente a scopo illustrativo. Potrebbero non rappresentare fedelmente l’aspetto reale, le dimensioni, i colori, le caratteristiche o le prestazioni del prodotto.": L[
            "footer_ai"
        ],
        "<h4 class=\"site-footer__heading\">Informazioni</h4>": f'<h4 class="site-footer__heading">{L["footer_info_h"]}</h4>',
        "<h4 class=\"site-footer__heading\">Contatti</h4>": f'<h4 class="site-footer__heading">{L["footer_contact_h"]}</h4>',
        "— Tutti i diritti riservati.": L["footer_rights"],
        'placeholder="Mario Rossi"': f'placeholder="{_NAME_PLACEHOLDER[geo]}"',
        'placeholder="+39 312 345 6789"': f'placeholder="{PHONE_PLACEHOLDER[geo]}"',
        'placeholder="Via Roma 45, Interno 12, 00100 Roma"': f'placeholder="{_ADDRESS_PLACEHOLDER[geo]}"',
        "Chi siamo": about,
        "Contattaci": contact,
        "Privacy Policy": privacy,
        "Termini e Condizioni": terms,
        "Cookie Policy": cookie,
        "Politica di Spedizione": ship,
        "Politica di Rimborso": refund,
        f'https://shopbrelon.com/it/': f"https://shopbrelon.com/{fl}/",
        f'<li><a href="https://shopbrelon.com/it/about-us.html">Chi siamo</a></li>': f'<li><a href="https://shopbrelon.com/{fl}/about-us.html">{about}</a></li>',
        f'<li><a href="https://shopbrelon.com/it/contact-us.html">Contattaci</a></li>': f'<li><a href="https://shopbrelon.com/{fl}/contact-us.html">{contact}</a></li>',
        f'<li><a href="https://shopbrelon.com/it/privacy-policy.html">Privacy Policy</a></li>': f'<li><a href="https://shopbrelon.com/{fl}/privacy-policy.html">{privacy}</a></li>',
        f'<li><a href="https://shopbrelon.com/it/terms-conditions.html">Termini e Condizioni</a></li>': f'<li><a href="https://shopbrelon.com/{fl}/terms-conditions.html">{terms}</a></li>',
        f'<li><a href="https://shopbrelon.com/it/cookie-policy.html">Cookie Policy</a></li>': f'<li><a href="https://shopbrelon.com/{fl}/cookie-policy.html">{cookie}</a></li>',
        f'<li><a href="https://shopbrelon.com/it/shipping-policy.html">Politica di Spedizione</a></li>': f'<li><a href="https://shopbrelon.com/{fl}/shipping-policy.html">{ship}</a></li>',
        f'<li><a href="https://shopbrelon.com/it/refund-policy.html">Politica di Rimborso</a></li>': f'<li><a href="https://shopbrelon.com/{fl}/refund-policy.html">{refund}</a></li>',
    }

    th_highlight = '<th class="highlight">Spartex™ 8 in 1</th>'
    if "compare_th_new" in L:
        rows[th_highlight] = f'<th class="highlight">{L["compare_th_new"]}</th>'

    for i, (q_it, a_it) in enumerate(L["faq_pairs_it"], start=1):
        q_key = f"faq_q{i}"
        a_key = f"faq_a{i}"
        if q_key in L and a_key in L:
            rows[q_it] = L[q_key]
            rows[a_it] = L[a_key]

    campaign = _campaign(geo)
    rows["198 €"] = fmt_was(campaign["price"], campaign["currency"])
    rows["99 €"] = fmt_now(campaign["price"], campaign["currency"])

    country = FOOTER_COUNTRY.get(fl, "Cyprus")
    rows["Agiou Andreou, 3, Pallouriotissa, Lefkosia 1040, Cyprus"] = (
        f"Agiou Andreou, 3, Pallouriotissa, Lefkosia 1040, Cyprus"
    )

    return rows


def get_landing_replacements(geo: str, L: dict) -> list[tuple[str, str]]:
    return _pairs_from_map(build_landing_map(geo, L))


_TY_FOOTER_FIXES = {
    "https://gadgetpickbay.com/": "https://shopbrelon.com/",
    "info@gadgetpickbay.com": "info@shopbrelon.com",
    'aria-label="gadgetpickbay.com home"': 'aria-label="shopbrelon.com home"',
    "<strong>WHATECH MOBILE CO., LIMITED</strong>": "<strong>The Media Scalers LTD</strong>",
    "Room 505, 5th floor, Beverley Commercial Centre, 87–105 Chatham Road South, Tsim Sha Tsui, Kowloon, Hong Kong": "Agiou Andreou, 3, Pallouriotissa, Lefkosia 1040, Cyprus",
    "© <span data-year>2026</span> <strong>WHATECH MOBILE CO., LIMITED</strong>": "© <span data-year>2026</span> <strong>The Media Scalers LTD</strong>",
    '<span class="site-logo__text-primary">gadgetpickbay</span><span class="site-logo__text-accent">.com</span>': '<span class="site-logo__text-primary">shopgadget</span><span class="site-logo__text-accent">grid</span>',
    "Politica di spedizione": "Politica di Spedizione",
    "Politica di reso": "Politica di Rimborso",
}


def get_ty_replacements(geo: str, ty: dict[str, str]) -> list[tuple[str, str]]:
    fl = _footer_lang(geo)
    nav = FOOTER_LABELS[fl]
    about, contact, privacy, terms, cookie, ship, refund = nav[:7]
    country = FOOTER_COUNTRY.get(fl, "Cyprus")
    extra = {
        **_TY_FOOTER_FIXES,
        "Agiou Andreou, 3, Pallouriotissa, Lefkosia 1040, Cyprus": f"Agiou Andreou, 3, Pallouriotissa, Lefkosia 1040, Cyprus",
        f"https://shopbrelon.com/it/": f"https://shopbrelon.com/{fl}/",
        '<li><a href="https://gadgetpickbay.com/it/about-us.html">Chi siamo</a></li>': f'<li><a href="https://shopbrelon.com/{fl}/about-us.html">{about}</a></li>',
        '<li><a href="https://gadgetpickbay.com/it/contact-us.html">Contattaci</a></li>': f'<li><a href="https://shopbrelon.com/{fl}/contact-us.html">{contact}</a></li>',
        '<li><a href="https://gadgetpickbay.com/it/privacy-policy.html">Privacy Policy</a></li>': f'<li><a href="https://shopbrelon.com/{fl}/privacy-policy.html">{privacy}</a></li>',
        '<li><a href="https://gadgetpickbay.com/it/terms-conditions.html">Termini e Condizioni</a></li>': f'<li><a href="https://shopbrelon.com/{fl}/terms-conditions.html">{terms}</a></li>',
        '<li><a href="https://gadgetpickbay.com/it/cookie-policy.html">Cookie Policy</a></li>': f'<li><a href="https://shopbrelon.com/{fl}/cookie-policy.html">{cookie}</a></li>',
        '<li><a href="https://gadgetpickbay.com/it/shipping-policy.html">Politica di spedizione</a></li>': f'<li><a href="https://shopbrelon.com/{fl}/shipping-policy.html">{ship}</a></li>',
        '<li><a href="https://gadgetpickbay.com/it/refund-policy.html">Politica di reso</a></li>': f'<li><a href="https://shopbrelon.com/{fl}/refund-policy.html">{refund}</a></li>',
    }
    merged = {**ty, **extra}
    return _pairs_from_map(merged)