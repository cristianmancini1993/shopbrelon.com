# -*- coding: utf-8 -*-
from __future__ import annotations


def faq_block(pairs: list[tuple[str, str]]) -> dict[str, str]:
    out: dict[str, str] = {}
    for i, (q, a) in enumerate(pairs, 1):
        out[f"faq_q{i}"] = f"<span>{q}</span>"
        out[f"faq_a{i}"] = f"<p>{a}</p>"
    return out


def live_html(n_word: str, phrase: str) -> str:
    return (
        f'<span id="liveCount" data-live="&lt;strong&gt;{{n}} {n_word}&lt;/strong&gt; {phrase}">'
        f"<strong>41 {n_word}</strong> {phrase}</span>"
    )


def ty_pack(
    *,
    page_title: str,
    page_desc: str,
    cookie_long: str,
    cookie_short: str,
    success: str,
    processing: str,
    team_alt: str,
    what_now: str,
    answer_call: str,
    operator_call: str,
    no_answer: str,
    hours_title: str,
    hours: str,
    what_next: str,
    step1: str,
    step2: str,
    step3: str,
    cod: str,
    warranty: str,
    ssl: str,
    info_h: str,
    contact_h: str,
    rights: str,
) -> dict[str, str]:
    return {
        "Ordine ricevuto — Attendi la chiamata di conferma | Autronix™": page_title,
        "Il tuo ordine Autronix™ è stato registrato. Manca solo un ultimo passaggio: rispondi alla chiamata di conferma del nostro operatore.": page_desc,
        "Utilizziamo cookie tecnici e di terze parti per migliorare la tua esperienza sul sito e analizzare il traffico.": cookie_long,
        "Usiamo cookie tecnici e di terze parti per migliorare la tua esperienza e per analisi.": cookie_short,
        "Il tuo ordine è stato registrato con successo!": success,
        "Perfetto — il tuo ordine è in elaborazione. Manca solo <strong>un ultimo passaggio</strong> per completarlo e far partire la spedizione.": processing,
        "Il team shopbrelon al lavoro: call center e logistica COD": team_alt,
        "👇 Cosa devi fare adesso": what_now,
        "📞 Rispondi alla chiamata di conferma": answer_call,
        "Un nostro operatore ti contatterà <strong>nelle prossime ore</strong> per confermare il tuo ordine.": operator_call,
        "Se non rispondi alla chiamata, l'ordine verrà automaticamente annullato.": no_answer,
        "🕒 Orari di contatto": hours_title,
        "<strong>Lunedì – Sabato</strong> · 9:00 – 18:00": hours,
        "📋 Cosa succede dopo": what_next,
        "Rispondi alla chiamata e <strong>conferma i tuoi dati</strong>": step1,
        "Il tuo ordine verrà spedito entro <strong>24–48 ore</strong>": step2,
        "Consegna a domicilio e <strong>pagamento alla consegna</strong>": step3,
        "🔒 Pagamento alla consegna": cod,
        "🛡️ Garanzia 14 giorni": warranty,
        "🔐 Protezione SSL": ssl,
        '<h4 class="site-footer__heading">Informazioni</h4>': info_h,
        '<h4 class="site-footer__heading">Contatti</h4>': contact_h,
        "— Tutti i diritti riservati.": rights,
    }