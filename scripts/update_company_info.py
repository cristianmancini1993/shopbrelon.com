#!/usr/bin/env python3
"""Bulk-update company name and address across the site."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

OLD_COMPANY = "GLOBAL INTEGRATED MARKETING COMMUNICATION GROUP HOLDINGS LIMITED"
NEW_COMPANY = "STRADA IV DESTRA"

OLD_ADDRESS_ONE_LINE = (
    "RM 01,15/F, GOLDSLAND BUILDING 22-26, MINDEN AVENUE TSIM SHA TSUI, KL, "
    "Tsim Sha Tsui, Kowloon, Hong Kong"
)
NEW_ADDRESS_ONE_LINE = "Via Lemitone, 13, 81030 Casaluce, Italia"

OLD_ADDRESS_BR = (
    "RM 01,15/F, GOLDSLAND BUILDING 22-26<br>"
    "MINDEN AVENUE TSIM SHA TSUI, KL<br>"
    "Tsim Sha Tsui<br>"
    "Kowloon<br>"
    "Hong Kong"
)
NEW_ADDRESS_BR = (
    "Via Lemitone, 13<br>"
    "81030 Casaluce<br>"
    "Italia"
)

OLD_ADDRESS_BR_TRAILING = (
    "RM 01,15/F, GOLDSLAND BUILDING 22-26<br>\n"
    "      MINDEN AVENUE TSIM SHA TSUI, KL<br>\n"
    "      Tsim Sha Tsui<br>\n"
    "      Kowloon<br>\n"
    "      Hong Kong<br>"
)
NEW_ADDRESS_BR_TRAILING = (
    "Via Lemitone, 13<br>\n"
    "      81030 Casaluce<br>\n"
    "      Italia<br>"
)

OLD_FOOTER_LIS = """          <li>RM 01,15/F, GOLDSLAND BUILDING 22-26</li>
          <li>MINDEN AVENUE TSIM SHA TSUI, KL</li>
          <li>Tsim Sha Tsui</li>
          <li>Kowloon</li>
          <li>Hong Kong</li>"""

NEW_FOOTER_LIS = """          <li>Via Lemitone, 13</li>
          <li>81030 Casaluce</li>
          <li>Italia</li>"""

OLD_FOOTER_LIS_COMPACT = """          <li>RM 01,15/F, GOLDSLAND BUILDING 22-26</li>
          <li>MINDEN AVENUE TSIM SHA TSUI, KL</li>
          <li>Tsim Sha Tsui</li>
          <li>Kowloon</li>
          <li>Hong Kong</li>          <li>"""

NEW_FOOTER_LIS_COMPACT = """          <li>Via Lemitone, 13</li>
          <li>81030 Casaluce</li>
          <li>Italia</li>          <li>"""

OLD_FOOTER_LIS_GEN = """          <li>RM 01,15/F, GOLDSLAND BUILDING 22-26</li>
          <li>MINDEN AVENUE TSIM SHA TSUI, KL</li>
          <li>Tsim Sha Tsui</li>
          <li>Kowloon</li>
          <li>Hong Kong</li>
          <li><a href="mailto:info@shopbrelon.com">info@shopbrelon.com</a></li>"""

NEW_FOOTER_LIS_GEN = """          <li>Via Lemitone, 13</li>
          <li>81030 Casaluce</li>
          <li>Italia</li>
          <li><a href="mailto:info@shopbrelon.com">info@shopbrelon.com</a></li>"""

OLD_FOOTER_TWO_LINE = """          <li>RM 01,15/F, GOLDSLAND BUILDING 22-26, MINDEN AVENUE TSIM SHA TSUI, KL</li>
          <li>Kowloon, Hong Kong</li>"""

NEW_FOOTER_TWO_LINE = """          <li>Via Lemitone, 13</li>
          <li>81030 Casaluce, Italia</li>"""

OLD_JSON_ADDRESS_LINES = """      "RM 01,15/F, GOLDSLAND BUILDING 22-26",
      "MINDEN AVENUE TSIM SHA TSUI, KL",
      "Tsim Sha Tsui",
      "Kowloon",
      "Hong Kong\""""
NEW_JSON_ADDRESS_LINES = """      "Via Lemitone, 13",
      "81030 Casaluce",
      "Italia\""""

OLD_JSON_ADDRESS_LINES_TRAILING_COMMA = """      "RM 01,15/F, GOLDSLAND BUILDING 22-26",
      "MINDEN AVENUE TSIM SHA TSUI, KL",
      "Tsim Sha Tsui",
      "Kowloon",
      "Hong Kong","""
NEW_JSON_ADDRESS_LINES_TRAILING_COMMA = """      "Via Lemitone, 13",
      "81030 Casaluce",
      "Italia","""

OLD_PARTIAL_2LINE = "RM 01,15/F, GOLDSLAND BUILDING 22-26, MINDEN AVENUE TSIM SHA TSUI, KL"
NEW_PARTIAL_2LINE = "Via Lemitone, 13"

OLD_PARTIAL_1LINE = "RM 01,15/F, GOLDSLAND BUILDING 22-26"
NEW_PARTIAL_1LINE = "Via Lemitone, 13"

OLD_STREET_JSON = (
    '"streetAddress": "RM 01,15/F, GOLDSLAND BUILDING 22-26, MINDEN AVENUE TSIM SHA TSUI, KL"'
)
NEW_STREET_JSON = '"streetAddress": "Via Lemitone, 13"'

OLD_LOCALITY_JSON = '"addressLocality": "Tsim Sha Tsui, Kowloon"'
NEW_LOCALITY_JSON = '"addressLocality": "Casaluce"'

OLD_POSTAL_JSON = '"postalCode": ""'
NEW_POSTAL_JSON = '"postalCode": "81030"'

OLD_COUNTRY_JSON = '"addressCountry": "HK"'
NEW_COUNTRY_JSON = '"addressCountry": "IT"'

REPLACEMENTS = [
    (OLD_COMPANY, NEW_COMPANY),
    (OLD_ADDRESS_ONE_LINE, NEW_ADDRESS_ONE_LINE),
    (OLD_ADDRESS_BR, NEW_ADDRESS_BR),
    (OLD_ADDRESS_BR_TRAILING, NEW_ADDRESS_BR_TRAILING),
    (OLD_FOOTER_LIS_GEN, NEW_FOOTER_LIS_GEN),
    (OLD_FOOTER_LIS_COMPACT, NEW_FOOTER_LIS_COMPACT),
    (OLD_FOOTER_LIS, NEW_FOOTER_LIS),
    (OLD_FOOTER_TWO_LINE, NEW_FOOTER_TWO_LINE),
    (OLD_JSON_ADDRESS_LINES, NEW_JSON_ADDRESS_LINES),
    (OLD_JSON_ADDRESS_LINES_TRAILING_COMMA, NEW_JSON_ADDRESS_LINES_TRAILING_COMMA),
    (OLD_PARTIAL_2LINE, NEW_PARTIAL_2LINE),
    (OLD_PARTIAL_1LINE, NEW_PARTIAL_1LINE),
    (OLD_STREET_JSON, NEW_STREET_JSON),
    (OLD_LOCALITY_JSON, NEW_LOCALITY_JSON),
    (OLD_POSTAL_JSON, NEW_POSTAL_JSON),
    (OLD_COUNTRY_JSON, NEW_COUNTRY_JSON),
    (f"<li>{OLD_ADDRESS_ONE_LINE}</li>", f"<li>{NEW_ADDRESS_ONE_LINE}</li>"),
    ("<li>Kowloon, Hong Kong</li>", "<li>81030 Casaluce, Italia</li>"),
    (
        "Via Lemitone, 13<br>\n"
        "MINDEN AVENUE TSIM SHA TSUI, KL<br>\n"
        "Tsim Sha Tsui<br>\n"
        "Kowloon<br>\n"
        "Hong Kong<br>",
        "Via Lemitone, 13<br>\n"
        "81030 Casaluce<br>\n"
        "Italia<br>",
    ),
    (
        "MINDEN AVENUE TSIM SHA TSUI, KL<br>\n"
        "Tsim Sha Tsui<br>\n"
        "Kowloon<br>\n"
        "Hong Kong<br>",
        "81030 Casaluce<br>\n"
        "Italia<br>",
    ),
    ("sediul în Hong Kong,", "sediul în Italia,"),
    (
        "RM 01,15/F, GOLDSLAND BUILDING 22-26, MINDEN AVENUE TSIM SHA TSUI, KL, Tsim Sha Tsui, Kowloon, Hong Kongālija",
        NEW_ADDRESS_ONE_LINE,
    ),
    # About-us address block (indented)
    (
        "RM 01,15/F, GOLDSLAND BUILDING 22-26<br>\n"
        "      MINDEN AVENUE TSIM SHA TSUI, KL<br>\n"
        "      Tsim Sha Tsui<br>\n"
        "      Kowloon<br>\n"
        "      Hong Kong<br>",
        "Via Lemitone, 13<br>\n"
        "      81030 Casaluce<br>\n"
        "      Italia<br>",
    ),
    (
        "RM 01,15/F, GOLDSLAND BUILDING 22-26<br>\n"
        "MINDEN AVENUE TSIM SHA TSUI, KL<br>\n"
        "Tsim Sha Tsui<br>\n"
        "Kowloon<br>\n"
        "Hong Kong<br>",
        "Via Lemitone, 13<br>\n"
        "81030 Casaluce<br>\n"
        "Italia<br>",
    ),
    # Location prose (company HQ, not shipping)
    ("a company based in Hong Kong,", "a company based in Italy,"),
    ("is based in Hong Kong (", "is based in Italy ("),
    ("con sede a Hong Kong", "con sede in Italia"),
    ("sede a Hong Kong,", "sede in Italia,"),
    ("basée à Hong Kong", "basée en Italie"),
    ("sediada em Hong Kong,", "sediada em Itália,"),
    ("sede en Hong Kong", "sede en Italia"),
    ("sediu în Hong Kong,", "sediu în Italia,"),
    ("Sitz in Hong Kong,", "Sitz in Italien,"),
    ("se sídlem v Hong Kongu,", "se sídlem v Itálii,"),
    ("headquarters in Hong Kong,", "headquarters in Italy,"),
    ("sjedište u Hong Kongu,", "sjedište u Italiji,"),
    ("sede em Hong Kong,", "sede em Itália,"),
    ("Hong Kong įsikūrusios", "Italijoje įsikūrusios"),
    ("με έδρα στο Hong Kong,", "με έδρα στην Ιταλία,"),
    ("est basée à RM", "est basée à"),
    ("ha sede a RM", "ha sede in"),
    ("has its headquarters in RM", "has its headquarters at"),
    ("has their seat in RM", "has their seat at"),
    ("sídli v RM", "sídli na adrese"),
    ("ma siedzibę w RM", "ma siedzibę przy"),
    ("are sediul în RM", "are sediul la"),
    ("teme sede em RM", "tem sede em"),
    ("asub RM", "asub aadressil"),
    ("székhelye RM", "székhelye:"),
    ("има sjedište u RM", "ima sjedište na adresi"),
    ("atrodas RM", "atrodas adresē"),
    ("има sedež v RM", "ima sedež na naslovu"),
    ("е със седалище в RM", "е със седалище на адрес"),
    ("sídlí v RM", "sídlí na adrese"),
    ("yra įsikūrusi RM", "yra įsikūrusi adresu"),
    ("hat ihren Sitz in RM", "hat ihren Sitz in"),
    ("έχει έδρα στο RM", "έχει έδρα στη διεύθυνση"),
]

EXTENSIONS = {".html", ".json", ".py", ".md"}


def transform(text: str) -> str:
    for old, new in REPLACEMENTS:
        text = text.replace(old, new)
    return text


def main() -> None:
    changed = 0
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix not in EXTENSIONS:
            continue
        if path.name == "update_company_info.py":
            continue
        original = path.read_text(encoding="utf-8")
        updated = transform(original)
        if updated != original:
            path.write_text(updated, encoding="utf-8", newline="\n")
            changed += 1
            print(f"updated: {path.relative_to(ROOT)}")
    print(f"\nDone. {changed} files updated.")


if __name__ == "__main__":
    main()
