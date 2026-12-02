#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""One-off: new hero h1 + lead for all Thermoris GEO lang packs and IT template."""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LANGS = ROOT / "scripts" / "thermoris_langs"

IT_H1 = (
    "PERCHÉ DEVI SOFFRIRE IL FREDDO IN CASA TUA E ASPETTARE CHE ACCENDANO IL RISCALDAMENTO?"
)
IT_LEAD = (
    '<p class="lead">Dimentica le stanze fredde, le stufe aggiuntive e le bollette del '
    "del riscaldamento troppo alte! <strong>Thermoris™</strong> riscalda rapidamente la "
    "tua casa fino a 90 m² in soli 10 minuti e regola automaticamente la potenza per "
    "evitare inutili sprechi di energia! <strong>Classe A+++ e 4 funzioni in un unico "
    "dispositivo!</strong> Riscalda d'inverno, raffresca d'estate, deumidifica e purifica "
    "l'aria — senza unità esterna né installazioni complicate!</p>"
)
# fix typo "del del"
IT_LEAD = IT_LEAD.replace("del del riscaldamento", "del riscaldamento")

COPY: dict[str, dict[str, str]] = {
    "it": {"h1": IT_H1, "lead": IT_LEAD},
    "de": {
        "h1": "WARUM MUSST DU ZU HAUSE FRIEREN UND WARTEN, BIS DIE HEIZUNG ANGEHT?",
        "lead": (
            '<p class="lead">Vergiss kalte Räume, zusätzliche Heizlüfter und zu hohe Heizkosten! '
            "<strong>Thermoris™</strong> heizt dein Zuhause bis 90 m² in nur 10 Minuten auf "
            "und regelt die Leistung automatisch, um unnötigen Energieverbrauch zu vermeiden! "
            "<strong>Klasse A+++ und 4 Funktionen in einem Gerät!</strong> Heizt im Winter, "
            "kühlt im Sommer, entfeuchtet und reinigt die Luft — ohne Außengerät und "
            "komplizierte Installation!</p>"
        ),
    },
    "ro": {
        "h1": "DE CE TREBUIE SĂ ÎNGHEȚI ACASĂ ȘI SĂ AȘTEPTI PORNIREA ÎNCĂLZIRII?",
        "lead": (
            '<p class="lead">Uită de camerele reci, de încălzitoarele suplimentare și de facturile '
            "prea mari la încălzire! <strong>Thermoris™</strong> încălzește rapid casa până la "
            "90 m² în doar 10 minute și reglează automat puterea pentru a evita risipa inutilă "
            "de energie! <strong>Clasă A+++ și 4 funcții într-un singur dispozitiv!</strong> "
            "Încălzește iarna, răcește vara, dezumidifică și purifică aerul — fără unitate "
            "exterioară și fără montaj complicat!</p>"
        ),
    },
    "cz": {
        "h1": "PROČ MUSÍTE DOM DOMA MRZNOUT A ČEKAT, NEŽ ZAPNOU TOPENÍ?",
        "lead": (
            '<p class="lead">Zapomeňte na studené místnosti, přídavná kamna a příliš vysoké '
            "účty za topení! <strong>Thermoris™</strong> rychle vyhřeje domácnost až 90 m² za "
            "pouhých 10 minut a automaticky reguluje výkon, aby se zbytečně neplýtvalo energií! "
            "<strong>Třída A+++ a 4 funkce v jednom přístroji!</strong> V zimě zahřívá, v létě "
            "chladí, odvlhčuje a čistí vzduch — bez venkovní jednotky a složité montáže!</p>"
        ),
    },
    "sk": {
        "h1": "PREČO MUSÍTE DOMA MRZNÚŤ A ČAKAŤ, KÝM ZAPNÚ KÚRENIE?",
        "lead": (
            '<p class="lead">Zabudnite na studené izby, dodatočné ohrievače a príliš vysoké '
            "účty za kúrenie! <strong>Thermoris™</strong> rýchlo vyhreje domácnosť až 90 m² za "
            "10 minút a automaticky reguluje výkon, aby sa zbytočne neplýtvalo energiou! "
            "<strong>Trieda A+++ a 4 funkcie v jednom zariadení!</strong> V zime kúri, v lete "
            "chladí, odvlhčuje a čistí vzduch — bez vonkajšej jednotky a zložitej inštalácie!</p>"
        ),
    },
    "si": {
        "h1": "ZAKAJ MORATE DOM A MRZNETI IN ČAKATI, DA PRIŽGEJO OGREVANJE?",
        "lead": (
            '<p class="lead">Pozabite na hladne sobe, dodatne grelnike in previsoke račune za '
            "ogrevanje! <strong>Thermoris™</strong> hitro ogreje vaš dom do 90 m² v samo "
            "10 minutah in samodejno uravnava moč, da prepreči nepotrebno porabo energije! "
            "<strong>Razred A+++ in 4 funkcije v eni napravi!</strong> Pozimi greje, poleti "
            "hladi, razvlažuje in čisti zrak — brez zunanje enote in zapletenih montaž!</p>"
        ),
    },
    "pl": {
        "h1": "DLACZEGO MASZ MARZNĄĆ W DOMU I CZEKAĆ, AŻ WŁĄCZĄ OGRZEWANIE?",
        "lead": (
            '<p class="lead">Zapomnij o zimnych pokojach, dodatkowych grzejnikach i zbyt wysokich '
            "rachunkach za ogrzewanie! <strong>Thermoris™</strong> szybko ogrzewa dom do 90 m² "
            "w zaledwie 10 minut i automatycznie reguluje moc, aby uniknąć niepotrzebnego "
            "marnotrawstwa energii! <strong>Klasa A+++ i 4 funkcje w jednym urządzeniu!</strong> "
            "Zimą grzeje, latem chłodzi, osusza i oczyszcza powietrze — bez jednostki zewnętrznej "
            "i skomplikowanego montażu!</p>"
        ),
    },
    "pt": {
        "h1": "PORQUE TEM DE SOFRER O FRIO EM CASA E ESPERAR QUE LIGUEM O AQUECIMENTO?",
        "lead": (
            '<p class="lead">Esqueça os quartos frios, os aquecedores extra e as contas de '
            "aquecimento demasiado altas! <strong>Thermoris™</strong> aquece rapidamente a sua "
            "casa até 90 m² em apenas 10 minutos e regula automaticamente a potência para evitar "
            "desperdícios de energia! <strong>Classe A+++ e 4 funções num único dispositivo!</strong> "
            "Aquece no inverno, arrefece no verão, desumidifica e purifica o ar — sem unidade "
            "exterior nem instalações complicadas!</p>"
        ),
    },
    "gr": {
        "h1": "ΓΙΑΤΊ ΠΡΈΠΕΙ ΝΑ ΠΑΓΏΝΕΙΣ ΣΤΟ ΣΠΊΤΙ ΚΑΙ ΝΑ ΠΕΡΙΜΈΝΕΙΣ ΝΑ ΑΝΑΒΟΥΝ ΤΗ ΘΈΡΜΑΝΣΗ;",
        "lead": (
            '<p class="lead">Ξεχάστε τα κρύα δωμάτια, τις επιπλέον σόμπες και τους υπερβολικά '
            "υψηλούς λογαριασμούς θέρμανσης! <strong>Thermoris™</strong> ζεσταίνει γρήγορα το σπίτι "
            "έως 90 m² σε μόλις 10 λεπτά και ρυθμίζει αυτόματα την ισχύ για να αποφεύγονται άχρηστες "
            "σπαταλές ενέργειας! <strong>Κλάση A+++ και 4 λειτουργίες σε μία συσκευή!</strong> "
            "Ζεσταίνει το χειμώνα, δροσίζει το καλοκαίρι, αφυγραίνει και καθαρίζει τον αέρα — "
            "χωρίς εξωτερική μονάδα και περίπλοκες εγκαταστάσεις!</p>"
        ),
    },
    "hr": {
        "h1": "ZAŠTO MORATE MRZNI KOD KUĆE I ČEKATI DA UKLJUČE GRIJANJE?",
        "lead": (
            '<p class="lead">Zaboravite hladne sobe, dodatne grijalice i previsoke račune za '
            "grijanje! <strong>Thermoris™</strong> brzo grije dom do 90 m² u samo 10 minuta i "
            "automatski regulira snagu kako bi izbjegao nepotrebno trošenje energije! "
            "<strong>Klasa A+++ i 4 funkcije u jednom uređaju!</strong> Zimi grije, ljeti hladi, "
            "odvlažuje i pročišćava zrak — bez vanjske jedinice i kompliciranih instalacija!</p>"
        ),
    },
    "es": {
        "h1": "¿POR QUÉ TIENES QUE PASAR FRÍO EN CASA Y ESPERAR A QUE ENCIENDAN LA CALEFACCIÓN?",
        "lead": (
            '<p class="lead">¡Olvida las habitaciones frías, las estufas extra y las facturas de '
            "calefacción demasiado altas! <strong>Thermoris™</strong> calienta rápidamente tu hogar "
            "hasta 90 m² en solo 10 minutos y regula automáticamente la potencia para evitar "
            "desperdicios de energía! <strong>Clase A+++ y 4 funciones en un solo dispositivo!</strong> "
            "Calienta en invierno, refresca en verano, deshumidifica y purifica el aire — sin "
            "unidad exterior ni instalaciones complicadas!</p>"
        ),
    },
    "hu": {
        "h1": "MIÉRT KELL OTTHON FAGYOSKODNOD ÉS VÁRNAOD, AMÍG BEKAPCSOLJÁK A FŰTÉST?",
        "lead": (
            '<p class="lead">Felejtsd el a hideg szobákat, a pótfűtőket és a túl magas fűtőszámlákat! '
            "<strong>Thermoris™</strong> gyorsan felfűti otthonát akár 90 m²-en mindössze 10 perc "
            "alatt, és automatikusan szabályozza a teljesítményt a felesleges energiapazarlás "
            "elkerülésére! <strong>A+++ energiaosztály és 4 funkció egy készülékben!</strong> "
            "Télen fűt, nyáron hűt, páramentesít és tisztítja a levegőt — külső egység és "
            "bonyolult szerelés nélkül!</p>"
        ),
    },
    "lt": {
        "h1": "KODĖL NAMUOSE TURI ŠALTI IR LAUKTI, KOL ĮJUNGS ŠILDYMĄ?",
        "lead": (
            '<p class="lead">Pamirškite šaltas patalpas, papildomus šildytuvus ir per dideles '
            "šildymo sąskaitas! <strong>Thermoris™</strong> greitai pašildo namus iki 90 m² vos "
            "per 10 minučių ir automatiškai reguliuoja galią, kad nešvaistytų energijos! "
            "<strong>A+++ klasė ir 4 funkcijos viename prietaise!</strong> Žiemą šildo, vasarą "
            "vėsina, sausina ir valo orą — be išorinio bloko ir sudėtingo montavimo!</p>"
        ),
    },
    "lv": {
        "h1": "KĀPĒC MĀJĀS JĀSALT UN JĀGAIDA, KAMĒR IESLĒGS APKURI?",
        "lead": (
            '<p class="lead">Aizmirstiet par aukstām istabām, papildu sildītājiem un pārāk lieliem '
            "apkures rēķiniem! <strong>Thermoris™</strong> ātri iesilda māju līdz 90 m² tikai "
            "10 minūtēs un automātiski regulē jaudu, lai neradītu lieku enerģijas patēriņu! "
            "<strong>A+++ klase un 4 funkcijas vienā ierīcē!</strong> Ziemā silda, vasarā dzesē, "
            "mitrumu noņem un attīra gaisu — bez ārējās bloka un sarežģītas uzstādīšanas!</p>"
        ),
    },
}


def patch_lang_file(geo: str, h1: str, lead: str) -> None:
    path = LANGS / f"{geo}.py"
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"'h1': '.*?'", f"'h1': {h1!r}", text, count=1)
    text = re.sub(r"'lead': '.*?'(?=, 'hero_alt')", f"'lead': {lead!r}", text, count=1, flags=re.DOTALL)
    path.write_text(text, encoding="utf-8")


def patch_it_landing() -> None:
    path = ROOT / "it" / "thermoris-3990" / "landing.html"
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"<h1>.*?</h1>", f"<h1>{IT_H1}</h1>", text, count=1)
    text = re.sub(r'<p class="lead">.*?</p>', IT_LEAD, text, count=1, flags=re.DOTALL)
    path.write_text(text, encoding="utf-8")


def patch_i18n_keys() -> None:
    path = ROOT / "scripts" / "thermoris_i18n.py"
    text = path.read_text(encoding="utf-8")
    old_h1 = "RISCALDA CASA FINO A 90 M² IN SOLI 10 MINUTI E RISPARMIA SUL RISCALDAMENTO!"
    lead_key = (
        "'<p class=\"lead\">Dimentica le stanze fredde, le stufe aggiuntive e le bollette del "
        "riscaldamento troppo alte!"
    )
    if old_h1 not in text:
        raise SystemExit("thermoris_i18n.py: old h1 key not found")
    if "Dimentica le stanze fredde" not in text:
        # replace legacy lead key
        legacy = re.search(
            r"'\<p class=\"lead\"\>.*?'(?=:\s*L\[\s*\"lead\"\s*\])",
            text,
            flags=re.DOTALL,
        )
        if not legacy:
            raise SystemExit("thermoris_i18n.py: lead key not found")
        text = text[: legacy.start()] + repr(IT_LEAD) + text[legacy.end() :]
    text = text.replace(old_h1, IT_H1, 1)
    path.write_text(text, encoding="utf-8")


def restore_hero_local() -> None:
    geos = [g for g in COPY if g != "it"]
    for geo in geos:
        path = list((ROOT / geo).glob("thermoris-*/landing.html"))
        if len(path) != 1:
            raise SystemExit(f"{geo}: expected one landing, got {path}")
        html = path[0].read_text(encoding="utf-8")
        html = html.replace("hero-local/it.webp", f"hero-local/{geo}.webp")
        path[0].write_text(html, encoding="utf-8")


def main() -> None:
    patch_it_landing()
    patch_i18n_keys()
    for geo in COPY:
        if geo == "it":
            continue
        patch_lang_file(geo, COPY[geo]["h1"], COPY[geo]["lead"])

    subprocess.check_call([sys.executable, str(ROOT / "scripts" / "gen_thermoris_geos.py")], cwd=ROOT)
    restore_hero_local()
    print("hero h1/lead updated for all GEOs")


if __name__ == "__main__":
    main()
