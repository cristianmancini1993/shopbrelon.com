# -*- coding: utf-8 -*-
"""Unbreakable Offers network form credentials per Cozano offer id."""
UID = "019f60b6-67ee-7a56-b0df-125ed31d74aa"
WEBHOOK = "https://hook.eu2.make.com/r2gfjkw7iuyl4soda33akx2lcmn4kxj6"
ACTION = "https://offers.unbreakable-offers.com/forms/html/"
SCRIPT = "https://offers.unbreakable-offers.com/forms/html/js-v2/"
TMFP_SCRIPT = "https://offers.unbreakable-offers.com/forms/tmfp/"

FORM_TRACKING = """        <input name="tmfp" id="tmfp" type="hidden" value="" />
        <div style="margin-top: 10px; text-align: center">
          <button name="submit" type="submit">{cta_text}</button>
        </div>
        <script>
document.addEventListener("DOMContentLoaded", function () {{
  var params = new URLSearchParams(window.location.search);
  var campaign = params.get("utm_campaign") || "";
  var subidInput = document.querySelector('input[name="subid"]');
  if (subidInput) {{ subidInput.value = campaign; }}
}});
        </script>
        <script src="{tmfp_script}" crossorigin="anonymous" defer></script>
        <script src="{form_script}" async></script>"""

FORMS = {
    "418": {
        "key": "6e3fc4ad584323bdc9ef4d3357b98b1f7b05b0de",
        "label_name": "Celé jméno*",
        "ph_name": "Jan Novák",
        "label_tel": "Telefon*",
        "ph_tel": "+420 777 123 456",
        "label_addr": "Doručovací adresa*",
        "ph_addr": "Václavské náměstí 1, 110 00 Praha",
    },
    "322": {
        "key": "cc2d0457ed0ef299c15ad585de313db8417fce73",
        "label_name": "Vollständiger Name*",
        "ph_name": "Max Mustermann",
        "label_tel": "Telefonnummer*",
        "ph_tel": "+49 170 1234567",
        "label_addr": "Lieferadresse*",
        "ph_addr": "Hauptstraße 10, 10115 Berlin",
    },
    "419": {
        "key": "0cc0ddcaab69343543cbb3d1ffd28989c69a3b03",
        "label_name": "Teljes név*",
        "ph_name": "Kovács János",
        "label_tel": "Telefonszám*",
        "ph_tel": "+36 30 123 4567",
        "label_addr": "Szállítási cím*",
        "ph_addr": "Andrássy út 10, 1061 Budapest",
    },
    "416": {
        "key": "f54be41fa29f8167ab947a2030b37430357148cc",
        "label_name": "Imię i nazwisko*",
        "ph_name": "Jan Kowalski",
        "label_tel": "Numer telefonu*",
        "ph_tel": "+48 512 345 678",
        "label_addr": "Adres dostawy*",
        "ph_addr": "ul. Marszałkowska 10, 00-590 Warszawa",
    },
    "420": {
        "key": "d7b3ea3aec557450923b91e88156c4d68abfe979",
        "label_name": "Nume complet*",
        "ph_name": "Ion Popescu",
        "label_tel": "Număr de telefon*",
        "ph_tel": "+40 721 123 456",
        "label_addr": "Adresă de livrare*",
        "ph_addr": "Strada Victoriei 10, București",
    },
    "417": {
        "key": "b319fab58365cf7edef2572c74dbca42a008d9e3",
        "label_name": "Celé meno*",
        "ph_name": "Ján Novák",
        "label_tel": "Telefón*",
        "ph_tel": "+421 912 123 456",
        "label_addr": "Doručovacia adresa*",
        "ph_addr": "Hlavná 10, 811 01 Bratislava",
    },
    "421": {
        "key": "da8589a20f76d8692a9eeac85886253af191585b",
        "label_name": "Polno ime*",
        "ph_name": "Janez Novak",
        "label_tel": "Telefonska številka*",
        "ph_tel": "+386 40 123 456",
        "label_addr": "Naslov dostave*",
        "ph_addr": "Slovenska cesta 10, 1000 Ljubljana",
    },
}

CPA = {
    "418": 19.0,
    "322": 17.0,
    "419": 19.0,
    "416": 15.0,
    "420": 17.0,
    "417": 19.0,
    "421": 19.0,
}


def render_form(offer_id: str, geo: str, slug: str, cta_submit: str) -> str:
    f = FORMS[offer_id]
    ty = f"https://shopbrelon.com/{geo}/{slug}/thank-you.html"
    return f"""      <form class="tm-order-form order-form" action="{ACTION}" method="post">
        <label for="name">{f['label_name']}</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="{f['ph_name']}" required><br>
        <label for="tel">{f['label_tel']}</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="{f['ph_tel']}" required><br>
        <label for="street-address">{f['label_addr']}</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="{f['ph_addr']}" required><br>
        <input name="uid" type="hidden" value="{UID}" />
        <input name="offer" type="hidden" value="{offer_id}" />
        <input name="lp" type="hidden" value="{offer_id}" />
        <input name="thankyoupage" type="hidden" value="{ty}"/>
        <input name="webhook" type="hidden" value="{WEBHOOK}"/>
        <input name="_key" type="hidden" value="{f['key']}" />
{FORM_TRACKING.format(cta_text=cta_submit, tmfp_script=TMFP_SCRIPT, form_script=SCRIPT)}
      </form>"""
