#!/usr/bin/env python3
"""Update legal entity to The Media Scalers LTD and add AI image footer disclaimers."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

NEW_COMPANY = "The Media Scalers LTD"
ADDR_ONE_LINE = "Agiou Andreou, 3, Pallouriotissa, Lefkosia 1040, Cyprus"

FOOTER_ADDR_HTML = """<li>Agiou Andreou, 3, Pallouriotissa</li>
          <li>Lefkosia 1040</li>
          <li>Cyprus</li>"""

ADDR_BR_BLOCK = """Agiou Andreou, 3, Pallouriotissa<br>
      Lefkosia 1040<br>
      Cyprus<br>"""

JSON_ADDR_LINES = """      "Agiou Andreou, 3, Pallouriotissa",
      "Lefkosia 1040",
      "Cyprus\""""

JSON_ADDR_LINES_COMMA = """      "Agiou Andreou, 3, Pallouriotissa",
      "Lefkosia 1040",
      "Cyprus","""

GEO_CODES = frozenset(
    {"en", "it", "es", "fr", "de", "pt", "gr", "bg", "ro", "cz", "pl", "ee", "lv", "lt", "hr", "hu", "si", "sk"}
)

AI_FOOTER: dict[str, str] = {
    "en": (
        "Some images on this site were created or edited with AI and are for illustration only. "
        "They may not accurately reflect the product's appearance, dimensions, colors, features, or performance."
    ),
    "it": (
        "Alcune immagini su questo sito sono state create o modificate con intelligenza artificiale "
        "e sono solo illustrative. Potrebbero non riflettere con precisione l'aspetto, le dimensioni, "
        "i colori, le caratteristiche o le prestazioni del prodotto."
    ),
    "es": (
        "Algunas imágenes de este sitio se generaron o editaron con IA y son solo ilustrativas. "
        "Pueden no reflejar con exactitud el aspecto, las dimensiones, los colores, las características "
        "o el rendimiento del producto."
    ),
    "fr": (
        "Certaines images de ce site ont été créées ou modifiées à l'aide de l'intelligence artificielle "
        "et sont fournies à titre d'illustration uniquement. Elles peuvent ne pas refléter fidèlement "
        "l'apparence, les dimensions, les couleurs, les caractéristiques ou les performances du produit."
    ),
    "de": (
        "Einige Bilder auf dieser Website wurden mit KI erstellt oder bearbeitet und dienen nur der Illustration. "
        "Sie spiegeln möglicherweise nicht genau das Aussehen, die Abmessungen, die Farben, die Eigenschaften "
        "oder die Leistung des Produkts wider."
    ),
    "pt": (
        "Algumas imagens neste site foram geradas ou editadas com IA e são apenas ilustrativas. "
        "Podem não refletir com exatidão o aspeto, as dimensões, as cores, as características ou o desempenho do produto."
    ),
    "gr": (
        "Ορισμένες εικόνες σε αυτόν τον ιστότοπο δημιουργήθηκαν ή τροποποιήθηκαν με AI και είναι μόνο εικονογραφικές. "
        "Ενδέχεται να μην αποτυπώνουν πιστά την εμφάνιση, τις διαστάσεις, τα χρώματα, τα χαρακτηριστικά ή την απόδοση του προϊόντος."
    ),
    "bg": (
        "Някои изображения на този сайт са създадени или редактирани с изкуствен интелект и са само илюстративни. "
        "Може да не отразяват точно външния вид, размерите, цветовете, характеристиките или производителността на продукта."
    ),
    "ro": (
        "Unele imagini de pe acest site au fost generate sau modificate cu ajutorul inteligenței artificiale "
        "și sunt folosite doar în scop ilustrativ. Este posibil să nu redau fidel aspectul real, dimensiunile, "
        "culorile, caracteristicile sau performanța produsului."
    ),
    "cz": (
        "Některé obrázky na tomto webu byly vytvořeny nebo upraveny s pomocí umělé inteligence a slouží pouze k ilustraci. "
        "Nemusí věrně odpovídat skutečnému vzhledu, rozměrům, barvám, vlastnostem ani výkonu produktu."
    ),
    "pl": (
        "Niektóre zdjęcia na tej stronie zostały utworzone lub edytowane przy użyciu AI i służą wyłącznie celom ilustracyjnym. "
        "Mogą nie odzwierciedlać dokładnie wyglądu, wymiarów, kolorów, cech ani wydajności produktu."
    ),
    "ee": (
        "Mõned selle saidi pildid on loodud või muudetud tehisintellekti abil ja on mõeldud ainult illustratsiooniks. "
        "Need ei pruugi täpselt kajastada toote välimust, mõõtmeid, värve, omadusi ega jõudlust."
    ),
    "lv": (
        "Dažas šīs vietnes bildes ir izveidotas vai rediģētas ar AI un ir paredzētas tikai ilustrācijai. "
        "Tās var neatspoguļot precīzi produkta izskatu, izmērus, krāsas, īpašības vai veiktspēju."
    ),
    "lt": (
        "Kai kurios šioje svetainėje esančios nuotraukos sukurtos ar redaguotos naudojant AI ir yra tik iliustracinės. "
        "Jos gali neatitikti tikrojo gaminio išvaizdos, matmenų, spalvų, savybių ar veikimo."
    ),
    "hr": (
        "Neke slike na ovoj stranici stvorene su ili uređene pomoću AI-ja i služe samo kao ilustracija. "
        "Možda ne odražavaju točno izgled, dimenzije, boje, značajke ili performanse proizvoda."
    ),
    "hu": (
        "Az oldalon egyes képeket mesterséges intelligenciával készítettünk vagy szerkesztettünk, és csak illusztrációként szolgálnak. "
        "Előfordulhat, hogy nem tükrözik pontosan a termék megjelenését, méreteit, színeit, jellemzőit vagy teljesítményét."
    ),
    "si": (
        "Nekatere slike na tem spletnem mestu so ustvarjene ali urejene z AI in so le ilustrativne. "
        "Morda ne odražajo natančno videza, dimenzij, barv, lastnosti ali zmogljivosti izdelka."
    ),
    "sk": (
        "Niektoré obrázky na tejto stránke boli vytvorené alebo upravené pomocou AI len na ilustráciu. "
        "Nemusia presne zodpovedať vzhľadu, rozmerom, farbám, vlastnostiam ani výkonu výrobku."
    ),
}

AI_MARKER = re.compile(
    r"ilustrativ|illustration only|nur zur Illustration|solo ilustrativ|titre d'illustration|"
    r"ilienost|ilustracji|ilustrācij|iliustrac|eikονογραφ|scop ilustrativ|slouží pouze k ilustraci",
    re.I,
)

FOOTER_RE = re.compile(r"<footer class=\"site-footer\"[^>]*>.*?</footer>", re.DOTALL | re.I)

ONE_LINE_ADDR = re.compile(r"16192 Coastal Hwy, Lewes, DE 19958-3608, [^<\"\n]+")

MULTI_LINE_ADDR = re.compile(
    r"<li>16192 Coastal Hwy</li>\s*<li>Lewes, DE 19958-3608</li>\s*<li>[^<]+</li>"
)


def geo_from_path(path: Path) -> str:
    rel = path.relative_to(ROOT)
    parts = rel.parts
    if not parts:
        return "en"
    if parts[0] in GEO_CODES:
        return parts[0]
    return "en"


def apply_company(text: str) -> str:
    text = text.replace("BIZZER LLC", NEW_COMPANY)
    text = ONE_LINE_ADDR.sub(ADDR_ONE_LINE, text)
    text = MULTI_LINE_ADDR.sub(FOOTER_ADDR_HTML, text)

    text = text.replace(
        """      "16192 Coastal Hwy",
      "Lewes, DE 19958-3608",
      "Estados Unidos\"""",
        JSON_ADDR_LINES,
    )
    text = text.replace(
        """      "16192 Coastal Hwy",
      "Lewes, DE 19958-3608",
      "Estados Unidos",""",
        JSON_ADDR_LINES_COMMA,
    )
    text = text.replace("16192 Coastal Hwy<br>", "Agiou Andreou, 3, Pallouriotissa<br>")
    text = text.replace("Lewes, DE 19958-3608<br>", "Lefkosia 1040<br>")
    text = text.replace("<li>16192 Coastal Hwy</li>", "<li>Agiou Andreou, 3, Pallouriotissa</li>")
    text = text.replace("<li>Lewes, DE 19958-3608</li>", "<li>Lefkosia 1040</li>")
    text = text.replace('"streetAddress": "16192 Coastal Hwy"', '"streetAddress": "Agiou Andreou, 3, Pallouriotissa"')
    text = text.replace('"addressLocality": "Lewes"', '"addressLocality": "Lefkosia"')
    text = text.replace('"addressRegion": "DE"', '"addressRegion": ""')
    text = text.replace('"postalCode": "19958-3608"', '"postalCode": "1040"')
    text = text.replace('"addressCountry": "US"', '"addressCountry": "CY"')

    for old, new in (
        ("based in Estados Unidos", "based in Cyprus"),
        ("is based in Estados Unidos (", "is based in Cyprus ("),
        ("con sede en Estados Unidos", "con sede en Chipre"),
        ("s sedežem v Estados Unidos", "s sedežem na Cypre"),
        ("so sídlom v Estados Unidos", "so sídlom na Cypre"),
        ("se sídlem v Estados Unidos", "se sídlem na Kypru"),
        ("sídli v Estados Unidos", "sídli na Kypru"),
        ("sediem v Estados Unidos", "sediem na Cypre"),
        ("sídli v Estados Unidos", "sídli na Kypru"),
        ("sídli v 16192", f"sídli na adrese Agiou Andreou, 3, Pallouriotissa"),
        ("ha sede in 16192", "ha sede in Agiou Andreou, 3, Pallouriotissa"),
        ("is based in 16192", "is based at Agiou Andreou, 3, Pallouriotissa"),
        ("Estados Unidos<br>", "Cyprus<br>"),
        ("Estados Unidos —", "Cyprus —"),
        ("Estados Unidos</p>", "Cyprus</p>"),
        ("headquarters in Estados Unidos", "headquarters in Cyprus"),
        ("Hauptsitz in Estados Unidos", "Hauptsitz auf Zypern"),
        ("sede en Estados Unidos", "sede en Chipre"),
        ("sede in Estados Unidos", "sede a Cipro"),
        ("sediada em Estados Unidos", "sediada em Chipre"),
        ("basée en Estados Unidos", "basée à Chypre"),
        ("siège social en Estados Unidos", "siège social à Chypre"),
        ("con sede in Estados Unidos", "con sede a Cipro"),
        ("sediul în Estados Unidos", "sediu în Cipru"),
        ("sídli en Estados Unidos", "sídli na Cypre"),
        ("w Estados Unidos", "na Cyprze"),
        ("în Estados Unidos", "în Cipru"),
        ("sedež v Estados Unidos", "sedež na Cypru"),
        ("sjedište u Estados Unidos", "sjedište na Cipru"),
        ("sediem v Estados Unidos", "sediem na Cypre"),
        ("ústredie v Estados Unidos", "ústredie na Cypre"),
        ("centrála v Estados Unidos", "centrála na Kypru"),
        ("centraală v Estados Unidos", "sediu în Cipru"),
        ("galvenā mītne Estados Unidos", "galvenā mītne Kiprā"),
        ("Estados Unidos įsikūrusios", "Kipre įsikūrusios"),
        ("Estados Unidos ettevõte", "Küprose asuv ettevõte"),
        ("uzņēmums Estados Unidos", "uzņēmums Kiprā"),
        ("cég — egy Estados Unidos", "cég — egy ciprusi"),
        ("székhellyel rendelkező", "ciprusi székhellyel rendelkező"),
        ("basée en Estados Unidos", "basée à Chypre"),
        ("έδρα σε Estados Unidos", "έδρα στην Κύπρο"),
        ("συσ sediul în Estados Unidos", "με έδρα στην Κύπρο"),
        ("седалище в Estados Unidos", "седалище на Кипър"),
        ("tvrtke iz Estados Unidos", "tvrtke s poslovnim sjedištem na Cipru"),
        ("Sitz in Estados Unidos", "Sitz in Zypern"),
        ("sídli v Estados Unidos", "sídli na Kypru"),
        ("a company based in Estados Unidos", "a company based in Cyprus"),
    ):
        text = text.replace(old, new)

    # Residual one-line street if any script left Lewes fragments
    text = text.replace("16192 Coastal Hwy", "Agiou Andreou, 3, Pallouriotissa")
    text = text.replace("Lewes, DE 19958-3608", "Lefkosia 1040, Cyprus")

    return text


def inject_ai_footer(html: str, geo: str) -> str:
    if "site-footer" not in html:
        return html
    if AI_MARKER.search(html[html.rfind("<footer"):]):
        return html

    ai = AI_FOOTER.get(geo, AI_FOOTER["en"])
    blurb = f'<p class="site-footer__blurb">{ai}</p>'

    def patch_footer(match: re.Match[str]) -> str:
        block = match.group(0)
        if AI_MARKER.search(block):
            return block
        if "site-footer__blurb" in block:
            # After last footer blurb in first column
            idx = block.rfind("</p>")
            if idx == -1:
                return block
            return block[: idx + 4] + "\n        " + blurb + block[idx + 4 :]
        # After logo in first grid column
        m = re.search(r"(</a>\s*)", block)
        if not m:
            return block
        pos = m.end()
        return block[:pos] + "\n        " + blurb + block[pos:]

    return FOOTER_RE.sub(patch_footer, html)


def process_file(path: Path) -> bool:
    original = path.read_text(encoding="utf-8")
    updated = apply_company(original)
    updated = inject_ai_footer(updated, geo_from_path(path))
    if updated != original:
        path.write_text(updated, encoding="utf-8")
        return True
    return False


def main() -> None:
    changed = 0
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if path.suffix not in {".html", ".json", ".py", ".md"}:
            continue
        if path.name == "apply_media_scalers_company.py":
            continue
        if ".backup" in path.parts or path.name == ".DS_Store":
            continue
        if process_file(path):
            changed += 1
            print(f"updated: {path.relative_to(ROOT)}")
    print(f"\nDone. {changed} files updated.")


if __name__ == "__main__":
    main()