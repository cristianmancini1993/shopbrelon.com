#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build ventarix_lang_packs.json (product copy per lang) + emit .py modules."""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def _load_ga() -> dict:
    tr: dict = {}
    for name in ("_ga_i18n_part1", "_ga_i18n_part2", "_ga_i18n_part3"):
        path = ROOT / f"{name}.py"
        spec = importlib.util.spec_from_file_location(name, path)
        mod = importlib.util.module_from_spec(spec)
        assert spec.loader is not None
        spec.loader.exec_module(mod)
        tr.update(mod.TRANSLATIONS)
    return tr


def _ty_pack(ga: dict) -> dict[str, str]:
    steps_it = [
        "Rispondi alla chiamata e <strong>conferma i tuoi dati</strong>",
        "Il tuo ordine verrà spedito entro <strong>24–48 ore</strong>",
        "Consegna a domicilio e <strong>pagamento alla consegna</strong>",
    ]
    ty: dict[str, str] = {
        "Ordine ricevuto — Attendi la chiamata di conferma | Ventarix™": ga["ty_title"].replace(
            "GlacierAir™", "Ventarix™"
        ),
        "Il tuo ordine Ventarix™ è stato registrato. Manca solo un ultimo passaggio: rispondi alla chiamata di conferma del nostro operatore.": ga[
            "ty_desc"
        ].replace("GlacierAir™", "Ventarix™"),
        "Usiamo cookie tecnici e di terze parti per migliorare la tua esperienza e per analisi.": ga["cookie_text"],
        "Il tuo ordine è stato registrato con successo!": ga["ty_h1"],
        "Perfetto — il tuo ordine è in elaborazione. Manca solo <strong>un ultimo passaggio</strong> per completarlo e far partire la spedizione.": ga[
            "ty_sub"
        ],
        "Il team shopbrelon al lavoro: call center e logistica COD": ga["ty_alt"],
        "👇 Cosa devi fare adesso": ga["ty_eyebrow"],
        "📞 Rispondi alla chiamata di conferma": ga["ty_action_title"],
        "Un nostro operatore ti contatterà <strong>nelle prossime ore</strong> per confermare il tuo ordine.": ga[
            "ty_action_body"
        ],
        "Se non rispondi alla chiamata, l'ordine verrà automaticamente annullato.": ga["ty_action_warn"],
        "🕒 Orari di contatto": ga["ty_hours_h"],
        "<strong>Lunedì – Sabato</strong> · 9:00 – 18:00": ga["ty_hours"],
        "📋 Cosa succede dopo": ga["ty_next_h"],
        "🔒 Pagamento alla consegna": ga["ty_badges"][0],
        "🛡️ Garanzia 24 mesi": ga["ty_badges"][1],
        "🔐 Protezione SSL": ga["ty_badges"][2],
        '<h4 class="site-footer__heading">Informazioni</h4>': f'<h4 class="site-footer__heading">{ga["info"]}</h4>',
        '<h4 class="site-footer__heading">Contatti</h4>': f'<h4 class="site-footer__heading">{ga["contacts"]}</h4>',
        "Tutti i diritti riservati.": ga["rights"],
        "— Tutti i diritti riservati.": f'— {ga["rights"]}.',
    }
    for it_s, loc_s in zip(steps_it, ga["ty_steps"], strict=True):
        ty[it_s] = loc_s
    return ty


# Ventarix™ product copy (per language). Chrome fields reuse GlacierAir where noted in build_base().
VX: dict[str, dict] = {
    "ro": {
        "title": "Ventarix™ — Încălzire puternică și economie de energie | −50%",
        "description": "Ventarix™: căldură puternică în 10 minute pentru până la 90 m², clasă A+++ și control inteligent. Patru funcții într-un singur dispozitiv. Livrare gratuită și plată ramburs.",
        "topbar": "🔥 DOAR AZI: −50% + LIVRARE GRATUITĂ — PLATĂ RAMBURS LA LIVRARE 🔥",
        "rating": "<strong>4,8/5</strong> — Peste <strong>10.000 de clienți mulțumiți</strong>",
        "gift_strip": "🤖 Control AI + 🔄 4 funcții în 1 + ⚡ Clasă A+++",
        "h1": "NU MAI SUFERI FRIGUL DIN CASĂ ȘI FACTURI ENORME LA ÎNCĂLZIRE — ALEGE VENTARIX™!",
        "lead": '<p class="lead hero-lead-intro"><strong>Aer condiționat electric de nouă generație — căldură rapidă în doar 10 minute pentru spații de până la 90 m²!</strong> Eficiență energetică A+++, menținere automată a temperaturii, reglare inteligentă a consumului și control de pe smartphone, telecomandă sau display touchscreen.</p>',
        "hero_alt": "Ventarix™ — produs și interfață touchscreen",
        "cta": "COMANDĂ VENTARIX™ CU 50% REDUCERE →",
        "form_note_hero": "🔒 Fără plată în avans · Fără card · Plătești doar la livrare",
        "section_benefits": "AVANTAJE PRINCIPALE",
        "feat1_h": "LIVRARE GRATUITĂ",
        "feat1_p": "Sosire rapidă în 24–48 ore",
        "feat2_h": "PLATĂ RAMBURS",
        "feat2_p": "Fără avans, fără card obligatoriu",
        "feat3_h": "GARANȚIE 4 ANI",
        "feat3_p": "Protecția achiziției tale timp de 48 luni",
        "feat4_h": "CĂLDURĂ ÎN 10 MINUTE",
        "feat4_p": "Încălzire confortabilă fără unitate exterioară",
        "section_limited": "OFERTĂ LIMITATĂ",
        "countdown_label": "⏰ REDUCEREA DE 50% EXPIRĂ ÎN",
        "cd_h": "Ore",
        "cd_m": "Min",
        "cd_s": "Sec",
        "stock_left": '<span class="left">Disponibilitate:</span>',
        "stock_right": '<span class="right">Ultimele bucăți la preț promoțional</span>',
        "live_html": "<strong>41 persoane</strong> se uită la Ventarix™ chiar acum",
        "live_js": "el.innerHTML = '<strong>' + count + ' persoane</strong> se uită la Ventarix™ chiar acum';",
        "order_h2": "Rezervă Ventarix™ la preț redus",
        "order_sub": "Completează formularul: un operator te va suna pentru a confirma comanda și livrarea kitului.",
        "label_name": "Nume și prenume*",
        "label_phone": "Număr de telefon*",
        "label_address": "Adresă de livrare*",
        "form_note_order": "🔒 Fără plată în avans · Livrare în 24–48 ore · Plată la livrare",
        "why1_eye": "01 — PUTERE TERMICĂ ȘI EFICIENȚĂ",
        "why1_h3": "CĂLDURĂ ÎN DOAR 10 MINUTE — PÂNĂ LA 90 M² FĂRĂ FACTURI URIAȘE!",
        "why1_tags": '<span class="tag">A+++</span><span class="tag">10 minute</span><span class="tag">Până la 90 m²</span>',
        "why1_p": "Gata cu aparate care încălzesc puțin și cresc factura! <strong>Ventarix™ încălzește rapid, distribuie uniform căldura și menține confortul și în zilele foarte reci!</strong> Clasa A+++ permite control inteligent al consumului. <strong>Mai multă căldură, mai puține risipe!</strong>",
        "why1_alt": "Ventarix™ — încălzire puternică și economie de energie",
        "why2_eye": "02 — TEHNOLOGIE SMART PENTRU CONFORT",
        "why2_h3": "CONTROL TEMPERATURĂ CU AI — GESTIONEAZĂ CALDURA DE PE TELEFON, TELECOMANDĂ SAU TOUCHSCREEN!",
        "why2_tags": '<span class="tag">Control AI</span><span class="tag">Display touchscreen</span><span class="tag">Wi-Fi</span><span class="tag">Telecomandă</span>',
        "why2_p1": "<strong>Control AI · Display touchscreen · Wi-Fi · Telecomandă</strong>",
        "why2_p2": "<strong>Fără reglaje manuale la nesfârșit!</strong> Ventarix™ menține singur temperatura setată, iar <strong>aplicația de pe telefon, telecomanda și displayul touchscreen</strong> îți permit să gestionezi fiecare mod ușor. <strong>Confort maxim dintr-o singură atingere!</strong>",
        "why2_alt": "Ventarix™ — control inteligent cu AI",
        "why3_eye": "03 — PATRU FUNCȚII ÎNTR-UN SINGUR CORP",
        "why3_h3": "DE CE SĂ CUMPERI 4 APARATE CÂND VENTARIX™ LE REUNESTE PE TOATE?",
        "why3_tags": '<span class="tag">4 în 1</span><span class="tag">Filtrare dublă HEPA + cărbune activ</span><span class="tag">Instalare simplă</span>',
        "why3_p": "Nu mai investi în electrocasnice separate la fiecare sezon! <strong>Ventarix™ integrează încălzire, răcire, dezumidificare și purificare a aerului</strong> într-o singură unitate compactă. <strong>Filtrul dublu HEPA și cărbune activ reține praful și atenuează mirosurile neplăcute.</strong> Fără unitate exterioară și fără montaj complicat! <strong>Un singur dispozitiv pentru confort tot anul și aer mai curat!</strong>",
        "why3_alt": "Ventarix™ — 4 funcții într-un singur dispozitiv",
        "compare_label": "COMPARAȚIE RAPIDĂ",
        "compare_h2": "DE CE SĂ PLĂTEȘTI MAI MULT PENTRU CLIMA TRADIȚIONALĂ CÂND VENTARIX™ OFERĂ MAI MULT?",
        "compare_th_old": "Aer condiționat tradițional",
        "reviews_h2": "RECOMANDAT DE CLIENTII NOȘTRI",
        "reviews_sub": "Evaluare excelentă: 4,8/5 din peste 2.476 recenzii verificate",
        "rev1_h": "Recenzie — Giulia",
        "rev1_p": "«L-am cumpărat pentru living, iarna era mereu prea rece. Acum camera se încălzește repede și aparatul e foarte silențios. Sunt foarte mulțumită, exact ce căutam!»",
        "rev1_a": "Giulia Ricci — Achiziție verificată",
        "rev1_alt": "Recenzie Ventarix™ — încălzire",
        "rev2_h": "Recenzie — Marco",
        "rev2_p": "«Aparat excelent! Încălzește rapid camera, e silențios și menține bine temperatura. L-am instalat fără probleme, sunt foarte mulțumit!»",
        "rev2_a": "Marco Rossi — Achiziție verificată",
        "rev2_alt": "Recenzie Ventarix™ — Marco",
        "rev3_h": "Recenzie — Anna",
        "rev3_p": "«Înainte reglam mereu vechiul aparat. Cu acesta setez temperatura și rămâne stabilă singură. Foarte comod, mai ales noaptea!»",
        "rev3_a": "Anna Moretti — Achiziție verificată",
        "rev3_alt": "Recenzie Ventarix™ — Anna",
        "kit_eye": "4 FUNCȚII PENTRU CONFORT ÎN ORICE SEZON",
        "kit_h2": "VENTARIX™ — CĂLDURĂ PUTERNICĂ ȘI CONTROL INTELIGENT ÎNTR-UN SINGUR DISPOZITIV!",
        "kit_h3": "KIT COMPLET VENTARIX™ CU 50% REDUCERE",
        "kit_alt": "Kit complet Ventarix™ cu reducere de 50%",
        "kit_promo1": "NU MAI PLĂTI PREA MULT LA ÎNCĂLZIRE — ALEGE CONFORT INTELIGENT!",
        "kit_promo_accent_tpl": "REDUCERE 50% — DOAR {now} ÎN LOC DE {was}!",
        "footer_blurb": "Produse utile pentru viața de zi cu zi, livrare în 24-48 ore cu plată ramburs.",
        "footer_info_h": '<h4 class="site-footer__heading">Informații</h4>',
        "footer_contact_h": '<h4 class="site-footer__heading">Contact</h4>',
        "footer_rights": "— Toate drepturile rezervate.",
        "compare_rows": [
            ("Încălzire și răcire", "Depinde de model", "✔ Da"),
            ("Dezumidificare", "Depinde de model", "✔ Da"),
            ("Purificare aer", "Depinde de model", "✔ HEPA H13 + cărbune activ"),
            ("Clasă energetică A+++", "Depinde de model", "✔ A+++"),
            ("Confort în 10 minute", "Depinde de condiții", "✔ 10 minute"),
            ("Control AI de pe telefon", "Depinde de model", "✔ Da"),
            ("Fără unitate exterioară", "În general nu", "✔ Da"),
        ],
        "kit_items": [
            "Încălzire eficientă în 10 minute",
            "Acoperire până la 90 m²",
            "4 funcții: cald, rece, dezumidificare și purificare",
            "Clasă energetică A+++",
            "Control inteligent cu AI",
            "Stabilizare automată a temperaturii",
            "Display touchscreen modern",
            "Control prin aplicație pe smartphone",
            "Telecomandă inclusă",
            "Filtrare dublă HEPA H13 + cărbune activ",
            "Fără unitate exterioară sau montaj complex",
            "Livrare gratuită",
            "Plată la livrare",
            "Garanție 4 ani",
        ],
    },
}


def build_base(lang: str, ga: dict, vx: dict) -> dict:
    return {
        "title": vx["title"],
        "description": vx["description"],
        "submitting": ga["submitting"],
        "cookie_text": ga["cookie_text"],
        "cookie_accept": ga["cookie_accept"],
        "cookie_learn": ga["cookie_learn"],
        **{k: vx[k] for k in vx if k not in ("title", "description")},
    }


def _vx_for(lang: str) -> dict:
    try:
        from ventarix_vx_rest import vx_for

        return vx_for(lang)
    except ImportError:
        if lang in VX:
            return VX[lang]
        raise KeyError(f"Missing VX copy for {lang}") from None


def main() -> None:
    ga_all = _load_ga()
    mod_map = {
        "ro": "ro",
        "es": "es",
        "de": "de",
        "pl": "pl",
        "hu": "hu",
        "sk": "sk",
        "si": "si",
        "hr": "hr",
        "pt": "pt",
        "cz": "cz",
        "lv": "lv",
    }
    packs: dict = {}
    for mod, ga_key in mod_map.items():
        if ga_key not in ga_all:
            raise KeyError(ga_key)
        ga = ga_all[ga_key]
        packs[mod] = {"base": build_base(ga_key, ga, _vx_for(ga_key)), "ty": _ty_pack(ga)}
    out = ROOT / "ventarix_lang_packs.json"
    out.write_text(json.dumps(packs, ensure_ascii=False, indent=2), encoding="utf-8")
    print("wrote", out, "langs:", list(packs))


if __name__ == "__main__":
    main()
