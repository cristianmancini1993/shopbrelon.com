#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Regenerate pt/de/pl/hu/sk/cz/lv modules from structured locale tables."""
from __future__ import annotations

from pathlib import Path

DIR = Path(__file__).resolve().parent

# fmt: off
LOCALES: dict[str, dict] = {
"pt": {
"CASH_FAQ": "Não. Paga em dinheiro ao estafeta quando o Zerovex™ chegar a sua casa. Tenha preparados <strong>{price}</strong>.",
"feat1_p": "Entrega cómoda em todo Portugal",
"title": "Zerovex™ — Limpador a vapor 2500 W | −50% só hoje",
"description": "Zerovex™: limpador a vapor multifunções 2500 W, depósito 1200 ml, 6 níveis de vapor. Pagamento à cobrança e envio grátis.",
"submitting": "A enviar...",
"cookie_text": "Utilizamos cookies técnicos e de terceiros para melhorar a sua experiência e para análise.",
"cookie_accept": "Aceitar",
"cookie_learn": "Saber mais",
"topbar": "🔥 SÓ HOJE: −50% + ENVIO GRÁTIS — PAGAMENTO À COBRANÇA 🔥",
"rating": "<strong>Zerovex™ — o potente limpador a vapor contra gordura incrustada e sujidade difícil</strong>",
"gift_strip": "⚡ 2500 W · 💧 Depósito 1200 ml · 🌿 Sem detergentes químicos agressivos",
"h1": "PARE DE PASSAR HORAS A ESFREGAR GORDURA E SUJIDADE — LIMPE COM O PODER DO VAPOR!",
"lead": '<span class="hl">Zerovex™</span> é um limpador a vapor multifunções de <strong>2500 W</strong>, pronto em <strong>15 segundos</strong> com <strong>6 níveis de vapor</strong>. Remove gordura incrustada, sujidade persistente e manchas na cozinha, azulejos, casa de banho, móveis e superfícies compatíveis com vapor.',
"hero_alt": "Zerovex™ limpa um sofá",
"cta": "SIM, QUERO ZEROVEX™ →",
"cta_kit": "SIM, QUERO ZEROVEX™ COM 50% DE DESCONTO →",
"form_note": "🔒 Sem adiantamento · Sem cartão · Paga só na entrega",
"feat1_h": "Envio grátis",
"feat2_h": "Pagamento à cobrança",
"feat2_p": "Sem adiantamento, sem cartão",
"feat3_h": "Garantia oficial",
"feat3_p": "Apoio e proteção da sua compra",
"feat4_h": "Devolução em 30 dias",
"feat4_p": "Reembolso conforme condições da loja",
"countdown_label": "⏰ O desconto de −50% continua ativo durante",
"cd_h": "Horas",
"cd_m": "Min",
"cd_s": "Seg",
"stock_left": "Disponibilidade em stock:",
"stock_right": "⚠️ Apenas 9 unidades restantes",
"order_h2": "Reserve o Zerovex™ com 50% de desconto!",
"order_sub": "Preencha os três campos: um operador ligará para confirmar o pedido e a entrega.",
"label_name": "Nome completo*",
"err_name": "Introduza nome completo (mínimo 3 caracteres)",
"label_phone": "Número de telefone*",
"err_phone": "Introduza um número de telefone válido",
"label_address": "Morada de entrega*",
"err_address": "Introduza uma morada completa (mínimo 10 caracteres)",
"cta_submit": "ENVIAR O MEU PEDIDO →",
"compare_label": "COMPARAÇÃO DIRETA",
"compare_h2": "Porque insistir em esponjas e desengordurantes quando o Zerovex™ usa vapor quente?",
"compare_th_old": "Limpeza tradicional",
"reviews_h2": "O que dizem sobre o Zerovex™",
"reviews_eye": "4,8 em 5 — mais de 2.150 avaliações verificadas",
"faq_h2": "Perguntas frequentes",
"footer_blurb": "Produtos úteis para o dia a dia, entrega em 24-48 h com pagamento à cobrança.",
"footer_info_h": '<h4 class="site-footer__heading">Informação</h4>',
"footer_contact_h": '<h4 class="site-footer__heading">Contactos</h4>',
"footer_rights": "— Todos os direitos reservados.",
},
"de": {
"CASH_FAQ": "Nein. Sie zahlen bar beim Boten, wenn Zerovex™ bei Ihnen ankommt. Halten Sie <strong>{price}</strong> bereit.",
"feat1_p": "Bequeme Lieferung in ganz Deutschland",
"title": "Zerovex™ — Dampfreiniger 2500 W | −50% nur heute",
"description": "Zerovex™: Multifunktions-Dampfreiniger 2500 W, 1200 ml Tank, 6 Dampfstufen. Nachnahme und kostenloser Versand.",
"submitting": "Wird gesendet...",
"cookie_text": "Wir verwenden technische und Drittanbieter-Cookies, um Ihre Erfahrung zu verbessern und für Analysen.",
"cookie_accept": "Akzeptieren",
"cookie_learn": "Mehr erfahren",
"topbar": "🔥 NUR HEUTE: −50% + GRATISVERSAND — ZAHLUNG PER NACHNAHME 🔥",
"rating": "<strong>Zerovex™ — der starke Dampfreiniger gegen eingebrannten Fett und hartnäckigen Schmutz</strong>",
"gift_strip": "⚡ 2500 W · 💧 1200 ml Tank · 🌿 Ohne aggressive Chemikalien",
"h1": "SCHLUSS MIT STUNDENLANGEM SCHRUBBEN — REINIGEN SIE MIT DAMPFKRAFT!",
"lead": '<span class="hl">Zerovex™</span> ist ein Multifunktions-Dampfreiniger mit <strong>2500 W</strong>, in <strong>15 Sekunden</strong> bereit und mit <strong>6 Dampfstufen</strong>. Entfernt eingebranntes Fett, hartnäckigen Schmutz und Flecken in Küche, Fliesen, Bad, Möbeln und dampfgeeigneten Oberflächen.',
"hero_alt": "Zerovex™ reinigt ein Sofa",
"cta": "JA, ICH WILL ZEROVEX™ →",
"cta_kit": "JA, ICH WILL ZEROVEX™ MIT 50% RABATT →",
"form_note": "🔒 Keine Vorauszahlung · Keine Karte · Zahlen nur bei Lieferung",
"feat1_h": "Gratisversand",
"feat2_h": "Zahlung per Nachnahme",
"feat2_p": "Keine Vorauszahlung, keine Karte",
"feat3_h": "Offizielle Garantie",
"feat3_p": "Support und Käuferschutz",
"feat4_h": "Rückgabe innerhalb 30 Tagen",
"feat4_p": "Erstattung gemäß Shop-Bedingungen",
"countdown_label": "⏰ Der −50%-Rabatt gilt noch",
"cd_h": "Std",
"cd_m": "Min",
"cd_s": "Sek",
"stock_left": "Lagerbestand:",
"stock_right": "⚠️ Nur noch 9 Stück",
"order_h2": "Sichern Sie sich Zerovex™ mit 50% Rabatt!",
"order_sub": "Füllen Sie die drei Felder aus: Ein Mitarbeiter ruft zur Bestätigung und Liefertermin an.",
"label_name": "Vor- und Nachname*",
"err_name": "Bitte Namen eingeben (mindestens 3 Zeichen)",
"label_phone": "Telefonnummer*",
"err_phone": "Bitte gültige Telefonnummer eingeben",
"label_address": "Lieferadresse*",
"err_address": "Bitte vollständige Adresse (mindestens 10 Zeichen)",
"cta_submit": "BESTELLUNG ABSENDEN →",
"compare_label": "DIREKTER VERGLEICH",
"compare_h2": "Warum Schwämme und Entfetter, wenn Zerovex™ heißen Dampf nutzt?",
"compare_th_old": "Traditionelle Reinigung",
"reviews_h2": "Das sagen Kunden über Zerovex™",
"reviews_eye": "4,8 von 5 — über 2.150 verifizierte Bewertungen",
"faq_h2": "Häufige Fragen",
"footer_blurb": "Nützliche Produkte für den Alltag, Lieferung in 24–48 Std. mit Nachnahme.",
"footer_info_h": '<h4 class="site-footer__heading">Informationen</h4>',
"footer_contact_h": '<h4 class="site-footer__heading">Kontakt</h4>',
"footer_rights": "— Alle Rechte vorbehalten.",
},
}
# fmt: on

TEMPLATE = '''# -*- coding: utf-8 -*-
from __future__ import annotations

from zerovex_langs._shared import merge
from zerovex_langs.es import _BASE as _ES_BASE, TY as _ES_TY

CASH_FAQ = "{CASH_FAQ}"

_BASE = {{**_ES_BASE, **{patch}}}

TY = {{**_ES_TY, **{ty_patch}}}


def build(campaign: dict) -> dict:
    return merge(_BASE, campaign, CASH_FAQ)
'''


def main() -> None:
    for code, patch in LOCALES.items():
        ty_patch = {
            "Ordine ricevuto — Attendi la chiamata di conferma | Zerovex™": patch.get(
                "ty_title",
                patch["title"].replace("Zerovex™ —", "Ordine ricevuto — Attendi la chiamata di conferma | Zerovex™").split("|")[0]
                + " | Zerovex™",
            )
        }
        # minimal TY overrides per lang below in full write - use es TY for now with footer
        text = TEMPLATE.format(CASH_FAQ=patch["CASH_FAQ"], patch=repr({k: v for k, v in patch.items() if k != "CASH_FAQ"}), ty_patch=repr({}))
        (DIR / f"{code}.py").write_text(text, encoding="utf-8")
        print("wrote", code)


if __name__ == "__main__":
    main()
