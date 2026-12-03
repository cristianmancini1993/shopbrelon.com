# -*- coding: utf-8 -*-
"""Soltherm™ — campaigns and Italian→locale replacement builder."""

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
    {"geo": "it", "offer_id": 3957, "price": 119.99, "currency": "EUR", "lang": "it", "slug": "soltherm-alt"},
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
    "it": "+39 312 345 6789",
}

_NAME_PLACEHOLDER: dict[str, str] = {
    "ro": "Maria Popescu",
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
    "it": "Mario Rossi",
}

_ADDRESS_PLACEHOLDER: dict[str, str] = {
    "ro": "Str. Victoriei 45, București 010063",
    "es": "Calle Mayor 45, 28013 Madrid",
    "de": "Hauptstraße 45, 10115 Berlin",
    "pl": "ul. Marszałkowska 10, 00-590 Warszawa",
    "hu": "Fő utca 10., 1051 Budapest",
    "sk": "Hlavná 10, 811 01 Bratislava",
    "si": "Slovenska cesta 10, 1000 Ljubljana",
    "hr": "Ilica 45, 10000 Zagreb",
    "pt": "Rua Augusta 45, 1100-053 Lisboa",
    "cz": "Václavské náměstí 10, 110 00 Praha",
    "lv": "Brīvības iela 45, LV-1010 Rīga",
    "it": "Via Roma 45, Interno 12, 00100 Roma",
}

_CAMPAIGN_BY_GEO = {c["geo"]: c for c in CAMPAIGNS}


def slug_for(campaign: dict) -> str:
    return campaign.get("slug") or f"soltherm-{campaign['offer_id']}"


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
        "Soltherm™ — Condizionatore 4 in 1 A+++ · €119,99 · Pagamento alla consegna": L["title"],
        "Soltherm™: riscalda fino a 90 m² in 10 minuti, classe A+++, 4 funzioni in 1, HEPA H13 + carbone attivo e controllo AI. Solo €119,99, spedizione express, pagamento alla consegna.": L[
            "meta_desc"
        ],
        "Soltherm™ — Condizionatore 4 in 1 | −50%": L["og_title"],
        "Riscalda, raffresca, deumidifica e purifica. Classe A+++, controllo smart. €119,99 in contanti alla consegna.": L["og_desc"],
        "Invio ordine in corso...": L["submitting"],
        "Utilizziamo cookie tecnici e di terze parti per migliorare la tua esperienza e per finalità di analisi.": L["cookie_text"],
        "Accetta": L["cookie_accept"],
        "Scopri di più": L["cookie_learn"],
        "🔥 SOLO OGGI: −50% + SPEDIZIONE GRATUITA — PAGAMENTO ALLA CONSEGNA 🔥": L["topbar"],
        "DIMENTICA IL FREDDO, IL CALDO INSOPPORTABILE, L'UMIDITÀ E L'ARIA INQUINATA — POTENTE CONDIZIONATORE 4 IN 1!": L["h1"],
        "<strong>Hai freddo anche con il riscaldamento acceso e spendi troppo in bolletta? Riscaldamento fino a 90 m² in soli 10 minuti ed efficienza energetica A+++ — massimo calore, minimo consumo!</strong>": L[
            "hero_lead"
        ],
        "<strong>4 in 1: riscalda, raffresca, elimina umidità, polvere e cattivi odori.</strong> Doppia filtrazione HEPA H13 + carbone attivo, climatizzazione con intelligenza artificiale, controllo tramite smartphone, telecomando o touchscreen. <strong>Non sprecare soldi per 4 apparecchi separati e installazioni costose!</strong>": L[
            "hero_desc"
        ],
        "<span><strong>IN KIT:</strong> condizionatore Soltherm™, telecomando e doppio sistema di filtrazione dell'aria!</span>": L["hero_kit"],
        "4,8 su 5": L["hero_rating_score"],
        "(Oltre 3.000 clienti soddisfatti)": L["hero_reviews"],
        "Soltherm™ condizionatore 4 in 1 per la casa": L["hero_alt"],
        "ORDINA CON IL 50% DI SCONTO →": L["cta_hero"],
        "🔒 Nessun anticipo · Nessuna carta di credito · Paghi solo alla consegna": L["form_note_hero"],
        "Riscaldamento in 10 minuti": L["feat1_h"],
        "Per ambienti fino a 90 m²": L["feat1_p"],
        "Efficienza energetica A+++": L["feat2_h"],
        "Controllo intelligente dei consumi": L["feat2_p"],
        "4 funzioni in 1": L["feat3_h"],
        "Riscalda, raffresca, deumidifica e purifica": L["feat3_p"],
        "Pagamento alla consegna": L["feat4_h"],
        "Spedizione express · Nessun pagamento online anticipato": L["feat4_p"],
        "⏰ Lo sconto del 50% termina tra": L["countdown_label"],
        "Ore": L["cd_h"],
        "Min": L["cd_m"],
        "Sec": L["cd_s"],
        '<span class="left">Disponibilità promozionale</span>': L["stock_left"],
        '<span class="right">Ultime unità al prezzo promozionale</span>': L["stock_right"],
        '<span id="liveCount" data-live="&lt;strong&gt;{n} persone&lt;/strong&gt; stanno guardando Soltherm™ ora"><strong>41 persone</strong> stanno guardando Soltherm™ ora</span>': L[
            "live_html"
        ],
        "Completa il tuo ordine — Soltherm™ a €119,99": L["order_h2"],
        "Inserisci nome, telefono e indirizzo: ti contatteremo per confermare i dettagli dell'ordine.": L["order_sub"],
        "Nome e Cognome*": L["label_name"],
        "Numero di Telefono*": L["label_phone"],
        "Indirizzo di consegna*": L["label_address"],
        "Inserisci nome e cognome (almeno 3 caratteri)": L["err_name"],
        "Inserisci un numero di telefono valido": L["err_phone"],
        "Inserisci un indirizzo di consegna completo": L["err_address"],
        "ORDINA ORA": L["cta_submit"],
        "01 — RISCALDAMENTO POTENTE E RISPARMIO ENERGETICO": L["why1_eye"],
        "Riscalda fino a 90 m² in 10 minuti: più calore, meno consumi": L["why1_h3"],
        '<span class="tag">Fino a 90 m²</span><span class="tag">10 minuti</span><span class="tag">Classe A+++</span>': L["why1_tags"],
        "Con Soltherm™ non devi più aspettare ore prima che la stanza si riscaldi: il dispositivo distribuisce il calore rapidamente e in modo uniforme, mentre il sistema intelligente regola i consumi elettrici. <strong>Massimo calore senza spese inutili per il riscaldamento.</strong>": L[
            "why1_p1"
        ],
        "Perfetto per appartamenti, case, uffici e ambienti in cui fa sempre freddo.": L["why1_p2"],
        "Soltherm™ riscalda rapidamente l'ambiente": L["why1_alt"],
        "02 — INTELLIGENZA ARTIFICIALE E CONTROLLO SMART": L["why2_eye"],
        "Imposta la temperatura desiderata: l'intelligenza artificiale fa tutto per te": L["why2_h3"],
        '<span class="tag">Controllo AI</span><span class="tag">Display touchscreen</span><span class="tag">Wi-Fi · Telecomando</span>': L["why2_tags"],
        "Soltherm™ mantiene automaticamente la temperatura impostata e regola il consumo di energia elettrica. <strong>Gestisci tutte le funzioni dallo smartphone, dal telecomando o dal display touchscreen</strong>, senza nemmeno alzarti dal divano.": L[
            "why2_p1"
        ],
        "Perfetto per dormire, rilassarti e mantenere una temperatura stabile durante tutta la giornata.": L["why2_p2"],
        "Soltherm™ controllo AI e touchscreen": L["why2_alt"],
        "03 — QUATTRO FUNZIONI IN UN SOLO DISPOSITIVO": L["why3_eye"],
        "Sostituisci 4 apparecchi con uno solo: senza unità esterna né installazioni complicate": L["why3_h3"],
        '<span class="tag">4 in 1</span><span class="tag">HEPA H13 + carbone attivo</span><span class="tag">Installazione semplice</span>': L["why3_tags"],
        "Soltherm™ combina <strong>riscaldamento, raffrescamento, deumidificazione e purificazione dell'aria</strong> in un unico dispositivo compatto. Il doppio sistema di filtrazione HEPA H13 e carbone attivo trattiene la polvere e riduce i cattivi odori.": L[
            "why3_p1"
        ],
        "Dal gelo invernale al caldo estivo: un solo dispositivo per il comfort e un'aria più pulita tutto l'anno.": L["why3_p2"],
        "Soltherm™ quattro funzioni in un dispositivo": L["why3_alt"],
        "SÌ, VOGLIO SOLTHERM™ A €119,99 →": L["cta_section"],
        "🔒 Nessun anticipo · Solo €119,99 in contanti · Pagamento alla consegna": L["form_note_section"],
        "Confronto diretto": L["compare_label"],
        "Condizionatore tradizionale vs Soltherm™": L["compare_h2"],
        "Condizionatore tradizionale": L["compare_th_old"],
        "Velocità di riscaldamento": L["cmp_row1_label"],
        "Dipende dal modello": L["cmp_depends"],
        "✓ Calore in 10 minuti": L["cmp_row1_new"],
        "Efficienza energetica": L["cmp_row2_label"],
        "Dipende dalla classe": L["cmp_row2_old"],
        "✓ A+++": L["cmp_row2_new"],
        "Funzionalità": L["cmp_row3_label"],
        "Generalmente 2 funzioni": L["cmp_row3_old"],
        "✓ 4 funzioni in 1": L["cmp_row3_new"],
        "Purificazione dell'aria": L["cmp_row4_label"],
        "Principalmente filtri di base": L["cmp_row4_old"],
        "✓ HEPA H13 + carbone attivo": L["cmp_row4_new"],
        "Controllo": L["cmp_row5_label"],
        "Principalmente telecomando": L["cmp_row5_old"],
        "✓ AI, Wi-Fi, touchscreen e telecomando": L["cmp_row5_new"],
        "Installazione": L["cmp_row6_label"],
        "Generalmente con unità esterna": L["cmp_row6_old"],
        "✓ Senza unità esterna": L["cmp_row6_new"],
        "Cosa dicono chi lo usa a casa": L["reviews_h2"],
        '★ 4,8/5 · Acquisto verificato': L["reviews_sub"],
        "Finalmente fa caldo in casa — basta stare sotto le coperte.": L["rev1_h"],
        "«In inverno il nostro soggiorno era sempre piuttosto freddo, soprattutto la sera. Adesso accendo il riscaldamento mentre preparo la cena e in poco tempo la stanza diventa piacevolmente calda. Mi piace soprattutto il fatto che non devo continuare a regolare la temperatura. Era proprio quello che mi mancava.»": L[
            "rev1_p"
        ],
        "Recensione Soltherm™ soggiorno caldo": L["rev1_alt"],
        "Giulia R. — Roma, Cliente verificata": L["rev1_author"],
        "Senza unità esterna — esattamente quello che cercavo.": L["rev2_h"],
        "«Da tempo volevo installare un condizionatore in appartamento, ma non avevo voglia di fare lavori per montare l'unità esterna. Con questo è tutto molto più semplice. Apprezzo soprattutto il controllo dal telefono, anche se il telecomando è molto comodo. Sono davvero soddisfatto dell'acquisto.»": L[
            "rev2_p"
        ],
        "Recensione Soltherm™ senza unità esterna": L["rev2_alt"],
        "Marco B. — Milano, Cliente verificato": L["rev2_author"],
        "Camera calda e sonno confortevole senza continue regolazioni.": L["rev3_h"],
        "«Prima dovevo accendere e spegnere la stufetta più volte durante la serata, perché faceva troppo caldo oppure troppo freddo. Adesso imposto semplicemente la temperatura che desidero prima di andare a dormire. Mi è piaciuta anche la funzione di purificazione dell'aria. Davvero comodo avere tutto in un unico apparecchio.»": L[
            "rev3_p"
        ],
        "Recensione Soltherm™ camera da letto": L["rev3_alt"],
        "Anna M. — Napoli, Cliente verificata": L["rev3_author"],
        '<span class="eyebrow">Cosa include il pacco</span>': L["kit_eye"],
        "Soltherm™ + equipaggiamento completo in omaggio": L["kit_h2"],
        "Kit completo Soltherm™": L["kit_alt"],
        "<strong>1× Soltherm™</strong> — condizionatore 4 in 1, classe energetica A+++": L["kit_li1"],
        "1× Display touchscreen integrato": L["kit_li2"],
        "1× Telecomando": L["kit_li3"],
        "Doppio sistema di filtrazione HEPA H13 + carbone attivo": L["kit_li4"],
        "Sistema di controllo intelligente con AI": L["kit_li5"],
        "Controllo tramite smartphone via Wi-Fi": L["kit_li6"],
        "Garanzia di 4 anni": L["kit_li7"],
        "Spedizione express gratuita": L["kit_li8"],
        "Pagamento alla consegna — solo <strong>€119,99</strong> in contanti": L["kit_li9"],
        "Domande frequenti": L["faq_h2"],
        "Prodotti utili per la vita quotidiana, consegna in 24–48 ore con pagamento alla consegna.": L["footer_blurb"],
        "Alcune immagini presenti in questa pagina sono state generate o modificate con l’ausilio dell'intelligenza artificiale e sono utilizzate esclusivamente a scopo illustrativo. Potrebbero non rappresentare fedelmente l'aspetto reale, le dimensioni, i colori, le caratteristiche o le prestazioni del prodotto.": L[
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
        "Politica di spedizione": ship,
        "Politica di reso e rimborso": refund,
        f"https://shopbrelon.com/it/": f"https://shopbrelon.com/{fl}/",
        f'<li><a href="https://shopbrelon.com/it/about-us.html">Chi siamo</a></li>': f'<li><a href="https://shopbrelon.com/{fl}/about-us.html">{about}</a></li>',
        f'<li><a href="https://shopbrelon.com/it/contact-us.html">Contattaci</a></li>': f'<li><a href="https://shopbrelon.com/{fl}/contact-us.html">{contact}</a></li>',
        f'<li><a href="https://shopbrelon.com/it/privacy-policy.html">Privacy Policy</a></li>': f'<li><a href="https://shopbrelon.com/{fl}/privacy-policy.html">{privacy}</a></li>',
        f'<li><a href="https://shopbrelon.com/it/terms-conditions.html">Termini e Condizioni</a></li>': f'<li><a href="https://shopbrelon.com/{fl}/terms-conditions.html">{terms}</a></li>',
        f'<li><a href="https://shopbrelon.com/it/cookie-policy.html">Cookie Policy</a></li>': f'<li><a href="https://shopbrelon.com/{fl}/cookie-policy.html">{cookie}</a></li>',
        f'<li><a href="https://shopbrelon.com/it/shipping-policy.html">Politica di spedizione</a></li>': f'<li><a href="https://shopbrelon.com/{fl}/shipping-policy.html">{ship}</a></li>',
        f'<li><a href="https://shopbrelon.com/it/refund-policy.html">Politica di reso e rimborso</a></li>': f'<li><a href="https://shopbrelon.com/{fl}/refund-policy.html">{refund}</a></li>',
    }

    th_highlight = '<th class="highlight">Soltherm™</th>'
    if "compare_th_new" in L:
        rows[th_highlight] = f'<th class="highlight">{L["compare_th_new"]}</th>'

    for i, (q_it, a_it) in enumerate(L.get("faq_pairs_it", ()), start=1):
        q_key = f"faq_q{i}"
        a_key = f"faq_a{i}"
        if q_key in L and a_key in L:
            rows[q_it] = L[q_key]
            rows[a_it] = L[a_key]

    campaign = _campaign(geo)
    rows["239,98 €"] = fmt_was(campaign["price"], campaign["currency"])
    rows["119,99 €"] = fmt_now(campaign["price"], campaign["currency"])
    rows["€119,99"] = fmt_now(campaign["price"], campaign["currency"])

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
    "Politica di reso": "Politica di reso e rimborso",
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