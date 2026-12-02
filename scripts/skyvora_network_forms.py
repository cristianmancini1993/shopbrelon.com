# -*- coding: utf-8 -*-
"""Unbreakable Offers form credentials per Skyvora offer id."""
UID = "019f60b6-67ee-7a56-b0df-125ed31d74aa"
WEBHOOK = "https://hook.eu2.make.com/r2gfjkw7iuyl4soda33akx2lcmn4kxj6"
ACTION = "https://offers.unbreakable-offers.com/forms/html/"
SCRIPT = "https://offers.unbreakable-offers.com/forms/html/js-v2/"
TMFP_SCRIPT = "https://offers.unbreakable-offers.com/forms/tmfp/"

FORM_TRACKING = """        <input name="tmfp" id="tmfp" type="hidden" value="">
        <div style="margin-top:10px;text-align:center">
          <button name="submit" type="submit">{submit_btn}</button>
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
    "187": {
        "lp": "187",
        "key": "a1d493c4497278fd2c5e2368defd1c64f27228c9",
        "label_name": "Meno a priezvisko:*",
        "ph_name": "Meno a priezvisko:",
        "label_phone": "Telefón (najlepšie mobilný):*",
        "ph_phone": "Telefón (najlepšie mobilný):",
        "label_address": "Úplná adresa:*",
        "ph_address": "Úplná adresa:",
        "submit_btn": "Kúpte Teraz A Plaťte Pri Dobierke!",
    },
    "189": {
        "lp": "189",
        "key": "8cdbfa243055766dfb8bef366d62242e7c969469",
        "label_name": "Jméno A Příjmení:*",
        "ph_name": "Jméno A Příjmení:",
        "label_phone": "Telefon (Nejlépe Mobilní):*",
        "ph_phone": "Telefon (Nejlépe Mobilní):",
        "label_address": "Úplná Adresa:*",
        "ph_address": "Úplná Adresa:",
        "submit_btn": "Kupte Nyní A Plaťte Při Doručení",
    },
    "186": {
        "lp": "186",
        "key": "5eb26c3538be4e37b7213d9683b949d380fffb59",
        "label_name": "Meno a priezvisko:*",
        "ph_name": "Meno a priezvisko:",
        "label_phone": "Telefón (najlepšie mobilný):*",
        "ph_phone": "Telefón (najlepšie mobilný):",
        "label_address": "Úplná adresa:*",
        "ph_address": "Úplná adresa:",
        "submit_btn": "Kúpte Teraz A Plaťte Pri Dobierke!",
    },
    "191": {
        "lp": "191",
        "key": "2795df7fa80b3f7707cadb54ebe5be1e10ff3495",
        "label_name": "Imię i nazwisko:*",
        "ph_name": "Imię i nazwisko:",
        "label_phone": "Telefon (najlepiej komórkowy):*",
        "ph_phone": "Telefon (najlepiej komórkowy):",
        "label_address": "Pełny adres:*",
        "ph_address": "Pełny adres:",
        "submit_btn": "Kup Teraz i Zapłać Przy Odbiorze!",
    },
    "183": {
        "lp": "183",
        "key": "0cd6059a2f512e82b0804975942fb27e6ff5ebd8",
        "label_name": "Nome e apelido:*",
        "ph_name": "Nome e apelido:",
        "label_phone": "Telefone (de preferência telemóvel):*",
        "ph_phone": "Telefone (de preferência telemóvel):",
        "label_address": "Endereço completo:*",
        "ph_address": "Endereço completo:",
        "submit_btn": "¡Compra ahora y paga al recibir el pedido!",
    },
    "185": {
        "lp": "185",
        "key": "574e9ab34f380d977d098971efb5183618a2094c",
        "label_name": "Nume si Prenume:*",
        "ph_name": "Nume si Prenume:",
        "label_phone": "Telefon (de preferință mobil):*",
        "ph_phone": "Telefon (de preferință mobil):",
        "label_address": "Adresa completă:*",
        "ph_address": "Adresa completă:",
        "submit_btn": "Cumpărați Acum Și Plătiți La Livrare!",
    },
    "190": {
        "lp": "190",
        "key": "9e96b99d23628be8afc40c772cd023fbf3ca5e35",
        "label_name": "Meno a priezvisko:*",
        "ph_name": "Meno a priezvisko:",
        "label_phone": "Telefón (najlepšie mobilný):*",
        "ph_phone": "Telefón (najlepšie mobilný):",
        "label_address": "Úplná adresa:*",
        "ph_address": "Úplná adresa:",
        "submit_btn": "Kúpte Teraz A Plaťte Pri Dobierke!",
    },
    "188": {
        "lp": "188",
        "key": "8ee8e2c5e00bcbcecac6ade03b4d2c06afb07194",
        "label_name": "Meno a priezvisko:*",
        "ph_name": "Meno a priezvisko:",
        "label_phone": "Telefón (najlepšie mobilný):*",
        "ph_phone": "Telefón (najlepšie mobilný):",
        "label_address": "Úplná adresa:*",
        "ph_address": "Úplná adresa:",
        "submit_btn": "Kúpte Teraz A Plaťte Pri Dobierke!",
    },
    "184": {
        "lp": "184",
        "key": "de39f1865ebd22530f2ca01d837e48c152bf9b45",
        "label_name": "Nombre y apellido:*",
        "ph_name": "Nombre y apellido:",
        "label_phone": "Teléfono (preferiblemente móvil):*",
        "ph_phone": "Teléfono (preferiblemente móvil):",
        "label_address": "Dirección completa:*",
        "ph_address": "Dirección completa:",
        "submit_btn": "¡Compra ahora y paga al recibir el pedido!",
    },
}

CPA = {
    "183": 18.0,
    "184": 18.0,
    "185": 19.0,
    "186": 19.0,
    "187": 18.0,
    "188": 19.0,
    "189": 19.0,
    "190": 19.0,
    "191": 19.0,
}
