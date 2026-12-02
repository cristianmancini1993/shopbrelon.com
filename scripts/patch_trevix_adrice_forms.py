#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Replace Trevix campaign forms with Adrice network HTML forms."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

FORMS: dict[str, str] = {
    "de/trevix-33": """      <form class="tm-order-form order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">Vorname und Nachname*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="Vorname und Nachname" required><br>
        <label for="tel">Telefonnummer (für den Kurier)*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Telefonnummer (für den Kurier)" required><br>
        <label for="street-address">Addresse*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Addresse" required><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="33" />
        <input name="lp" type="hidden" value="41" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/de/trevix-33/thank-you.html?offer_id=33"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="a66d96a5a463e9ada3320c270524ce0ffe42b3a8" />
        <div style="margin-top: 10px; text-align: center">
          <button name="submit" type="submit">Bestellung Absenden</button>
        </div>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "lt/trevix-752": """      <form class="tm-order-form order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">Vardas ir pavardė:*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="Vardas ir pavardė:" required><br>
        <label for="tel">Telefonas:*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Telefonas:" required><br>
        <label for="street-address">Adresas:*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Adresas:" required><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="752" />
        <input name="lp" type="hidden" value="766" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/lt/trevix-752/thank-you.html?offer_id=752"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="0a5c3452b8273e56ed4c579a12168253ae3cbddd" />
        <div style="margin-top: 10px; text-align: center">
          <button name="submit" type="submit">Pateikite užsakymą</button>
        </div>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "es/trevix-1013": """      <form class="tm-order-form order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">Nombre completo*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="Nombre completo" required><br>
        <label for="tel">Número de teléfono*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Número de teléfono" required><br>
        <label for="street-address">Dirección*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Dirección" required><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="1013" />
        <input name="lp" type="hidden" value="1032" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/es/trevix-1013/thank-you.html?offer_id=1013"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="ef41278abf7f89ac05d1e241385268b926557706" />
        <div style="margin-top: 10px; text-align: center">
          <button name="submit" type="submit">Envía tu pedido</button>
        </div>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "pt/trevix-1014": """      <form class="tm-order-form order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">Nome e sobrenome*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="Nome e sobrenome" required><br>
        <label for="tel">Telefone*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Telefone" required><br>
        <label for="street-address">Endereço*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Endereço" required><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="1014" />
        <input name="lp" type="hidden" value="1033" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/pt/trevix-1014/thank-you.html?offer_id=1014"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="a24789af1eceba1f9bb01dd81098f7ded47fdd71" />
        <div style="margin-top: 10px; text-align: center">
          <button name="submit" type="submit">Enviar o pedido</button>
        </div>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "pl/trevix-1797": """      <form class="tm-order-form order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">Imię Nazwisko*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="Imię Nazwisko" required><br>
        <label for="tel">Telefon*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Telefon" required><br>
        <label for="street-address">Adres*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Adres" required><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="1797" />
        <input name="lp" type="hidden" value="1817" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/pl/trevix-1797/thank-you.html?offer_id=1797"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="53d9cb0f035d34fe765af50e8f1124f199f54477" />
        <div style="margin-top: 10px; text-align: center">
          <button name="submit" type="submit">zamów teraz</button>
        </div>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "cz/trevix-1945": """      <form class="tm-order-form order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">Jméno Příjmení*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="Jméno Příjmení" required><br>
        <label for="street-address">Adresa*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Adresa" required><br>
        <label for="tel">Telefon*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Telefon" required><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="1945" />
        <input name="lp" type="hidden" value="1965" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/cz/trevix-1945/thank-you.html?offer_id=1945"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="828039861eb5dddc9b72eea89a45b5d046fc14e3" />
        <div style="margin-top: 10px; text-align: center">
          <button name="submit" type="submit">Objednat nyní</button>
        </div>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "ro/trevix-3225": """      <form class="tm-order-form order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">nume și prenume*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="nume și prenume" required><br>
        <label for="tel">Telefon*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Telefon" required><br>
        <label for="street-address">Adresa*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Adresa" required><br>
        <label for="postal-code">Cod poștal*</label>
        <input id="postal-code" type="text" name="postal-code" autocomplete="postal-code" placeholder="Cod poștal" required><br>
        <label for="address-level2">localitate</label>
        <input id="address-level2" type="text" name="address-level2" autocomplete="address-level2" placeholder="localitate" ><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="3225" />
        <input name="lp" type="hidden" value="3259" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/ro/trevix-3225/thank-you.html?offer_id=3225"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="598763ff42fdaf7805ea5c7d30ba5a159ee0c053" />
        <div style="margin-top: 10px; text-align: center">
          <button name="submit" type="submit"> plată la livrare</button>
        </div>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "sk/trevix-3228": """      <form class="tm-order-form order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">nume și prenume*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="nume și prenume" required><br>
        <label for="tel">Telefon*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Telefon" required><br>
        <label for="street-address">Adresa*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Adresa" required><br>
        <label for="postal-code">Cod poștal*</label>
        <input id="postal-code" type="text" name="postal-code" autocomplete="postal-code" placeholder="Cod poștal" required><br>
        <label for="address-level2">localitate</label>
        <input id="address-level2" type="text" name="address-level2" autocomplete="address-level2" placeholder="localitate" ><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="3228" />
        <input name="lp" type="hidden" value="3262" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/sk/trevix-3228/thank-you.html?offer_id=3228"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="a143c133d46c8c2387755da99eb99d2edb99daf8" />
        <div style="margin-top: 10px; text-align: center">
          <button name="submit" type="submit"> plată la livrare</button>
        </div>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "si/trevix-3229": """      <form class="tm-order-form order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">nume și prenume*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="nume și prenume" required><br>
        <label for="tel">Telefon*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Telefon" required><br>
        <label for="street-address">Adresa*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Adresa" required><br>
        <label for="postal-code">Cod poștal*</label>
        <input id="postal-code" type="text" name="postal-code" autocomplete="postal-code" placeholder="Cod poștal" required><br>
        <label for="address-level2">localitate</label>
        <input id="address-level2" type="text" name="address-level2" autocomplete="address-level2" placeholder="localitate" ><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="3229" />
        <input name="lp" type="hidden" value="3263" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/si/trevix-3229/thank-you.html?offer_id=3229"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="8a2629c91e61d3e61b3f40de03c884215c5b4901" />
        <div style="margin-top: 10px; text-align: center">
          <button name="submit" type="submit"> plată la livrare</button>
        </div>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "hr/trevix-3230": """      <form class="tm-order-form order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">ime i prezime*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="ime i prezime" required><br>
        <label for="tel">mobitel*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="mobitel" required><br>
        <label for="street-address">adresa*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="adresa" required><br>
        <label for="postal-code">poštanski broj*</label>
        <input id="postal-code" type="text" name="postal-code" autocomplete="postal-code" placeholder="poštanski broj" required><br>
        <label for="address-level2">grad</label>
        <input id="address-level2" type="text" name="address-level2" autocomplete="address-level2" placeholder="grad" ><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="3230" />
        <input name="lp" type="hidden" value="3264" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/hr/trevix-3230/thank-you.html?offer_id=3230"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="d464fa9ef6e09951d74b4e69cf18f664698d318d" />
        <div style="margin-top: 10px; text-align: center">
          <button name="submit" type="submit">plaćanje prilikom dostave</button>
        </div>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "hu/trevix-3232": """      <form class="tm-order-form order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">nume și prenume*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="nume și prenume" required><br>
        <label for="tel">Telefon*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Telefon" required><br>
        <label for="street-address">Adresa*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Adresa" required><br>
        <label for="postal-code">Cod poștal*</label>
        <input id="postal-code" type="text" name="postal-code" autocomplete="postal-code" placeholder="Cod poștal" required><br>
        <label for="address-level2">localitate</label>
        <input id="address-level2" type="text" name="address-level2" autocomplete="address-level2" placeholder="localitate" ><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="3232" />
        <input name="lp" type="hidden" value="3266" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/hu/trevix-3232/thank-you.html?offer_id=3232"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="3fee3c225b68de710fe6f4383508264049b457dd" />
        <div style="margin-top: 10px; text-align: center">
          <button name="submit" type="submit"> plată la livrare</button>
        </div>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "lv/trevix-3518": """      <form class="tm-order-form order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">Vārds Uzvārds*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="Vārds Uzvārds" required><br>
        <label for="street-address">Adrese*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Adrese" required><br>
        <label for="tel">Tālrunis*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Tālrunis" required><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="3518" />
        <input name="lp" type="hidden" value="3555" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/lv/trevix-3518/thank-you.html?offer_id=3518"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="4d6c4d260f9a2ccb20ff05f87412a85017b37a19" />
        <div style="margin-top: 10px; text-align: center">
          <button name="submit" type="submit">Pasūtiet tagad</button>
        </div>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
}

FORM_RE = re.compile(r"<form\b[^>]*>.*?</form>", re.DOTALL | re.IGNORECASE)


def main() -> None:
    for rel, new_form in FORMS.items():
        path = ROOT / rel / "landing.html"
        html = path.read_text(encoding="utf-8")
        note_match = re.search(r"(<p class=\"form-note\">.*?</p>)", html)
        note = note_match.group(1) if note_match else ""
        if not note:
            note = '<p class="form-note">🔒</p>'
        new_block = new_form + "\n" + note
        if not FORM_RE.search(html):
            raise SystemExit(f"No form in {path}")
        html = FORM_RE.sub(new_block, html, count=1)
        html = re.sub(
            r'\n<script src="/assets/js/form-handler\.js" defer></script>',
            "",
            html,
        )
        html = html.replace(
            "FORM_ENDPOINT: 'https://hook.eu2.make.com/5jm1wr067prhbwd892h9foji65o67us5'",
            "FORM_ENDPOINT: ''",
        )
        path.write_text(html, encoding="utf-8")
        print("patched", rel)


if __name__ == "__main__":
    main()
