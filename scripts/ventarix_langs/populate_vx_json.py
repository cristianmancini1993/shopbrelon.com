#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate ventarix_langs/vx/*.json from Italian source strings via Pons (en pivot)."""
from __future__ import annotations

import copy
import json
import time
from pathlib import Path

from deep_translator import GoogleTranslator

ROOT = Path(__file__).resolve().parent
VX = ROOT / "vx"
RO = json.loads((VX / "ro_template.json").read_text(encoding="utf-8"))

# Italian product copy (Ventarix™) — source meaning from it/ventarix-3990/landing.html
IT: dict = {
    "title": "Ventarix™ — Riscaldamento potente e risparmio energia | −50%",
    "description": "Ventarix™: calore potente in 10 minuti fino a 90 m², classe A+++ e controllo intelligente. Quattro funzioni in un solo dispositivo. Spedizione gratuita e pagamento alla consegna.",
    "topbar": "🔥 SOLO OGGI: −50% + SPEDIZIONE GRATUITA — PAGAMENTO ALLA CONSEGNA 🔥",
    "rating": "<strong>4,8/5</strong> — Più di <strong>10.000 clienti soddisfatti</strong>",
    "gift_strip": "🤖 Controllo AI + 🔄 4 funzioni in 1 + ⚡ Classe A+++",
    "h1": "BASTA SOFFRIRE IL FREDDO IN CASA E PAGARE BOLLETTE DEL RISCALDAMENTO ESAGERATE — SCEGLI VENTARIX™!",
    "lead": '<p class="lead hero-lead-intro"><strong>Condizionatore elettrico di nuova generazione — calore rapido in soli 10 minuti per ambienti fino a 90 m²!</strong> Efficienza energetica A+++, mantenimento automatico della temperatura, regolazione intelligente dei consumi e controllo tramite smartphone, telecomando o display touchscreen.</p>',
    "hero_alt": "Ventarix™ — prodotto e interfaccia touchscreen",
    "cta": "ORDINA VENTARIX™ CON IL 50% DI SCONTO →",
    "form_note_hero": "🔒 Nessun pagamento anticipato · Nessuna carta richiesta · Paghi solo alla consegna",
    "section_benefits": "VANTAGGI PRINCIPALI",
    "feat1_h": "CONSEGNA GRATUITA",
    "feat1_p": "Arrivo rapido entro 24–48 ore",
    "feat2_h": "PAGAMENTO ALLA CONSEGNA",
    "feat2_p": "Nessun anticipo, nessuna carta obbligatoria",
    "feat3_h": "GARANZIA 4 ANNI",
    "feat3_p": "Protezione acquisto per 48 mesi",
    "feat4_h": "CALORE IN 10 MINUTI",
    "feat4_p": "Riscaldamento confortevole senza unità esterna",
    "section_limited": "OFFERTA LIMITATA",
    "countdown_label": "⏰ LO SCONTO DEL 50% SCADE TRA",
    "cd_h": "Ore",
    "cd_m": "Min",
    "cd_s": "Sec",
    "stock_left": '<span class="left">Disponibilità:</span>',
    "stock_right": '<span class="right">Ultimi pezzi a prezzo promozionale</span>',
    "live_html": "<strong>41 persone</strong> stanno guardando Ventarix™ in questo momento",
    "live_js": "el.innerHTML = '<strong>' + count + ' persone</strong> stanno guardando Ventarix™ in questo momento';",
    "order_h2": "Prenota Ventarix™ a prezzo scontato",
    "order_sub": "Compila il modulo: un operatore ti chiamerà per confermare l'ordine e la consegna del kit.",
    "label_name": "Nome e cognome*",
    "label_phone": "Numero di telefono*",
    "label_address": "Indirizzo di consegna*",
    "form_note_order": "🔒 Nessun anticipo · Consegna in 24–48 ore · Pagamento alla consegna",
    "why1_eye": "01 — POTENZA TERMICA ED EFFICIENZA",
    "why1_h3": "CALORE IN SOLO 10 MINUTI — FINO A 90 M² SENZA BOLLETTE SALATE!",
    "why1_tags": '<span class="tag">A+++</span><span class="tag">10 minuti</span><span class="tag">Fino a 90 m²</span>',
    "why1_p": "Basta con apparecchi che scaldano poco e fanno salire la bolletta! <strong>Ventarix™ si scalda rapidamente, distribuisce il calore in modo uniforme e mantiene il comfort anche nelle giornate più fredde!</strong> La classe A+++ permette un controllo intelligente dei consumi. <strong>Più calore, meno sprechi!</strong>",
    "why1_alt": "Ventarix™ — riscaldamento potente e risparmio energia",
    "why2_eye": "02 — TECNOLOGIA SMART PER IL COMFORT",
    "why2_h3": "CONTROLLO TEMPERATURA CON AI — GESTISCI IL CALORE DA TELEFONO, TELECOMANDO O TOUCHSCREEN!",
    "why2_tags": '<span class="tag">Controllo AI</span><span class="tag">Display touchscreen</span><span class="tag">Wi-Fi</span><span class="tag">Telecomando</span>',
    "why2_p1": "<strong>Controllo AI · Display touchscreen · Wi-Fi · Telecomando</strong>",
    "why2_p2": "<strong>Niente regolazioni manuali infinite!</strong> Ventarix™ mantiene da solo la temperatura impostata, e <strong>l'app sul telefono, il telecomando e il display touchscreen</strong> ti permettono di gestire ogni modalità con facilità. <strong>Massimo comfort con un solo tocco!</strong>",
    "why2_alt": "Ventarix™ — controllo intelligente con AI",
    "why3_eye": "03 — QUATTRO FUNZIONI IN UN SOLO CORPO",
    "why3_h3": "PERCHÉ COMPRARE 4 APPARECCHI QUANDO VENTARIX™ LI RIUNISCE TUTTI?",
    "why3_tags": '<span class="tag">4 in 1</span><span class="tag">Doppia filtrazione HEPA + carbone attivo</span><span class="tag">Installazione semplice</span>',
    "why3_p": "Smetti di investire in elettrodomestici separati ogni stagione! <strong>Ventarix™ integra riscaldamento, raffrescamento, deumidificazione e purificazione dell'aria</strong> in un'unica unità compatta. <strong>Il doppio filtro HEPA e il carbone attivo trattengono la polvere e attenuano gli odori sgradevoli.</strong> Nessuna unità esterna e nessun montaggio complicato! <strong>Un solo dispositivo per comfort tutto l'anno e aria più pulita!</strong>",
    "why3_alt": "Ventarix™ — 4 funzioni in un dispositivo",
    "compare_label": "CONFRONTO RAPIDO",
    "compare_h2": "PERCHÉ PAGARE DI PIÙ PER IL CLIMA TRADIZIONALE QUANDO VENTARIX™ OFFRE DI PIÙ?",
    "compare_th_old": "Climatizzatore tradizionale",
    "reviews_h2": "CONSIGLIATO DAI NOSTRI CLIENTI",
    "reviews_sub": "Valutazione eccellente: 4,8/5 da oltre 2.476 recensioni verificate",
    "rev1_p": "«L'ho comprato per il salotto perché d'inverno faceva sempre un po' freddo. Ora la stanza si scalda velocemente e il condizionatore è davvero silenzioso. Sono molto soddisfatta, proprio quello che cercavo!»",
    "rev2_p": "«Ottimo condizionatore! Riscalda velocemente la stanza, è silenzioso e mantiene bene la temperatura. L'ho installato senza problemi, sono davvero soddisfatto dell'acquisto!»",
    "rev3_p": "«Prima dovevo regolare continuamente il vecchio condizionatore. Con questo imposto la temperatura e rimane stabile da sola. Comodissimo, soprattutto di notte!»",
    "kit_eye": "4 FUNZIONI PER IL COMFORT IN OGNI STAGIONE",
    "kit_h2": "VENTARIX™ — CALORE POTENTE E CONTROLLO INTELLIGENTE IN UN SOLO DISPOSITIVO!",
    "kit_h3": "KIT COMPLETO VENTARIX™ CON 50% DI SCONTO",
    "kit_alt": "Kit completo Ventarix™ con sconto del 50%",
    "kit_promo1": "SMETTI DI PAGARE TROPPO PER IL RISCALDAMENTO — SCEGLI IL COMFORT INTELLIGENTE!",
    "kit_promo_accent_tpl": "SCONTO 50% — SOLO {now} INVECE DI {was}!",
    "footer_blurb": "Prodotti utili per la vita quotidiana, consegna in 24–48 ore con pagamento alla consegna.",
    "footer_info_h": '<h4 class="site-footer__heading">Informazioni</h4>',
    "footer_contact_h": '<h4 class="site-footer__heading">Contatti</h4>',
    "footer_rights": "— Tutti i diritti riservati.",
    "compare_rows": [
        ("Riscaldamento e raffrescamento", "Dipende dal modello", "✔ Sì"),
        ("Deumidificazione", "Dipende dal modello", "✔ Sì"),
        ("Purificazione aria", "Dipende dal modello", "✔ HEPA H13 + carbone attivo"),
        ("Classe energetica A+++", "Dipende dal modello", "✔ A+++"),
        ("Comfort in 10 minuti", "Dipende dalle condizioni", "✔ 10 minuti"),
        ("Controllo AI da telefono", "Dipende dal modello", "✔ Sì"),
        ("Senza unità esterna", "In genere no", "✔ Sì"),
    ],
    "kit_items": [
        "Riscaldamento efficiente in 10 minuti",
        "Copertura fino a 90 m²",
        "4 funzioni: caldo, freddo, deumidificazione e purificazione",
        "Classe energetica A+++",
        "Controllo intelligente con AI",
        "Stabilizzazione automatica della temperatura",
        "Display touchscreen moderno",
        "Controllo tramite app smartphone",
        "Telecomando incluso",
        "Doppia filtrazione HEPA H13 + carbone attivo",
        "Senza unità esterna o montaggio complesso",
        "Spedizione gratuita",
        "Pagamento alla consegna",
        "Garanzia 4 anni",
    ],
}

LANGS = {
    "pl": "pl",
    "hu": "hu",
    "sk": "sk",
    "si": "sl",
    "hr": "hr",
    "pt": "pt",
    "cz": "cs",
    "lv": "lv",
}

ORDER_H2 = {
    "pl": "Zarezerwuj Ventarix™ w cenie promocyjnej",
    "hu": "Foglalja le a Ventarix™-et akciós áron",
    "sk": "Rezervujte Ventarix™ za akciovú cenu",
    "si": "Rezervirajte Ventarix™ po akcijski ceni",
    "hr": "Rezervirajte Ventarix™ po promotivnoj cijeni",
    "pt": "Reserve o Ventarix™ ao preço promocional",
    "cz": "Rezervujte Ventarix™ za akční cenu",
    "lv": "Rezervējiet Ventarix™ par akcijas cenu",
}

VERIFIED = {
    "pl": "Zweryfikowany zakup",
    "hu": "Ellenőrzött vásárlás",
    "sk": "Overený nákup",
    "si": "Preverjen nakup",
    "hr": "Provjerena kupnja",
    "pt": "Compra verificada",
    "cz": "Ověřený nákup",
    "lv": "Verificēts pirkums",
}

REVIEW_LBL = {
    "pl": "Recenzja",
    "hu": "Értékelés",
    "sk": "Recenzia",
    "si": "Mnenje",
    "hr": "Recenzija",
    "pt": "Avaliação",
    "cz": "Recenze",
    "lv": "Atsauksme",
}


def collect_it_strings(obj, out: set[str]) -> None:
    if isinstance(obj, str):
        out.add(obj)
    elif isinstance(obj, dict):
        for val in obj.values():
            collect_it_strings(val, out)
    elif isinstance(obj, (list, tuple)):
        for item in obj:
            collect_it_strings(item, out)


def deep_map(obj, table: dict[str, str]):
    if isinstance(obj, str):
        return table.get(obj, obj)
    if isinstance(obj, dict):
        return {k: deep_map(v, table) for k, v in obj.items()}
    if isinstance(obj, list):
        return [deep_map(x, table) for x in obj]
    if isinstance(obj, tuple):
        return tuple(deep_map(x, table) for x in obj)
    return obj


def translate_table(texts: list[str], target: str, cache: dict) -> dict[str, str]:
    key = f"it:{target}"
    if key in cache:
        return cache[key]
    tr = GoogleTranslator(source="it", target=target)
    out: dict[str, str] = {}
    for i, src in enumerate(texts, 1):
        if not src.strip():
            out[src] = src
            continue
        for attempt in range(8):
            try:
                out[src] = tr.translate(src) or src
                break
            except Exception:
                time.sleep(min(30, 2**attempt))
        else:
            out[src] = src
        if i % 10 == 0:
            print(f"  {target} {i}/{len(texts)}", flush=True)
        time.sleep(2.0)
    cache[key] = out
    return out


def fix_reviews(base: dict, code: str) -> None:
    lbl = REVIEW_LBL[code]
    ver = VERIFIED[code]
    base["rev1_h"] = f"{lbl} — Giulia"
    base["rev2_h"] = f"{lbl} — Marco"
    base["rev3_h"] = f"{lbl} — Anna"
    base["rev1_a"] = f"Giulia Ricci — {ver}"
    base["rev2_a"] = f"Marco Rossi — {ver}"
    base["rev3_a"] = f"Anna Moretti — {ver}"
    base["rev1_alt"] = base["rev1_alt"].replace("Riscaldamento", base.get("rev1_alt", ""))  # patched below
    heat = {
        "pl": "ogrzewanie",
        "hu": "fűtés",
        "sk": "kúrenie",
        "si": "ogrevanje",
        "hr": "grijanje",
        "pt": "aquecimento",
        "cz": "vytápění",
        "lv": "apkure",
    }.get(code, "heat")
    base["rev1_alt"] = f"{REVIEW_LBL[code]} Ventarix™ — {heat}"
    base["rev2_alt"] = f"{REVIEW_LBL[code]} Ventarix™ — Marco"
    base["rev3_alt"] = f"{REVIEW_LBL[code]} Ventarix™ — Anna"


def main() -> None:
    it_pack = copy.deepcopy(IT)
    strings: set[str] = set()
    collect_it_strings(it_pack, strings)
    ordered = sorted(strings, key=len)
    cache_path = ROOT / "_it_translate_cache.json"
    cache = json.loads(cache_path.read_text(encoding="utf-8")) if cache_path.exists() else {}

    for code, target in LANGS.items():
        print("===", code, flush=True)
        table = translate_table(ordered, target, cache)
        pack = deep_map(it_pack, table)
        fix_reviews(pack, code)
        pack["order_h2"] = ORDER_H2[code]
        (VX / f"{code}.json").write_text(
            json.dumps(pack, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        cache_path.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8")
        print("wrote", code, flush=True)


if __name__ == "__main__":
    main()
