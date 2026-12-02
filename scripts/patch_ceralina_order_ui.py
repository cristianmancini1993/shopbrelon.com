#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Unify Ceralina order-card UI (Ventarix/Ferrovex style): h2, intro, 3 fields, CTA, trust line."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

UID = "019e5073-c6e8-761d-ba43-d95167a20c29"
WEBHOOK_GEO = "https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"
WEBHOOK_IT = "https://hook.eu2.make.com/92u9ud4uispl6bfofh2akkxjb1krhmce"
ACTION = "https://offers.adricenetwork.com/forms/html/"
SCRIPT = "https://offers.adricenetwork.com/forms/html/js-v2/"
TMFP = "https://offers.adricenetwork.com/forms/tmfp/"

OFFERS: dict[str, dict[str, str]] = {
    "4095": {"geo": "lv", "slug": "ceralina-4095", "key": "d4cbfde7e7c09d5be530621cb551792a38e3dce4", "lp": "4135"},
    "3178": {"geo": "lt", "slug": "ceralina-3178", "key": "faf9d2da116ca8d65c1a34a5078e4e89d6fd690e", "lp": "3212"},
    "3177": {"geo": "de", "slug": "ceralina-3177", "key": "69ceb6d4cc523b832f70038d95b7bfb268c87da8", "lp": "3211"},
    "3176": {"geo": "es", "slug": "ceralina-3176", "key": "9d80bdd377a3af59acd1eb99ae42fac69abc6b51", "lp": "3210"},
    "1876": {"geo": "hr", "slug": "ceralina-1876", "key": "14d400d7bc2de6ece39a829ee5728f5412d6c830", "lp": "1896"},
    "1875": {"geo": "si", "slug": "ceralina-1875", "key": "0b7242b770ae0fc2c41fe4adf63f235573e21eab", "lp": "1895"},
    "1874": {"geo": "sk", "slug": "ceralina-1874", "key": "9b94fbcf57cfb5fdcb347a5b427ffde75ebf4445", "lp": "1894"},
    "1873": {"geo": "cz", "slug": "ceralina-1873", "key": "660c843a93f8359fd93141b1028ad7304eada45b", "lp": "1893"},
    "1476": {"geo": "pt", "slug": "ceralina-1476", "key": "82b9c6c61cca643cc0c6752551c53bfb28d1fcc6", "lp": "1496"},
    "1387": {"geo": "ro", "slug": "ceralina-1387", "key": "fadc87bb4635acdaa36735fc5cb5caa6be79e0d3", "lp": "1406"},
    "1386": {"geo": "pl", "slug": "ceralina-1386", "key": "26b745a752498f1eb8f1b87c639715722633f150", "lp": "1405"},
    "1382": {"geo": "hu", "slug": "ceralina-1382", "key": "aab11b604b11f9a63326ef720a343faf8379f1d0", "lp": "1408"},
}

COPY: dict[str, dict[str, str]] = {
    "it": {
        "h2": "Prenota Ceralina™ al prezzo scontato",
        "p": "Compila il modulo. Un operatore ti contatterà per confermare l'ordine e organizzare la spedizione del kit.",
        "label_name": "Nome e Cognome*",
        "label_tel": "Numero di Telefono*",
        "label_addr": "Indirizzo di consegna*",
        "ph_name": "Marco Rossi",
        "ph_tel": "+39 333 123 4567",
        "ph_addr": "Via Roma 10, 00100 Roma",
        "cta": "ORDINA CERALINA™ CON IL 50% DI SCONTO →",
        "note": "🔒 Senza pagamento anticipato · Consegna in 24–48 ore · Pagamento alla consegna",
    },
    "lv": {
        "h2": "Rezervējiet Ceralina™ par akcijas cenu",
        "p": "Aizpildiet veidlapu. Operators ar jums sazināsies, lai apstiprinātu pasūtījumu un noorganizētu komplekta piegādi.",
        "label_name": "Vārds un uzvārds*",
        "label_tel": "Tālruņa numurs*",
        "label_addr": "Piegādes adrese*",
        "ph_name": "Līga Bērziņa",
        "ph_tel": "+371 2123 4567",
        "ph_addr": "Brīvības iela 10, LV-1010 Rīga",
        "cta": "PASŪTĪT CERALINA™ AR 50% ATLAIDI →",
        "note": "🔒 Bez priekšapmaksas · Piegāde 24–48 stundās · Apmaksa piegādē",
    },
    "lt": {
        "h2": "Rezervuokite Ceralina™ už akcijos kainą",
        "p": "Užpildykite formą. Operatorius susisieks su jumis, kad patvirtintų užsakymą ir suorganizuotų rinkinio pristatymą.",
        "label_name": "Vardas ir pavardė*",
        "label_tel": "Telefono numeris*",
        "label_addr": "Pristatymo adresas*",
        "ph_name": "Ona Petrauskienė",
        "ph_tel": "+370 612 34567",
        "ph_addr": "Gedimino pr. 10, 01103 Vilnius",
        "cta": "UŽSAKYTI CERALINA™ SU 50% NUOLAIDA →",
        "note": "🔒 Be išankstinio mokėjimo · Pristatymas per 24–48 val. · Mokėjimas pristatant",
    },
    "de": {
        "h2": "Ceralina™ zum Aktionspreis reservieren",
        "p": "Füllen Sie das Formular aus. Ein Berater kontaktiert Sie, um die Bestellung zu bestätigen und den Versand des Sets zu planen.",
        "label_name": "Vorname und Nachname*",
        "label_tel": "Telefonnummer*",
        "label_addr": "Lieferadresse*",
        "ph_name": "Anna Müller",
        "ph_tel": "+49 170 123 4567",
        "ph_addr": "Hauptstraße 10, 10115 Berlin",
        "cta": "CERALINA™ JETZT MIT 50% RABATT BESTELLEN →",
        "note": "🔒 Keine Vorauszahlung · Lieferung in 24–48 Stunden · Zahlung bei Lieferung",
    },
    "es": {
        "h2": "Reserva Ceralina™ al precio con descuento",
        "p": "Rellena el formulario. Un operador te contactará para confirmar el pedido y organizar el envío del kit.",
        "label_name": "Nombre y apellidos*",
        "label_tel": "Número de teléfono*",
        "label_addr": "Dirección de entrega*",
        "ph_name": "María García",
        "ph_tel": "+34 612 345 678",
        "ph_addr": "Calle Mayor 10, 28013 Madrid",
        "cta": "PEDIR CERALINA™ CON 50% DE DESCUENTO →",
        "note": "🔒 Sin pago por adelantado · Entrega en 24–48 horas · Pago contra reembolso",
    },
    "hr": {
        "h2": "Rezervirajte Ceralina™ po promotivnoj cijeni",
        "p": "Ispunite obrazac. Operater će vas kontaktirati kako bi potvrdio narudžbu i organizirao dostavu kompleta.",
        "label_name": "Ime i prezime*",
        "label_tel": "Broj telefona*",
        "label_addr": "Adresa za dostavu*",
        "ph_name": "Ana Horvat",
        "ph_tel": "+385 91 234 5678",
        "ph_addr": "Ilica 10, 10000 Zagreb",
        "cta": "NARUČITE CERALINA™ S 50% POPUSTA →",
        "note": "🔒 Bez predujma · Dostava 24–48 h · Plaćanje pouzećem",
    },
    "si": {
        "h2": "Rezervirajte Ceralina™ po akcijski ceni",
        "p": "Izpolnite obrazec. Operater vas bo kontaktiral za potrditev naročila in organizacijo dostave kompleta.",
        "label_name": "Ime in priimek*",
        "label_tel": "Telefonska številka*",
        "label_addr": "Naslov za dostavo*",
        "ph_name": "Ana Novak",
        "ph_tel": "+386 40 123 456",
        "ph_addr": "Slovenska cesta 10, 1000 Ljubljana",
        "cta": "NAROČITE CERALINA™ Z 50% POPUSTOM →",
        "note": "🔒 Brez predplačila · Dostava 24–48 ur · Plačilo ob prevzemu",
    },
    "sk": {
        "h2": "Rezervujte Ceralina™ za akciovú cenu",
        "p": "Vyplňte formulár. Operátor vás bude kontaktovať, aby potvrdil objednávku a zorganizoval doručenie setu.",
        "label_name": "Meno a priezvisko*",
        "label_tel": "Telefónne číslo*",
        "label_addr": "Adresa doručenia*",
        "ph_name": "Mária Nováková",
        "ph_tel": "+421 912 345 678",
        "ph_addr": "Hlavná 10, 811 01 Bratislava",
        "cta": "OBJEDNAŤ CERALINA™ SO 50% ZĽAVOU →",
        "note": "🔒 Bez zálohy · Doručenie 24–48 h · Platba na dobierku",
    },
    "cz": {
        "h2": "Rezervujte Ceralina™ za akční cenu",
        "p": "Vyplňte formulář. Operátor vás bude kontaktovat, aby potvrdil objednávku a zorganizoval doručení setu.",
        "label_name": "Jméno a příjmení*",
        "label_tel": "Telefonní číslo*",
        "label_addr": "Doručovací adresa*",
        "ph_name": "Marie Nováková",
        "ph_tel": "+420 601 123 456",
        "ph_addr": "Václavské náměstí 10, 110 00 Praha",
        "cta": "OBJEDNAT CERALINA™ SE SLEVOU 50 % →",
        "note": "🔒 Bez zálohy · Doručení 24–48 h · Platba na dobírku",
    },
    "pt": {
        "h2": "Reserve a Ceralina™ ao preço promocional",
        "p": "Preencha o formulário. Um operador contactá-lo-á para confirmar a encomenda e organizar o envio do kit.",
        "label_name": "Nome e apelido*",
        "label_tel": "Número de telefone*",
        "label_addr": "Morada de entrega*",
        "ph_name": "Ana Silva",
        "ph_tel": "+351 912 345 678",
        "ph_addr": "Rua Augusta 10, 1100-053 Lisboa",
        "cta": "ENCOMENDAR CERALINA™ COM 50% DE DESCONTO →",
        "note": "🔒 Sem pagamento antecipado · Entrega em 24–48 h · Pagamento à cobrança",
    },
    "ro": {
        "h2": "Rezervă Ceralina™ la preț redus",
        "p": "Completați formularul. Un operator vă va contacta pentru a confirma comanda și a organiza livrarea kitului.",
        "label_name": "Nume și prenume*",
        "label_tel": "Număr de telefon*",
        "label_addr": "Adresa de livrare*",
        "ph_name": "Elena Popescu",
        "ph_tel": "+40 722 123 456",
        "ph_addr": "Str. Victoriei 10, 010063 București",
        "cta": "COMANDĂ CERALINA™ CU 50% REDUCERE →",
        "note": "🔒 Fără plată în avans · Livrare 24–48 h · Plată ramburs",
    },
    "pl": {
        "h2": "Zarezerwuj Ceralina™ w cenie promocyjnej",
        "p": "Wypełnij formularz. Konsultant skontaktuje się z Tobą, aby potwierdzić zamówienie i zorganizować dostawę zestawu.",
        "label_name": "Imię i nazwisko*",
        "label_tel": "Numer telefonu*",
        "label_addr": "Adres dostawy*",
        "ph_name": "Anna Kowalska",
        "ph_tel": "+48 512 345 678",
        "ph_addr": "ul. Marszałkowska 10, 00-590 Warszawa",
        "cta": "ZAMÓW CERALINA™ ZE ZNIŻKĄ 50% →",
        "note": "🔒 Bez przedpłaty · Dostawa 24–48 h · Płatność przy odbiorze",
    },
    "hu": {
        "h2": "Foglalja le a Ceralina™-t akciós áron",
        "p": "Töltse ki az űrlapot. Egy ügyintéző felveszi Önnel a kapcsolatot a rendelés megerősítéséhez és a szállítás egyeztetéséhez.",
        "label_name": "Teljes név*",
        "label_tel": "Telefonszám*",
        "label_addr": "Szállítási cím*",
        "ph_name": "Kovács Anna",
        "ph_tel": "+36 20 123 4567",
        "ph_addr": "Fő utca 10, 1051 Budapest",
        "cta": "CERALINA™ MEGRENDELÉSE 50% KEDVEZMÉNNYEL →",
        "note": "🔒 Nincs előleg · Szállítás 24–48 óra · Utánvét",
    },
}


def render_order_card(
    c: dict[str, str],
    offer: str,
    geo: str,
    slug: str,
    key: str,
    lp: str,
    *,
    it_offer: bool = False,
) -> str:
    oid = offer
    ty = f"https://shopbrelon.com/{geo}/{slug}/thank-you.html"
    if it_offer:
        ty = f"https://shopbrelon.com/it/ceralina/thank-you.html?offer_id=2924"
    webhook = WEBHOOK_IT if it_offer else WEBHOOK_GEO
    extra_hidden = ""
    extra_scripts = f"""
        <script>
        document.addEventListener('DOMContentLoaded', function () {{
          var params = new URLSearchParams(window.location.search);
          var campaign = params.get('utm_campaign') || '';
          var subidInput = document.querySelector('input[name="subid"]');
          if (subidInput) subidInput.value = campaign;
        }});
        </script>
        <script src="{TMFP}" crossorigin="anonymous" defer></script>""" if it_offer else ""
    subid_fields = """
        <input name="subid" id="subid" type="hidden" value="">
        <input name="tmfp" id="tmfp" type="hidden" value="">""" if it_offer else ""

    return f"""    <div class="order-card">
      <h2>{c['h2']}</h2>
      <p>{c['p']}</p>
      <form class="tm-order-form order-form" action="{ACTION}" method="post">
        <div class="field">
          <label for="name">{c['label_name']}</label>
          <input id="name" type="text" name="name" autocomplete="name" placeholder="{c['ph_name']}" required>
        </div>
        <div class="field">
          <label for="tel">{c['label_tel']}</label>
          <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="{c['ph_tel']}" required>
        </div>
        <div class="field">
          <label for="street-address">{c['label_addr']}</label>
          <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="{c['ph_addr']}" required>
        </div>
        <input name="uid" type="hidden" value="{UID}">
        <input name="offer" type="hidden" value="{oid}">
        <input name="lp" type="hidden" value="{lp}">{subid_fields}{extra_hidden}
        <input name="thankyoupage" type="hidden" value="{ty}">
        <input name="webhook" type="hidden" value="{webhook}">
        <input name="_key" type="hidden" value="{key}">
        <button name="submit" type="submit" class="cta-btn">{c['cta']}</button>
        <p class="form-note">{c['note']}</p>{extra_scripts}
        <script src="{SCRIPT}" async></script>
      </form>
    </div>"""


ORDER_CARD_RE = re.compile(
    r'    <div class="order-card">.*?      </form>\n    </div>\n',
    re.DOTALL,
)


def patch_landing(path: Path, block: str) -> None:
    html = path.read_text(encoding="utf-8")
    html, n = ORDER_CARD_RE.subn(block + "\n", html, count=1)
    if n != 1:
        raise RuntimeError(f"order-card not patched in {path} (matches={n})")
    path.write_text(html, encoding="utf-8")


def main() -> None:
    for oid, meta in OFFERS.items():
        geo = meta["geo"]
        path = ROOT / geo / meta["slug"] / "landing.html"
        block = render_order_card(COPY[geo], oid, geo, meta["slug"], meta["key"], meta["lp"])
        patch_landing(path, block)
        print("ok", path.relative_to(ROOT))

    it_path = ROOT / "it" / "ceralina" / "landing.html"
    it_block = render_order_card(
        COPY["it"],
        "2924",
        "it",
        "ceralina",
        "1a3bc1f27e85ce75c2c8dcbf481c0c36dc3ffd6c",
        "2957",
        it_offer=True,
    )
    patch_landing(it_path, it_block)
    print("ok", it_path.relative_to(ROOT))


if __name__ == "__main__":
    main()
