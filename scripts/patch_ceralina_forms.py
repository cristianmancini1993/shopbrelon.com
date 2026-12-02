#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Replace Ceralina GEO order forms with Adrice snippets from network."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# offer_id -> landing path (relative to ROOT)
LANDINGS: dict[str, str] = {
    "4095": "lv/ceralina-4095/landing.html",
    "3178": "lt/ceralina-3178/landing.html",
    "3177": "de/ceralina-3177/landing.html",
    "3176": "es/ceralina-3176/landing.html",
    "1876": "hr/ceralina-1876/landing.html",
    "1875": "si/ceralina-1875/landing.html",
    "1874": "sk/ceralina-1874/landing.html",
    "1873": "cz/ceralina-1873/landing.html",
    "1476": "pt/ceralina-1476/landing.html",
    "1387": "ro/ceralina-1387/landing.html",
    "1386": "pl/ceralina-1386/landing.html",
    "1382": "hu/ceralina-1382/landing.html",
}

FORMS: dict[str, str] = {
    "4095": r"""      <form class="tm-order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">Vārds Uzvārds*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="Vārds Uzvārds" required><br>
        <label for="street-address">Adrese*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Adrese" required><br>
        <label for="tel">Tālrunis*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Tālrunis" required><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="4095" />
        <input name="lp" type="hidden" value="4135" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/lv/ceralina-4095/thank-you.html"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="d4cbfde7e7c09d5be530621cb551792a38e3dce4" />
        <div style="margin-top: 10px; text-align: center">
            <button name="submit" type="submit" class="cta-btn">Pasūtiet tagad</button>
        </div>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "3178": r"""      <form class="tm-order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">Vardas Pavardė*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="Vardas Pavardė" required><br>
        <label for="street-address">Adresas*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Adresas" required><br>
        <label for="tel">Telefonas*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Telefonas" required><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="3178" />
        <input name="lp" type="hidden" value="3212" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/lt/ceralina-3178/thank-you.html"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="faf9d2da116ca8d65c1a34a5078e4e89d6fd690e" />
        <div style="margin-top: 10px; text-align: center">
            <button name="submit" type="submit" class="cta-btn">Užsisakykite dabar</button>
        </div>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "3177": r"""      <form class="tm-order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">Vorname Nachname*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="Vorname Nachname" required><br>
        <label for="street-address">Anschrift*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Anschrift" required><br>
        <label for="tel">Telefon*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Telefon" required><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="3177" />
        <input name="lp" type="hidden" value="3211" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/de/ceralina-3177/thank-you.html"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="69ceb6d4cc523b832f70038d95b7bfb268c87da8" />
        <div style="margin-top: 10px; text-align: center">
            <button name="submit" type="submit" class="cta-btn">Jetzt bestellen</button>
        </div>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "3176": r"""      <form class="tm-order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">Nombre Apellido*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="Nombre Apellido" required><br>
        <label for="street-address">Dirección*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Dirección" required><br>
        <label for="tel">Teléfono*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Teléfono" required><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="3176" />
        <input name="lp" type="hidden" value="3210" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/es/ceralina-3176/thank-you.html"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="9d80bdd377a3af59acd1eb99ae42fac69abc6b51" />
        <div style="margin-top: 10px; text-align: center">
            <button name="submit" type="submit" class="cta-btn">Haz tu pedido</button>
        </div>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "1876": r"""      <form class="tm-order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">Ime i prezime*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="Ime i prezime" required><br>
        <label for="tel">Telefonski broj*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Telefonski broj" required><br>
        <label for="street-address">Puna adresa</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Puna adresa" ><br>
        <label for="address-level2">Grad</label>
        <input id="address-level2" type="text" name="address-level2" autocomplete="address-level2" placeholder="Grad" ><br>
        <label for="postal-code">Poštanski broj</label>
        <input id="postal-code" type="text" name="postal-code" autocomplete="postal-code" placeholder="Poštanski broj" ><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="1876" />
        <input name="lp" type="hidden" value="1896" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/hr/ceralina-1876/thank-you.html"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="14d400d7bc2de6ece39a829ee5728f5412d6c830" />
        <div style="margin-top: 10px; text-align: center">
            <button name="submit" type="submit" class="cta-btn">Kupi sada</button>
        </div>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "1875": r"""      <form class="tm-order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">Ime in priimek*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="Ime in priimek" required><br>
        <label for="tel">Telefonska številka*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Telefonska številka" required><br>
        <label for="street-address">Celoten naslov*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Celoten naslov" required><br>
        <label for="address-level2">Mesto</label>
        <input id="address-level2" type="text" name="address-level2" autocomplete="address-level2" placeholder="Mesto" ><br>
        <label for="postal-code">Poštna številka</label>
        <input id="postal-code" type="text" name="postal-code" autocomplete="postal-code" placeholder="Poštna številka" ><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="1875" />
        <input name="lp" type="hidden" value="1895" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/si/ceralina-1875/thank-you.html"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="0b7242b770ae0fc2c41fe4adf63f235573e21eab" />
        <div style="margin-top: 10px; text-align: center">
            <button name="submit" type="submit" class="cta-btn">Kupite Zdaj</button>
        </div>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "1874": r"""      <form class="tm-order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">Meno a priezvisko*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="Meno a priezvisko" required><br>
        <label for="tel">Telefónne číslo*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Telefónne číslo" required><br>
        <label for="street-address">Celá adresa*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Celá adresa" required><br>
        <label for="address-level2">Mesto</label>
        <input id="address-level2" type="text" name="address-level2" autocomplete="address-level2" placeholder="Mesto" ><br>
        <label for="postal-code">PSČ</label>
        <input id="postal-code" type="text" name="postal-code" autocomplete="postal-code" placeholder="PSČ" ><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="1874" />
        <input name="lp" type="hidden" value="1894" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/sk/ceralina-1874/thank-you.html"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="9b94fbcf57cfb5fdcb347a5b427ffde75ebf4445" />
        <div style="margin-top: 10px; text-align: center">
            <button name="submit" type="submit" class="cta-btn">Kúpte teraz</button>
        </div>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "1873": r"""      <form class="tm-order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">Jméno a příjmení*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="Jméno a příjmení" required><br>
        <label for="tel">Telefonní číslo*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Telefonní číslo" required><br>
        <label for="street-address">Celá adresa*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Celá adresa" required><br>
        <label for="address-level2">Město</label>
        <input id="address-level2" type="text" name="address-level2" autocomplete="address-level2" placeholder="Město" ><br>
        <label for="postal-code">PSČ</label>
        <input id="postal-code" type="text" name="postal-code" autocomplete="postal-code" placeholder="PSČ" ><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="1873" />
        <input name="lp" type="hidden" value="1893" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/cz/ceralina-1873/thank-you.html"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="660c843a93f8359fd93141b1028ad7304eada45b" />
        <div style="margin-top: 10px; text-align: center">
            <button name="submit" type="submit" class="cta-btn">Koupit nyní:</button>
        </div>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "1476": r"""      <form class="tm-order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">Nome e sobrenome*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="Nome e sobrenome" required><br>
        <label for="tel">Telefone*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Telefone" required><br>
        <label for="street-address">Endereço*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Endereço" required><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="1476" />
        <input name="lp" type="hidden" value="1496" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/pt/ceralina-1476/thank-you.html"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="82b9c6c61cca643cc0c6752551c53bfb28d1fcc6" />
        <div style="margin-top: 10px; text-align: center">
            <button name="submit" type="submit" class="cta-btn">Enviar o pedido</button>
        </div>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "1387": r"""      <form class="tm-order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">Nume și prenume complet:*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="Nume și prenume complet:" required><br>
        <label for="tel">Număr de telefon*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Număr de telefon" required><br>
        <label for="street-address">Adresa completa*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Adresa completa" required><br>
        <label for="address-level2">Oraș</label>
        <input id="address-level2" type="text" name="address-level2" autocomplete="address-level2" placeholder="Oraș" ><br>
        <label for="postal-code">Cod poștal</label>
        <input id="postal-code" type="text" name="postal-code" autocomplete="postal-code" placeholder="Cod poștal" ><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="1387" />
        <input name="lp" type="hidden" value="1406" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/ro/ceralina-1387/thank-you.html"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="fadc87bb4635acdaa36735fc5cb5caa6be79e0d3" />
        <div style="margin-top: 10px; text-align: center">
            <button name="submit" type="submit" class="cta-btn">Cumpără acum:</button>
        </div>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "1386": r"""      <form class="tm-order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">Imię i nazwisko*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="Imię i nazwisko" required><br>
        <label for="tel">Numer telefonu*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="Numer telefonu" required><br>
        <label for="street-address">Podaj adres*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="Podaj adres" required><br>
        <label for="address-level2">Miasto</label>
        <input id="address-level2" type="text" name="address-level2" autocomplete="address-level2" placeholder="Miasto" ><br>
        <label for="postal-code">Kod pocztowy</label>
        <input id="postal-code" type="text" name="postal-code" autocomplete="postal-code" placeholder="Kod pocztowy" ><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="1386" />
        <input name="lp" type="hidden" value="1405" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/pl/ceralina-1386/thank-you.html"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="26b745a752498f1eb8f1b87c639715722633f150" />
        <div style="margin-top: 10px; text-align: center">
            <button name="submit" type="submit" class="cta-btn">Kup Teraz</button>
        </div>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
    "1382": r"""      <form class="tm-order-form" action="https://offers.adricenetwork.com/forms/html/" method="post">
        <label for="name">Név és vezetéknév*</label>
        <input id="name" type="text" name="name" autocomplete="name" placeholder="Név és vezetéknév" required><br>
        <label for="tel">telefonszám*</label>
        <input id="tel" type="tel" name="tel" autocomplete="tel" placeholder="telefonszám" required><br>
        <label for="street-address">cím teljes*</label>
        <input id="street-address" type="text" name="street-address" autocomplete="street-address" placeholder="cím teljes" required><br>
        <label for="address-level2">Város*</label>
        <input id="address-level2" type="text" name="address-level2" autocomplete="address-level2" placeholder="Város" required><br>
        <label for="postal-code">Irányítószám</label>
        <input id="postal-code" type="text" name="postal-code" autocomplete="postal-code" placeholder="Irányítószám" ><br>
        <input name="uid" type="hidden" value="019e5073-c6e8-761d-ba43-d95167a20c29" />
        <input name="offer" type="hidden" value="1382" />
        <input name="lp" type="hidden" value="1408" />
        <input name="thankyoupage" type="hidden" value="https://shopbrelon.com/hu/ceralina-1382/thank-you.html"/>
        <input name="webhook" type="hidden" value="https://hook.eu2.make.com/7iwvpwly7fn6aus1r8p3y7gmzipir85e"/>
        <input name="_key" type="hidden" value="aab11b604b11f9a63326ef720a343faf8379f1d0" />
        <div style="margin-top: 10px; text-align: center">
            <button name="submit" type="submit" class="cta-btn">Rendeljen most</button>
        </div>
        <script src="https://offers.adricenetwork.com/forms/html/js-v2/" async></script>
      </form>""",
}

FORM_RE = re.compile(
    r'<form class="tm-order-form[^"]*"[^>]*>.*?</form>',
    re.DOTALL,
)


def patch_one(offer_id: str, rel_path: str) -> None:
    path = ROOT / rel_path
    html = path.read_text(encoding="utf-8")
    new_form = FORMS[offer_id]
    html, n = FORM_RE.subn(new_form, html, count=1)
    if n != 1:
        raise RuntimeError(f"Form not replaced in {rel_path} (matches={n})")
    path.write_text(html, encoding="utf-8")
    print("patched", rel_path)


def main() -> None:
    for oid, rel in LANDINGS.items():
        patch_one(oid, rel)


if __name__ == "__main__":
    main()
