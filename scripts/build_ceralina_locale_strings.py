#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Emit scripts/_ceralina_locale_strings.py with hand-maintained locale packs."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

# Keys mirror _ceralina_i18n_payload.IT plus kit_items, faqs, compare_rows, live_count_init, compare_col_trad.

def pack_de() -> dict:
    return {
        "title": "Ceralina™ — Antihaft-Topfset | −50%",
        "meta_desc": "Ceralina™: Komplettes Antihaft-Topfset mit Zubehör. Gleichmäßige Hitze, schnelle Reinigung, Zahlung per Nachnahme und kostenloser Versand.",
        "og_desc": "Antihaft-Oberfläche, robuste Struktur und gleichmäßige Erwärmung. Zahlung per Nachnahme.",
        "submitting_label": "Wird gesendet...",
        "cookie_text": "Wir verwenden technische Cookies und Cookies von Drittanbietern, um Ihre Erfahrung zu verbessern und für Analysen.",
        "cookie_accept": "Akzeptieren",
        "cookie_decline": "Ablehnen",
        "cookie_learn": "Mehr erfahren",
        "topbar": "🔥 NUR HEUTE: −50% + KOSTENLOSER VERSAND — ZAHLUNG PER NACHNAHME 🔥",
        "rating": "<strong>4,8/5</strong> basierend auf Kundenbewertungen",
        "gift_strip": "🛡️ Robuste Struktur + 🥘 Mehrschichtiger Boden + ⏳ Langlebig",
        "hero_h1": "SCHLUSS MIT ANGEBRANNTEM ESSEN UND STUNDEN AM HERD!",
        "hero_lead": "<strong>Ceralina™</strong> beugt anhaftendem Essen vor: Antihaft-Beschichtung und mehrschichtiger Boden verteilen die Hitze gleichmäßig. Weniger Anbrennen, Reinigung in 1 Minute — ohne Einweichen!",
        "hero_alt": "Ceralina™ — Antihaft-Topfset",
        "cta": "ICH WILL CERALINA™ JETZT →",
        "form_note": "🔒 Keine Vorauszahlung · Keine Karte · Zahlen nur bei Lieferung",
        "section_benefits": "HAUPTVORTEILE",
        "feat_ship_h": "Kostenloser Versand",
        "feat_ship_p": "Lieferung in 24–48 Stunden",
        "feat_cod_h": "Zahlung per Nachnahme",
        "feat_cod_p": "Keine Anzahlung, keine Karte",
        "feat_warranty_h": "4 Jahre Garantie",
        "feat_warranty_p": "Schutz für das komplette Set",
        "feat_kit_h": "Komplettes Set",
        "feat_kit_p": "Töpfe, Pfannen, Deckel und Zubehör",
        "section_promo": "AKTIONSANGEBOT",
        "countdown_label": "⏰ 50-%-RABATT ENDET IN",
        "hours_lbl": "Std",
        "min_lbl": "Min",
        "sec_lbl": "Sek",
        "stock_left": "Verfügbarkeit",
        "stock_right": "Begrenzte Stückzahl zum Aktionspreis",
        "live_count_tpl": "<strong>{n} Personen</strong> sehen sich Ceralina™ gerade an",
        "live_count_init": "<strong>38 Personen</strong> sehen sich Ceralina™ gerade an",
        "order_h2": "BESTELLFORMULAR AUSFÜLLEN",
        "order_p": "Innerhalb von 24 Stunden ruft Sie ein Berater an, beantwortet Fragen, prüft die Daten und vereinbart die Lieferung.",
        "label_name": "Vor- und Nachname*",
        "label_tel": "Telefon*",
        "label_addr": "Adresse*",
        "ph_name": "Anna Müller",
        "ph_tel": "+49 151 2345678",
        "ph_addr": "Hauptstraße 10, 10115 Berlin",
        "cta_submit": "BESTELLUNG BESTÄTIGEN",
        "form_note_order": "🔒 Nachnahme · Lieferung in 24–48 Stunden · 4 Jahre Garantie",
        "why01_eyebrow": "01 — ESSEN HAFTET NICHT MEHR AM BODEN",
        "why01_h3": "ANTIHAFTBESCHICHTUNG — REINIGUNG IN 1 MINUTE",
        "why01_tags": "<strong>Weniger Anbrennen • Kein Einweichen • Schnelle Reinigung</strong>",
        "why01_p1": "Bei herkömmlichen Töpfen bleibt Essen oft am Boden kleben — langes Einweichen und starkes Schrubben nötig.",
        "why01_p2": "Mit Ceralina™ <strong>begrenzt die gleichmäßige Antihaftfläche das Anhaften.</strong> Wasser und ein Schwamm reichen für die Reinigung.",
        "why01_italic": "<strong>Kein Einweichen, keine Mühe: saubere Töpfe im Handumdrehen!</strong>",
        "why01_alt": "Ceralina™ — leichte Reinigung der Antihaftfläche",
        "why02_eyebrow": "02 — FÜR DEN TÄGLICHEN EINSATZ GEBAUT",
        "why02_h3": "ROBUSTE STRUKTUR FÜR JAHRELANGE NUTZUNG",
        "why02_tags": "<strong>Stabiler Korpus • Verstärkter Boden • Lange Haltbarkeit</strong>",
        "why02_p1": "Günstige Modelle verziehen sich schnell: wölbender Boden, abgenutzte Beschichtung, lockere Griffe.",
        "why02_p2": "Ceralina™ bietet <strong>einen soliden Mehrschichtkorpus für hohe Temperaturen und tägliches Kochen.</strong> Bleibt stabil auf dem Herd.",
        "why02_italic": "<strong>Hält jahrelang — ohne jedes Jahr neue Töpfe zu kaufen.</strong>",
        "why02_alt": "Ceralina™ — widerstandsfähige Mehrschichtstruktur",
        "why03_eyebrow": "03 — GLEICHMÄSSIGE HITZE ÜBER DIE GESAMTE BODENFLÄCHE",
        "why03_h3": "GLEICHMÄSSIGE ERWÄRMUNG OHNE HOTSPOTS UND ANBRENNEN",
        "why03_tags": "<strong>Mehrschichtboden • Stabile Temperatur • Gleichmäßiges Garen</strong>",
        "why03_p1": "Klassische Töpfe heizen ungleich: heiße und kalte Zonen — unregelmäßiges Garen und verbranntes Essen.",
        "why03_p2": "Der Mehrschichtboden von Ceralina™ <strong>verteilt die Hitze von der Mitte zum Rand</strong> für gleichmäßiges Garen.",
        "why03_italic": "<strong>Gleichmäßige Ergebnisse, weniger Anbrennen, weniger permanentes Rühren.</strong>",
        "why03_alt": "Ceralina™ — gleichmäßige Erwärmung auf dem gesamten Boden",
        "compare_label": "Direktvergleich",
        "compare_h2": "WARUM CERALINA™ KEIN GEWÖHNLICHES TOPFSET IST",
        "compare_col_trad": "Herkömmliche Töpfe",
        "compare_note": "<strong>Ceralina™ — Antihaft, schnelle Reinigung, konstante Hitze und solider Korpus in einem Komplettset.</strong>",
        "testimonials_h2": "VON UNSEREN KUNDEN EMPFOHLEN",
        "testimonials_sub": "4,8/5 basierend auf Kundenbewertungen",
        "review1_text": "Ich nutze das Set seit fast einem Monat und bin begeistert: nichts klebt, die Reinigung geht blitzschnell. Früher einweichen, heute nur noch der Schwamm.",
        "review1_author": "<strong>Anna Müller — Verifizierter Kauf</strong>",
        "review1_alt": "Ceralina™ Bewertung Anna Müller",
        "review2_text": "Sehr praktisch, alle Größen nutze ich. Stabil auf dem Herd: Fleisch, Gemüse, Saucen ohne Anbrennen. Würde ich sofort wieder kaufen!",
        "review2_author": "<strong>Laura Schmidt — Verifizierter Kauf</strong>",
        "review2_alt": "Ceralina™ Bewertung Laura Schmidt",
        "review3_text": "Altes Set ersetzt — der Unterschied ist sofort spürbar. Gleichmäßiges Garen, nichts haftet, Töpfe sind im Nu sauber!",
        "review3_author": "<strong>Franziska Weber — Verifizierter Kauf</strong>",
        "review3_alt": "Ceralina™ Bewertung Franziska Weber",
        "kit_eyebrow": "MIT CERALINA™ HABEN SIE ALLES FÜR DIE TÄGLICHE KÜCHE",
        "kit_h2": "EIN SET STATT SEPARAT GEKAUFTER TÖPFE, PFANNEN UND ZUBEHÖR",
        "kit_alt": "Komplettes Ceralina™ Set — enthaltene Größen",
        "kit_blurb": "<strong>Ceralina™</strong> — kochen, braten, schmoren täglich mit weniger Stress und weniger Zeit am Spülbecken.",
        "faq_h2": "HÄUFIGE FRAGEN",
        "footer_blurb": "Nützliche Produkte für den Alltag, Lieferung in 24–48 Stunden mit Nachnahme.",
        "info": "Informationen",
        "about": "Über uns",
        "contact": "Kontakt",
        "privacy": "Datenschutz",
        "terms": "AGB",
        "cookie": "Cookie-Richtlinie",
        "ship": "Versandrichtlinie",
        "refund": "Rückgaberichtlinie",
        "contacts": "Kontakt",
        "rights": "Alle Rechte vorbehalten",
        "ty_title": "Bestellung erhalten — auf Bestätigungsanruf warten | Ceralina™",
        "ty_desc": "Ihre Ceralina™-Bestellung wurde registriert. Letzter Schritt: Nehmen Sie den Bestätigungsanruf unseres Operators an.",
        "ty_h1": "Ihre Bestellung wurde erfolgreich registriert!",
        "ty_sub": "Perfekt — Ihre Bestellung wird bearbeitet. Nur noch <strong>ein letzter Schritt</strong>, um sie abzuschließen und den Versand zu starten.",
        "ty_alt": "Das shopbrelon-Team: Callcenter und Nachnahme-Logistik",
        "ty_eyebrow": "👇 Was Sie jetzt tun müssen",
        "ty_action_title": "📞 Nehmen Sie den Bestätigungsanruf an",
        "ty_action_body": "Ein Operator kontaktiert Sie <strong>in den nächsten Stunden</strong>, um Ihre Bestellung zu bestätigen.",
        "ty_action_warn": "Wenn Sie nicht antworten, wird die Bestellung automatisch storniert.",
        "ty_hours_h": "🕒 Kontaktzeiten",
        "ty_hours": "<strong>Montag – Samstag</strong> · 9:00 – 18:00",
        "ty_next_h": "📋 Wie es weitergeht",
        "ty_step1": "Nehmen Sie den Anruf an und <strong>bestätigen Sie Ihre Daten</strong>",
        "ty_step2": "Versand innerhalb von <strong>24–48 Stunden</strong>",
        "ty_step3": "Lieferung nach Hause und <strong>Zahlung per Nachnahme</strong>",
        "ty_badge1": "🔒 Zahlung per Nachnahme",
        "ty_badge2": "🛡️ 4 Jahre Garantie",
        "ty_badge3": "🔐 SSL-Schutz",
        "kit_items": [
            "Töpfe in verschiedenen Größen",
            "Hoher Topf mit Deckel",
            "Große Pfanne",
            "Tiefe Pfanne mit Deckel",
            "Kompakter Bräter",
            "Pfanne für 4 Portionen",
            "Glasdeckel",
            "Küchenschöpflöffel",
            "Küchenspatel",
            "Grillzange",
            "2 hitzebeständige Topflappen",
            "Untersetzer",
        ],
        "faqs": [
            ("Haften Lebensmittel am Boden?", "Ceralina™ hat eine glatte Antihaft-Innenbeschichtung, die Anhaften im Alltag reduziert."),
            ("Muss ich die Töpfe einweichen?", "Meist nein: Wasser und Schwamm entfernen Rückstände ohne Schrubben."),
            ("Für welche Herdarten?", "Kompatibel mit Gas, Elektro und Induktion in den meisten Haushalten."),
            ("Was enthält das Ceralina™ Set?", "Töpfe, Pfannen, Glasdeckel, Schöpflöffel, Spatel, Zange, zwei Topflappen und Untersetzer."),
            ("Sind Deckel enthalten?", "Ja: Glasdeckel für den täglichen Einsatz."),
            ("Für den täglichen Gebrauch geeignet?", "Ja. Robuster Korpus und verstärkter Boden für häufiges Kochen."),
            ("Vorauszahlung nötig?", "Nein. Sie zahlen dem Zusteller bei Lieferung — keine Karte vorher."),
            ("Wie lange dauert die Lieferung?", "In der Regel 24–48 Stunden nach telefonischer Bestätigung."),
            ("Wie lange ist die Garantie?", "4 Jahre Garantie auf das Set."),
        ],
        "compare_rows": [
            ("Essen haftet am Boden", "Haftet oft", "✔ Haftet nicht an der Oberfläche"),
            ("Anbrennen", "Essen brennt oft an", "✔ Weniger Anbrennen"),
            ("Reinigung", "Einweichen und Schrubben", "✔ Schnelle Reinigung"),
            ("Erwärmung", "Ungleichmäßig", "✔ Gleichmäßig auf der ganzen Fläche"),
            ("Struktur", "Verliert mit der Zeit an Festigkeit", "✔ Solide und langlebig"),
            ("Täglicher Einsatz", "Sichtbare Abnutzung", "✔ Für Jahre gebaut"),
            ("Glasdeckel", "Nicht immer dabei", "✔ Im Set enthalten"),
        ],
    }


# Import remaining packs from satellite module (keeps file maintainable).
from ceralina_locale_faq_extras import FAQ_EXTRAS  # noqa: E402
from ceralina_locale_ui_bodies import UI_BODIES  # noqa: E402
from ceralina_locale_full_paragraphs import FULL_PARAGRAPHS  # noqa: E402
from ceralina_locale_no_de import (  # noqa: E402
    NO_DE_OVERLAYS,
    merged_overlay,
    scrub_german_residuals,
)
from ceralina_locale_packs import (  # noqa: E402
    pack_es,
    pack_hr,
    pack_hu,
    pack_lt,
    pack_lv,
    pack_pl,
    pack_pt,
    pack_ro,
    pack_sk,
    pack_sl,
    pack_cs,
)


def _on_de(tr: str, pack_fn) -> dict:
    """German pack as base; locale pack only applies keys that differ from Polish (not inherited PL noise)."""
    de_base = pack_de()
    de = dict(de_base)
    pl = pack_pl()
    for k, v in pack_fn().items():
        if pl.get(k) != v:
            de[k] = v
    overlay = merged_overlay(tr, FAQ_EXTRAS, UI_BODIES, FULL_PARAGRAPHS)
    de.update(overlay)
    de.update(NO_DE_OVERLAYS.get(tr, {}))
    return scrub_german_residuals(tr, de, de_base, {**overlay, **NO_DE_OVERLAYS.get(tr, {})})


def main() -> None:
    translations = {
        "de": pack_de(),
        "pl": pack_pl(),
        "hu": pack_hu(),
        "ro": pack_ro(),
        "pt": _on_de("pt", pack_pt),
        "cs": _on_de("cs", pack_cs),
        "sk": _on_de("sk", pack_sk),
        "sl": _on_de("sl", pack_sl),
        "hr": _on_de("hr", pack_hr),
        "es": _on_de("es", pack_es),
        "lt": _on_de("lt", pack_lt),
        "lv": _on_de("lv", pack_lv),
    }
    out = ROOT / "_ceralina_locale_strings.py"
    header = "# -*- coding: utf-8 -*-\n# Built by build_ceralina_locale_strings.py\n"
    out.write_text(
        header + f"TRANSLATIONS = {json.dumps(translations, ensure_ascii=False, indent=2)}\n",
        encoding="utf-8",
    )
    print("Wrote", out, out.stat().st_size)


if __name__ == "__main__":
    main()
