# -*- coding: utf-8 -*-
"""Adrice network forms for ARCTRON™ campaign landings."""
from __future__ import annotations

UID = "019e5073-c6e8-761d-ba43-d95167a20c29"
ACTION = "https://offers.adricenetwork.com/forms/html/"
SCRIPT = "https://offers.adricenetwork.com/forms/html/js-v2/"
WEBHOOK = "https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"

# Keyed by landing campaign folder id (arctron-{id}).
FORMS: dict[str, dict[str, str]] = {
    "2699": {
        "network_offer": "2699",
        "lp": "2732",
        "key": "aae61f4566b102d93d686e147212e499f4ea3759",
        "label_name": "Nume și prenume*",
        "ph_name": "Ion Popescu",
        "label_tel": "Număr de telefon*",
        "ph_tel": "+40 722 123 456",
        "label_addr": "Adresă de livrare*",
        "ph_addr": "Str. Victoriei 10, 010001 București",
        "cta": "COMANDĂ ARCTRON™ CU 50% REDUCERE →",
        "form_note": "🔒 Fără plată în avans · Livrare în 24–48 ore · Plată la livrare",
    },
    "2700": {
        "network_offer": "2702",
        "lp": "2735",
        "key": "bf0e8411b4fbe125ff55977b71d2adf71da8a1e7",
        "label_name": "Teljes név*",
        "ph_name": "Kovács János",
        "label_tel": "Telefonszám*",
        "ph_tel": "+36 30 123 4567",
        "label_addr": "Szállítási cím*",
        "ph_addr": "Fő utca 10., 1051 Budapest",
        "cta": "ARCTRON™ RENDELÉSE 50% KEDVEZMÉNNYEL →",
        "form_note": "🔒 Előleg nélkül · Szállítás 24–48 óra · Utánvét",
    },
    "2703": {
        "network_offer": "2703",
        "lp": "2736",
        "key": "2eb5fe96d9841cca9ceb4030a9fee8d7c40b8807",
        "label_name": "Jméno a příjmení*",
        "ph_name": "Jan Novák",
        "label_tel": "Telefonní číslo*",
        "ph_tel": "+420 777 123 456",
        "label_addr": "Doručovací adresa*",
        "ph_addr": "Václavské nám. 1, 110 00 Praha",
        "cta": "OBJEDNAT ARCTRON™ SE SLEVOU 50 % →",
        "form_note": "🔒 Bez platby předem · Doručení 24–48 h · Platba na dobírku",
    },
    "2704": {
        "network_offer": "2704",
        "lp": "2737",
        "key": "1f489629dbec4d08e9b416617959c4264831cc48",
        "label_name": "Imię i nazwisko*",
        "ph_name": "Jan Kowalski",
        "label_tel": "Numer telefonu*",
        "ph_tel": "+48 512 345 678",
        "label_addr": "Adres dostawy*",
        "ph_addr": "ul. Marszałkowska 10, 00-590 Warszawa",
        "cta": "ZAMÓW ARCTRON™ Z 50% RABATEM →",
        "form_note": "🔒 Bez przedpłaty · Dostawa 24–48 h · Płatność przy odbiorze",
    },
    "2705": {
        "network_offer": "2705",
        "lp": "2738",
        "key": "6a8abd999e46b2706c4dcc39786cd1917e1cc653",
        "label_name": "Ime i prezime*",
        "ph_name": "Ivan Horvat",
        "label_tel": "Telefonski broj*",
        "ph_tel": "+385 91 123 4567",
        "label_addr": "Adresa za dostavu*",
        "ph_addr": "Ilica 10, 10000 Zagreb",
        "cta": "NARUČI ARCTRON™ S 50% POPUSTA →",
        "form_note": "🔒 Bez platby unaprijed · Dostava 24–48 h · Plaćanje pouzećem",
    },
    "2706": {
        "network_offer": "2706",
        "lp": "2739",
        "key": "24371c405e1a0f022fa71072756277bb82b1e0ef",
        "label_name": "Meno a priezvisko*",
        "ph_name": "Ján Novák",
        "label_tel": "Telefónne číslo*",
        "ph_tel": "+421 912 123 456",
        "label_addr": "Doručovacia adresa*",
        "ph_addr": "Hlavná 10, 811 01 Bratislava",
        "cta": "OBJEDNAT ARCTRON™ SE SLEVOU 50 % →",
        "form_note": "🔒 Bez platby vopred · Doručenie 24–48 h · Platba na dobierku",
    },
    "2707": {
        "network_offer": "2707",
        "lp": "2740",
        "key": "7921ace7de6d62e740b12b6f96b19be404d0f7a3",
        "label_name": "Ime in priimek*",
        "ph_name": "Janez Novak",
        "label_tel": "Telefonska številka*",
        "ph_tel": "+386 40 123 456",
        "label_addr": "Naslov za dostavo*",
        "ph_addr": "Slovenska cesta 10, 1000 Ljubljana",
        "cta": "NAROČI ARCTRON™ S 50% POPUSTOM →",
        "form_note": "🔒 Brez predplačila · Dostava 24–48 h · Plačilo ob prevzemu",
    },
}


def render_form(campaign_id: str, geo: str, slug: str, offer_query: str) -> str:
    f = FORMS[campaign_id]
    ty = f"https://shopbrelon.com/{geo}/{slug}/thank-you.html{offer_query}"
    return f"""      <form class="tm-order-form order-form" action="{ACTION}" method="post">
        <label for="name">{f['label_name']}</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="{f['ph_name']}" required><br>
        <label for="tel">{f['label_tel']}</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="{f['ph_tel']}" required><br>
        <label for="street-address">{f['label_addr']}</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="{f['ph_addr']}" required><br>
        <input name="uid" type="hidden" value="{UID}" />
        <input name="offer" type="hidden" value="{f['network_offer']}" />
        <input name="lp" type="hidden" value="{f['lp']}" />
        <input name="thankyoupage" type="hidden" value="{ty}"/>
        <input name="webhook" type="hidden" value="{WEBHOOK}"/>
        <input name="_key" type="hidden" value="{f['key']}" />
        <div style="margin-top: 10px; text-align: center">
          <button name="submit" type="submit" class="cta-btn">{f['cta']}</button>
        </div>
        <p class="form-note">{f['form_note']}</p>
        <script src="{SCRIPT}" async></script>
      </form>"""
