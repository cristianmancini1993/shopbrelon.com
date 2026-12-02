#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Replace Zerovex campaign order forms with Adrice network HTML."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

FORMS: dict[str, str] = {
    "es/zerovex-4388": """      <form class="tm-order-form order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">Nombre Apellidos*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="Nombre Apellidos" required><br>
        <label for="street-address">Dirección*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Dirección" required><br>
        <label for="tel">Teléfono*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Teléfono" required><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="4388" />
        <input name="lp" type="hidden" value="4428" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/es/zerovex-4388/thank-you.html?offer_id=4388"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="1b7f359cc375df09252d1fe5596b34991237f0db" />
        <div style="margin-top: 10px; text-align: center">
          <button name="submit" type="submit">Haz tu pedido</button>
        </div>
        <p class="form-note">🔒 Sin adelanto · Sin tarjeta · Pagas solo a la entrega</p>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "pt/zerovex-4389": """      <form class="tm-order-form order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">Nome Sobrenome*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="Nome Sobrenome" required><br>
        <label for="street-address">Endereço*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Endereço" required><br>
        <label for="tel">Telefone*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Telefone" required><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="4389" />
        <input name="lp" type="hidden" value="4429" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/pt/zerovex-4389/thank-you.html?offer_id=4389"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="35618d2ca52bb115ae3caca00325ca95d4058174" />
        <div style="margin-top: 10px; text-align: center">
          <button name="submit" type="submit">Encomendar agora</button>
        </div>
        <p class="form-note">🔒 Sem adiantamento · Sem cartão · Paga só na entrega</p>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "de/zerovex-4390": """      <form class="tm-order-form order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">Vorname Nachname*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="Vorname Nachname" required><br>
        <label for="street-address">Adresse*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Adresse" required><br>
        <label for="tel">Telefon*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Telefon" required><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="4390" />
        <input name="lp" type="hidden" value="4430" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/de/zerovex-4390/thank-you.html?offer_id=4390"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="5b8f8c436bf84855fedf2fb25c8f9a21f471c2ce" />
        <div style="margin-top: 10px; text-align: center">
          <button name="submit" type="submit">Jetzt bestellen</button>
        </div>
        <p class="form-note">🔒 Keine Vorauszahlung · Keine Karte · Zahlung bei Lieferung</p>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "pl/zerovex-4391": """      <form class="tm-order-form order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">Imię Nazwisko*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="Imię Nazwisko" required><br>
        <label for="street-address">Adres*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Adres" required><br>
        <label for="tel">Telefon*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Telefon" required><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="4391" />
        <input name="lp" type="hidden" value="4431" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/pl/zerovex-4391/thank-you.html?offer_id=4391"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="3a895d701cee7f7b5819149c04a194355ea5b80e" />
        <div style="margin-top: 10px; text-align: center">
          <button name="submit" type="submit">Zamów teraz</button>
        </div>
        <p class="form-note">🔒 Bez zaliczki · Bez karty · Płacisz przy odbiorze</p>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "hu/zerovex-4392": """      <form class="tm-order-form order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">Keresztnév Vezetéknév*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="Keresztnév Vezetéknév" required><br>
        <label for="street-address">Cím*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Cím" required><br>
        <label for="tel">Telefon*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Telefon" required><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="4392" />
        <input name="lp" type="hidden" value="4432" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/hu/zerovex-4392/thank-you.html?offer_id=4392"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="6cf16eac186230328ecfc35bb70fcbd86ee45a48" />
        <div style="margin-top: 10px; text-align: center">
          <button name="submit" type="submit">Rendeljen most</button>
        </div>
        <p class="form-note">🔒 Nincs előleg · Nincs kártya · Fizetés átvételkor</p>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "sk/zerovex-4393": """      <form class="tm-order-form order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">Meno Priezvisko*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="Meno Priezvisko" required><br>
        <label for="street-address">Adresa*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Adresa" required><br>
        <label for="tel">Telefón*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Telefón" required><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="4393" />
        <input name="lp" type="hidden" value="4433" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/sk/zerovex-4393/thank-you.html?offer_id=4393"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="866eb1e23e818c8ec08dfb74351e47f459d637ab" />
        <div style="margin-top: 10px; text-align: center">
          <button name="submit" type="submit">Objednajte si teraz</button>
        </div>
        <p class="form-note">🔒 Bez zálohy · Bez karty · Platíte pri doručení</p>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "cz/zerovex-4394": """      <form class="tm-order-form order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">Jméno Příjmení*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="Jméno Příjmení" required><br>
        <label for="street-address">Adresa*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Adresa" required><br>
        <label for="tel">Telefon*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Telefon" required><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="4394" />
        <input name="lp" type="hidden" value="4434" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/cz/zerovex-4394/thank-you.html?offer_id=4394"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="6f01759be47af3bdaa685906f4159b0e9f0d63ef" />
        <div style="margin-top: 10px; text-align: center">
          <button name="submit" type="submit">Objednat nyní</button>
        </div>
        <p class="form-note">🔒 Bez zálohy · Bez karty · Platíte při doručení</p>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "lv/zerovex-4395": """      <form class="tm-order-form order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">Vārds Uzvārds*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="Vārds Uzvārds" required><br>
        <label for="street-address">Adrese*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Adrese" required><br>
        <label for="tel">Tālrunis*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Tālrunis" required><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="4395" />
        <input name="lp" type="hidden" value="4435" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/lv/zerovex-4395/thank-you.html?offer_id=4395"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="42dd9b8a548c438e9560e921f1220a17879093d7" />
        <div style="margin-top: 10px; text-align: center">
          <button name="submit" type="submit">Pasūtiet tagad</button>
        </div>
        <p class="form-note">🔒 Bez avansa · Bez kartes · Maksājat piegādes brīdī</p>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
}

FORM_RE = re.compile(
    r"<form class=\"cod-form order-form\"[^>]*>.*?</form>",
    re.DOTALL,
)


def patch(path_key: str) -> None:
    landing = ROOT / path_key / "landing.html"
    html = landing.read_text(encoding="utf-8")
    html = html.replace('<script src="/assets/js/form-handler.js" defer></script>\n', "")
    html, n = FORM_RE.subn(FORMS[path_key], html, count=1)
    if n != 1:
        raise RuntimeError(f"Form not replaced in {path_key} (matches={n})")
    if "tm-order-form" not in html:
        raise RuntimeError(f"Adrice form missing in {path_key}")
    landing.write_text(html, encoding="utf-8")


def main() -> None:
    for key in FORMS:
        patch(key)
        print("patched", key)


if __name__ == "__main__":
    main()
