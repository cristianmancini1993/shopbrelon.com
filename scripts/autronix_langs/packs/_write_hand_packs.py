# -*- coding: utf-8 -*-
"""Write native locale pack modules (no translation APIs)."""
from __future__ import annotations

import ast
import re
from pathlib import Path

from autronix_langs._pack_util import faq_block, live_html, ty_pack

ROOT = Path(__file__).resolve().parent

LIVE = {
    "si": ("oseb", "trenutno si ogleduje to prevleko za avto v živo"),
    "cz": ("lidí", "si právě prohlíží tento autopotah v reálném čase"),
    "es": ("personas", "están consultando esta funda para coche en tiempo real"),
    "pt": ("pessoas", "estão a ver esta capa para carro em tempo real"),
    "pl": ("osób", "właśnie ogląda ten pokrowiec na samochód na żywo"),
    "de": ("Personen", "sehen sich diese Autoschutzhülle gerade live an"),
    "sk": ("ľudí", "si práve prezera túto autopotah v reálnom čase"),
    "lv": ("cilvēki", "pašlaik apskatā šo auto pārvalku reāllaikā"),
}

REV = {
    "si": (
        ("Luka Kranjc", " — Ljubljana, preverjen kupec."),
        ("Marko Horvat", " — Maribor, preverjen kupec."),
        ("Ana Novak", " — Celje, preverjen kupec."),
    ),
    "cz": (
        ("Jan Dvořák", " — Praha, ověřený zákazník."),
        ("Petr Novák", " — Brno, ověřený zákazník."),
        ("Marie Svobodová", " — Ostrava, ověřený zákazník."),
    ),
    "es": (
        ("Carlos Ruiz", " — Madrid, cliente verificado."),
        ("Laura Fernández", " — Barcelona, cliente verificado."),
        ("Javier Soto", " — Valencia, cliente verificado."),
    ),
    "pt": (
        ("João Costa", " — Lisboa, cliente verificado."),
        ("Sofia Martins", " — Porto, cliente verificado."),
        ("Rui Almeida", " — Braga, cliente verificado."),
    ),
    "pl": (
        ("Tomasz Wiśniewski", " — Warszawa, zweryfikowany klient."),
        ("Katarzyna Nowak", " — Kraków, zweryfikowany klient."),
        ("Piotr Kowalczyk", " — Wrocław, zweryfikowany klient."),
    ),
    "de": (
        ("Thomas Weber", " — Berlin, verifizierter Kunde."),
        ("Julia Schneider", " — München, verifizierter Kunde."),
        ("Michael Hoffmann", " — Hamburg, verifizierter Kunde."),
    ),
    "sk": (
        ("Ján Horváth", " — Bratislava, overený zákazník."),
        ("Peter Kováč", " — Košice, overený zákazník."),
        ("Zuzana Vargová", " — Žilina, overený zákazník."),
    ),
    "lv": (
        ("Jānis Kalniņš", " — Rīga, verificēts pircējs."),
        ("Elīna Ozola", " — Daugavpils, verificēts pircējs."),
        ("Artūrs Liepiņš", " — Liepāja, verificēts pircējs."),
    ),
}


def _hu_base() -> dict:
    src = (ROOT / "hu.py").read_text(encoding="utf-8")
    m = re.search(r"^LANDING = (\{.*\})\s*^TY", src, re.M | re.S)
    landing = ast.literal_eval(m.group(1))
    for k in list(landing):
        if k.startswith("faq_") or k == "live_html":
            del landing[k]
    m2 = re.search(r"^TY = (\{.*\})\s*$", src, re.M | re.S)
    ty = ast.literal_eval(m2.group(1))
    return landing, ty


def _faq_from_hu() -> list[tuple[str, str]]:
    src = (ROOT / "hu.py").read_text(encoding="utf-8")
    m = re.search(r"^LANDING = (\{.*\})\s*^TY", src, re.M | re.S)
    landing = ast.literal_eval(m.group(1))
    pairs: list[tuple[str, str]] = []
    for i in range(1, 10):
        q = landing[f"faq_q{i}"]
        a = landing[f"faq_a{i}"]
        q = re.sub(r"^<span>|</span>$", "", q)
        a = re.sub(r"^<p>|</p>$", "", a)
        pairs.append((q, a))
    return pairs


def _apply_geo(landing: dict, geo: str) -> None:
    for i, (name, suffix) in enumerate(REV[geo], 1):
        landing[f"rev{i}_name"] = name
        landing[f"rev{i}_loc_suffix"] = suffix


def _write(geo: str, landing: dict, faq: list[tuple[str, str]], ty: dict[str, str]) -> None:
    n_word, phrase = LIVE[geo]
    landing = dict(landing)
    _apply_geo(landing, geo)
    landing["live_html"] = live_html(n_word, phrase)
    landing.update(faq_block(faq))
    body = (
        "# -*- coding: utf-8 -*-\n"
        f"LANDING = {landing!r}\n\n"
        f"TY = {ty!r}\n"
    )
    (ROOT / f"{geo}.py").write_text(body, encoding="utf-8")
    print("wrote", f"{geo}.py", "keys", len(landing))


def main() -> None:
    from autronix_langs.packs.pack_strings import for_geo

    for geo in ("si", "cz", "es", "pt", "pl", "de", "sk", "lv"):
        landing, faq, ty = for_geo(geo)
        _write(geo, landing, faq, ty)


if __name__ == "__main__":
    main()