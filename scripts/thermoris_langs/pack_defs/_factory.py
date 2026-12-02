# -*- coding: utf-8 -*-
from __future__ import annotations

from thermoris_locale_data import DESC_COUNTRY
from thermoris_langs.pack_defs._mk import compare_rows, faq, kit_items, ty_pack


def _desc(country_phrase: str, lang: str) -> str:
    core = {
        "ro": "Thermoris™: climat confortabil acasă tot anul în circa 10 minute. Clasă A+++, filtre HEPA H13 și carbon activ. Patru funcții fără unitate exterioară.",
        "cs": "Thermoris™: příjemné klima doma celý rok asi za 10 minut. Třída A+++, filtry HEPA H13 a aktivní uhlí. Čtyři funkce bez venkovní jednotky.",
        "sl": "Thermoris™: udobje doma celo leto v približno 10 minutah. Razred A+++, filtri HEPA H13 in aktivno oglje. Štiri funkcije brez zunanje enote.",
        "sk": "Thermoris™: príjemné klima doma počas celého roka za asi 10 minút. Trieda A+++, filtre HEPA H13 a aktívne uhlie. Štyri funkcie bez vonkajšej jednotky.",
        "pl": "Thermoris™: komfortowy klimat w domu przez cały rok w ok. 10 minut. Klasa A+++, filtry HEPA H13 i węgiel aktywny. Cztery funkcje bez jednostki zewnętrznej.",
        "pt": "Thermoris™: conforto em casa o ano todo em cerca de 10 minutos. Classe A+++, filtros HEPA H13 e carvão ativo. Quatro funções sem unidade exterior.",
        "el": "Thermoris™: άνεση στο σπίτι όλο το χρόνο σε περίπου 10 λεπτά. Κλάση A+++, φίλτρα HEPA H13 και ενεργός άνθρακας. Τέσσερις λειτουργίες χωρίς εξωτερική μονάδα.",
        "hr": "Thermoris™: ugodna klima kod kuće cijele godine za oko 10 minuta. Razred A+++, HEPA H13 i aktivni ugljen. Četiri funkcije bez vanjske jedinice.",
        "es": "Thermoris™: confort en casa todo el año en unos 10 minutos. Clase A+++, filtros HEPA H13 y carbón activo. Cuatro funciones sin unidad exterior.",
        "de": "Thermoris™: ganzjähriger Komfort zu Hause in ca. 10 Minuten. Klasse A+++, HEPA-H13- und Aktivkohlefilter. Vier Funktionen ohne Außengerät.",
        "hu": "Thermoris™: otthoni komfort egész évben, kb. 10 perc alatt. A+++ osztály, HEPA H13 és aktívszén szűrők. Négy funkció kültéri egység nélkül.",
        "lt": "Thermoris™: komfortas namuose ištisus metus per ~10 min. A+++ klasė, HEPA H13 ir aktyvuota anglis. Keturios funkcijos be išorinio bloko.",
        "lv": "Thermoris™: komforts mājās visu gadu ap 10 minūtēs. A+++ klase, HEPA H13 un aktivētā ogle. Četras funkcijas bez āra bloka.",
    }[lang]
    pay = {
        "ro": f"Plată ramburs {country_phrase}.",
        "cs": f"Platba dobírkou {country_phrase}.",
        "sl": f"Plačilo po povzetju {country_phrase}.",
        "sk": f"Platba na dobierku {country_phrase}.",
        "pl": f"Płatność przy odbiorze {country_phrase}.",
        "pt": f"Pagamento na entrega {country_phrase}.",
        "el": f"Αντικαταβολή {country_phrase}.",
        "hr": f"Plaćanje pouzećem {country_phrase}.",
        "es": f"Pago contra reembolso {country_phrase}.",
        "de": f"Zahlung per Nachnahme {country_phrase}.",
        "hu": f"Utánvétes fizetés {country_phrase}.",
        "lt": f"Mokėjimas pristatymo metu {country_phrase}.",
        "lv": f"Apmaksa piegādē {country_phrase}.",
    }[lang]
    return f"{core} {pay}"


TEXT: dict[str, dict[str, str]] = {
    "ro": {
        "title": "Thermoris™ — Sistem climatic 4-în-1 | −50% doar azi",
        "submitting": "Se trimite...",
        "cookie_text": "Folosim cookie-uri tehnice și de la terți pentru a îmbunătăți experiența și pentru analiză.",
        "cookie_accept": "Accept",
        "cookie_learn": "Află mai multe",
        "topbar": "🔥 DOAR AZI: −50% + LIVRARE GRATUITĂ — PLATĂ RAMBURS 🔥",
        "rating": "<strong>4,8/5</strong> — Peste <strong>10.000 clienți mulțumiți</strong>",
        "gift_strip": "🌡️ Reglare inteligentă + 🌬️ Filtrare pe mai multe niveluri + ⚡ Clasă A+++",
        "h1": "ÎNCĂLZEȘTE CASA PÂNĂ LA 90 M² ÎN DOAR 10 MINUTE ȘI ECONOMISEȘTE LA ÎNCĂLZIRE!",
        "lead": '<p class="lead"><strong>Thermoris™</strong> încălzește rapid spații de până la 90 m² și reglează automat puterea pentru a evita risipa de energie! Clasă <strong>A+++</strong> — eficiență maximă cu consum redus. Vară răcește, dezumidifică și purifică aerul. 4 funcții într-un singur dispozitiv — fără unitate exterioară, montaj complicat sau costuri inutile!</p>',
        "hero_alt": "Thermoris™ — sistem climatic 4-în-1 pentru casă",
        "cta_hero": "VREAU THERMORIS™ ACUM →",
        "form_note_hero": "🔒 Fără plată în avans · Fără card · Plătiți doar la livrare",
        "feat1_h": "Livrare în 24–48 ore",
        "feat1_p": "Expediere rapidă în toată România",
        "feat2_h": "Plată ramburs",
        "feat2_p": "Plătiți doar când primiți produsul",
        "feat3_h": "Garanție 2 ani",
        "feat3_p": "Acoperire oficială inclusă",
        "feat4_h": "Retur în 30 zile",
        "feat4_p": "Rambursare simplă și gratuită.",
        "countdown_label": "⏰ REDUCEREA DE 50% SE TERMINĂ ÎN",
        "cd_h": "Ore",
        "cd_m": "Min",
        "cd_s": "Sec",
        "stock_left": '<span class="left">Disponibilitate:</span>',
        "stock_right": '<span class="right">Ultimele bucăți la preț promoțional</span>',
        "live_html": "<strong>41 persoane</strong> se uită la Thermoris™ chiar acum",
        "live_js": "el.innerHTML = '<strong>' + count + ' persoane</strong> se uită la Thermoris™ chiar acum';",
        "order_h2": "Rezervați Thermoris™ la preț redus",
        "order_sub": "Completați formularul: un operator vă va suna pentru a confirma comanda și livrarea kitului.",
        "label_name": "Nume și prenume*",
        "label_phone": "Număr de telefon*",
        "label_address": "Adresă de livrare*",
        "form_note_order": "🔒 Fără plată în avans · Livrare în 24–48 ore · Plată ramburs",
        "cta_order": "COMANDĂ THERMORIS™ CU −50% →",
        "why1_eye": "01 — Eficiență A+++ cu economii de până la 93% la energie",
        "why1_h3": "Confortul dorit în 10 minute, cu pierderi mai mici",
        "why1_tags": '<span class="tag">Clasă A+++</span><span class="tag">Reglare inteligentă</span><span class="tag">Temperatură stabilă</span>',
        "why1_p1": "Thermoris™ modulează singur puterea și aduce camera la temperatura setată în câteva minute, fără să ruleze continuu la maximum.",
        "why1_p2": "<strong>Temperatura ideală în 10 minute. Climă constantă. Consum redus.</strong>",
        "why1_p3": "Menține setările alese toată ziua, folosind doar energia necesară.",
        "why1_alt": "Thermoris™ clasă energetică A+++",
        "why2_eye": "02 — O soluție pentru tot anul, în orice sezon",
        "why2_h3": "Patru funcții într-o singură unitate",
        "why2_tags": '<span class="tag">Răcire</span><span class="tag">Încălzire</span><span class="tag">Dezumidificare</span><span class="tag">Purificare</span>',
        "why2_p1": "Un singur sistem 4-în-1 care răcește, încălzește, dezumidifică și purifică aerul tot anul.",
        "why2_p2": "<strong>Ținta termică în 10 minute, cu umiditatea și calitatea aerului sub control.</strong>",
        "why2_p3": "Înlocuiește mai multe aparate și se reglează singur în funcție de condițiile camerei.",
        "why2_alt": "Thermoris™ — 4 moduri de funcționare",
        "why3_eye": "03 — Mediu mai sănătos, departe de praf, polen și mirosuri",
        "why3_h3": "Filtrare pe mai multe niveluri pentru confort zilnic",
        "why3_tags": '<span class="tag">HEPA H13</span><span class="tag">Cărbune activ</span><span class="tag">Până la 99,8% impurități</span>',
        "why3_p1": "Thermoris™ gestionează clima și purifică aerul: prefiltrul reține praful, părul, polenul și firele de păr; HEPA H13 blochează particulele fine și PM2.5; carbonul activ reduce fumul și mirosurile.",
        "why3_p2": 'Cu un singur aparat coordonați <strong>temperatura, umiditatea și calitatea aerului</strong>.',
        "why3_p3": "Thermoris™ face casa mai confortabilă fără a o aglomera cu dispozitive separate.",
        "why3_alt": "Thermoris™ — filtrare pe mai multe niveluri",
        "compare_label": "Comparație rapidă",
        "compare_h2": "DE CE THERMORIS™ ÎNLOCUIEȘTE MAI MULTE APARATE",
        "compare_th_old": "Aer condiționat tradițional",
        "reviews_h2": "RECOMANDAT DE CLIENȚII NOȘTRI",
        "reviews_sub": "Evaluare excelentă: 4,8/5 din peste 2.476 recenzii verificate",
        "rev1_p": "«Căutam un singur aparat pentru toate anotimpurile. Camera se încălzește sau răcește repede și de pe telefon controlez totul. Îl folosim aproape zilnic.»",
        "rev1_a": "Andrea Conti — București, achiziție verificată",
        "rev1_alt": "Recenzie Thermoris™ Andrea",
        "rev2_p": "«La început l-am luat pentru dormitor, dar acum îl folosim în toate camerele. Foarte practic: răcește, încălzește și elimină umiditatea în exces. Simplu de folosit.»",
        "rev2_a": "Giulia Ricci — Cluj-Napoca, achiziție verificată",
        "rev2_alt": "Recenzie Thermoris™ Giulia",
        "rev3_p": "«Acasă avem des umiditate, iar dezumidificarea e foarte utilă. Aerul e mai plăcut și îl controlez ușor de pe telefon. Mulțumit de achiziție.»",
        "rev3_a": "Paolo Ferrari — Timișoara, achiziție verificată",
        "rev3_alt": "Recenzie Thermoris™ Paolo",
        "kit_eye": '<span class="eyebrow">În cutie.</span>',
        "kit_h2": "THERMORIS™ — UN DISPOZITIV ÎN LOC DE PATRU",
        "kit_h3": "Kit complet Thermoris™ la promoție",
        "kit_alt": "Kit complet Thermoris™ la promoție",
        "kit_promo1": "RĂCIRE + ÎNCĂLZIRE + DEZUMIDIFICARE + PURIFICARE AER",
        "kit_promo2": "4 FUNCȚII. 1 THERMORIS™. CONFORT ÎN ORICE SEZON.",
        "kit_promo_accent_tpl": "−50% DOAR AZI",
        "faq_h2": "ÎNTREBĂRI FRECVENTE",
        "footer_blurb": "Produse utile pentru viața de zi cu zi, livrare în 24–48 ore cu plată ramburs.",
        "footer_ai": "Unele imagini de pe această pagină au fost generate sau modificate cu ajutorul inteligenței artificiale și sunt folosite doar în scop ilustrativ. Este posibil să nu redau fidel aspectul real, dimensiunile, culorile, caracteristicile sau performanța produsului.",
        "footer_info_h": '<h4 class="site-footer__heading">Informații</h4>',
        "footer_contact_h": '<h4 class="site-footer__heading">Contact</h4>',
        "footer_rights": "— Toate drepturile rezervate.",
    },
}


def _faq_ro() -> list[tuple[str, str]]:
    return faq(
        (
            "Este necesară instalare profesională?",
            "Nu. Thermoris™ nu necesită unitate exterioară, conducte complicate sau lucrări costisitoare: îl poziționați unde aveți nevoie, îl conectați la priză și alegeți modul.",
        ),
        (
            "Ce funcții include Thermoris™?",
            "Include patru funcții — răcire, încălzire, dezumidificare și purificare — utile nu do vară, ci tot anul.",
        ),
        (
            "Ce suprafață poate acoperi?",
            "Thermoris™ acoperă spații de până la 120 m²; rezultatul depinde de plan, izolație, ferestre, expunere și climă.",
        ),
        (
            "Se poate controla de pe smartphone?",
            "Da: din aplicație porniți și opriți, setați temperatura, schimbați modurile și urmăriți funcționarea de la distanță.",
        ),
        (
            "Telecomanda este inclusă?",
            "Da. Telecomanda este deja în kit, fără costuri suplimentare.",
        ),
        (
            "Thermoris™ purifică cu adevărat aerul?",
            "Da, prin filtrare pe mai multe niveluri: prefiltru, HEPA H13 și carbon activ, eficient împotriva prafului, polenului, părului de animale, particulelor fine și mirosurilor.",
        ),
        (
            "Trebuie să plătesc în avans?",
            "Nu: plătiți curierului la livrare, fără card sau plată online anticipată.",
        ),
        (
            "În cât timp ajunge?",
            "De obicei în 24–48 ore de la confirmarea telefonică a comenzii.",
        ),
        (
            "Cât durează garanția?",
            "Pentru Thermoris™ este prevăzută garanție de 4 ani.",
        ),
    )


FAQ_BY_LANG: dict[str, list[tuple[str, str]]] = {
    "ro": _faq_ro(),
}


def make_pack(geo: str, lang: str) -> dict:
    from thermoris_langs.pack_defs.text_data import get_text

    t = dict(get_text(lang))
    t["description"] = _desc(DESC_COUNTRY[geo], lang)
    landing = {
        **t,
        "compare_rows": compare_rows(lang),
        "kit_items": kit_items(lang),
        "faq_pairs": faq_pairs(lang),
    }
    ty = _import_ty(lang)
    ty.update(
        {
            "Rispondi alla chiamata e <strong>conferma i tuoi dati</strong>": _ty_step1(lang),
            "Il tuo ordine verrà spedito entro <strong>24–48 ore</strong>": _ty_step2(lang),
            "Consegna a domicilio e <strong>pagamento alla consegna</strong>": _ty_step3(lang),
        }
    )
    return {"landing": landing, "ty": ty}


def _ty_step1(lang: str) -> str:
    from thermoris_langs.pack_defs._mk import _ty_step1 as s1

    return s1(lang)


def _ty_step2(lang: str) -> str:
    from thermoris_langs.pack_defs._mk import _ty_step2 as s2

    return s2(lang)


def _ty_step3(lang: str) -> str:
    from thermoris_langs.pack_defs._mk import _ty_step3 as s3

    return s3(lang)


def _import_ty(lang: str) -> dict[str, str]:
    mod_map = {
        "cs": "cz",
        "sl": "si",
        "el": "gr",
    }
    geo = mod_map.get(lang, lang)
    import importlib

    try:
        m = importlib.import_module(f"ventarix_langs.{geo}")
    except ModuleNotFoundError:
        fallback = {"gr": "es", "lt": "lv"}.get(geo, "es")
        m = importlib.import_module(f"ventarix_langs.{fallback}")
    ty = dict(m.TY)
    out: dict[str, str] = {}
    for k, v in ty.items():
        nk = k.replace("Ventarix™", "Thermoris™").replace("Ventarix", "Thermoris")
        nv = v.replace("Ventarix™", "Thermoris™").replace("Ventarix", "Thermoris")
        if k.startswith("Ordine ricevuto"):
            nk = "Ordine ricevuto — Attendi la chiamata di conferma | Thermoris™"
        if "ordine Ventarix" in k or "ordine Thermoris" in nk:
            nk = "Il tuo ordine Thermoris™ è stato registrato. Manca solo un ultimo passaggio: rispondi alla chiamata di conferma del nostro operatore."
        if "ordine Ventarix" in k:
            nv = nv.replace("Ventarix™", "Thermoris™")
        out[nk] = nv
    # ensure thermoris-specific meta keys
    if "Il tuo ordine Thermoris™ è stato registrato. Manca solo un ultimo passaggio: rispondi alla chiamata di conferma del nostro operatore." not in out:
        out[
            "Il tuo ordine Thermoris™ è stato registrato. Manca solo un ultimo passaggio: rispondi alla chiamata di conferma del nostro operatore."
        ] = out.get(
            "Il tuo ordine Ventarix™ è stato registrato. Manca solo un ultimo passaggio: rispondi alla chiamata di conferma del nostro operatore.",
            list(out.values())[1] if len(out) > 1 else "",
        ).replace("Ventarix™", "Thermoris™")
    out["Ordine ricevuto — Attendi la chiamata di conferma | Thermoris™"] = out.get(
        "Ordine ricevuto — Attendi la chiamata di conferma | Ventarix™",
        out.get("Ordine ricevuto — Attendi la chiamata di conferma | Thermoris™", ""),
    ).replace("Ventarix™", "Thermoris™")
    return out
