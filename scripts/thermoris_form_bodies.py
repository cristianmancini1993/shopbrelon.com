# -*- coding: utf-8 -*-
"""Thermoris™ order form — Calveria-style UI: 3 fields, localized labels, Thermoris CTA."""
from __future__ import annotations

import re

from thermoris_i18n import PHONE_PLACEHOLDER, _ADDRESS_PLACEHOLDER, _NAME_PLACEHOLDER

# (label_name, label_phone, label_address) — Ceralina/Calveria-style per market
FORM_LABELS: dict[str, tuple[str, str, str]] = {
    "it": ("Nome e Cognome*", "Numero di Telefono*", "Indirizzo di consegna*"),
    "ro": ("Nume și prenume*", "Număr de telefon*", "Adresa de livrare*"),
    "cz": ("Jméno a příjmení*", "Telefonní číslo*", "Doručovací adresa*"),
    "si": ("Ime in priimek*", "Telefonska številka*", "Naslov za dostavo*"),
    "sk": ("Meno a priezvisko*", "Telefónne číslo*", "Adresa doručenia*"),
    "pl": ("Imię i nazwisko*", "Numer telefonu*", "Adres dostawy*"),
    "pt": ("Nome e apelido*", "Número de telefone*", "Morada de entrega*"),
    "gr": ("Όνομα και επώνυμο*", "Αριθμός τηλεφώνου*", "Διεύθυνση παράδοσης*"),
    "hr": ("Ime i prezime*", "Broj telefona*", "Adresa za dostavu*"),
    "es": ("Nombre y apellidos*", "Número de teléfono*", "Dirección de entrega*"),
    "de": ("Vorname und Nachname*", "Telefonnummer*", "Lieferadresse*"),
    "hu": ("Teljes név*", "Telefonszám*", "Szállítási cím*"),
    "lt": ("Vardas ir pavardė*", "Telefono numeris*", "Pristatymo adresas*"),
    "lv": ("Vārds un uzvārds*", "Tālruņa numurs*", "Piegādes adrese*"),
}

IT_PLACEHOLDERS = ("Marco Rossi", "+39 333 123 4567", "Via Roma 10, 00100 Roma")


def _placeholders(geo: str) -> tuple[str, str, str]:
    if geo == "it":
        return IT_PLACEHOLDERS
    return (
        _NAME_PLACEHOLDER[geo],
        PHONE_PLACEHOLDER[geo],
        _ADDRESS_PLACEHOLDER[geo],
    )


def _f(label: str, fid: str, name: str, typ: str, ac: str, ph: str) -> str:
    return (
        f"        <div class=\"field\">\n"
        f"          <label for=\"{fid}\">{label}</label>\n"
        f"          <input id=\"{fid}\" type=\"{typ}\" name=\"{name}\" autocomplete=\"{ac}\" "
        f'placeholder="{ph}" required>\n'
        f"        </div>\n"
    )


def render_form(
    offer_id: str,
    geo: str,
    slug: str,
    forms_mod,
    *,
    cta: str,
    form_note: str,
) -> str:
    creds, _ = forms_mod.resolve_form(offer_id)
    labels = FORM_LABELS[geo]
    ph_name, ph_phone, ph_addr = _placeholders(geo)

    fields_html = (
        _f(labels[0], "name", "name", "text", "name", ph_name)
        + _f(labels[1], "tel", "tel", "tel", "tel", ph_phone)
        + _f(labels[2], "street-address", "street-address", "text", "street-address", ph_addr)
    )

    ty = f"https://shopbrelon.com/{geo}/{slug}/thank-you.html"

    return (
        f'      <form class="tm-order-form order-form" action="{forms_mod.ACTION}" method="post">\n'
        f"{fields_html}"
        f'        <input name="uid" type="hidden" value="{forms_mod.UID}">\n'
        f'        <input name="offer" type="hidden" value="{offer_id}">\n'
        f'        <input name="lp" type="hidden" value="{creds["lp"]}">\n'
        f'        <input name="thankyoupage" type="hidden" value="{ty}">\n'
        f'        <input name="webhook" type="hidden" value="{forms_mod.WEBHOOK}">\n'
        f'        <input name="_key" type="hidden" value="{creds["key"]}">\n'
        f'        <button name="submit" type="submit" class="cta-btn">{cta}</button>\n'
        f'        <p class="form-note">{form_note}</p>\n'
        f'        <script src="{forms_mod.SCRIPT}" async></script>\n'
        f"      </form>"
    )


def replace_form_in_html(
    html: str,
    offer_id: str,
    geo: str,
    slug: str,
    forms_mod,
    *,
    cta: str,
    form_note: str,
) -> str:
    new_form = render_form(offer_id, geo, slug, forms_mod, cta=cta, form_note=form_note)
    return re.sub(
        r'<form class="tm-order-form order-form"[^>]*>.*?</form>',
        new_form,
        html,
        count=1,
        flags=re.DOTALL,
    )
