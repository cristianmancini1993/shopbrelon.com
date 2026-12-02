# -*- coding: utf-8 -*-
"""Footer nav labels for Thermoris™ campaign geos (extends Ventarix set with gr, lt)."""

from __future__ import annotations

from ventarix_locale_data import FOOTER_COUNTRY as _VX_COUNTRY
from ventarix_locale_data import FOOTER_LABELS as _VX_LABELS

FOOTER_COUNTRY: dict[str, str] = {
    **_VX_COUNTRY,
    "el": "Ηνωμένες Πολιτείες",
    "lt": "Jungtinės Valstijos",
    "es": "EE. UU.",
    "pt": "EUA",
}

FOOTER_LABELS: dict[str, tuple[str, ...]] = {
    **_VX_LABELS,
    "el": (
        "Σχετικά με εμάς",
        "Επικοινωνία",
        "Πολιτική απορρήτου",
        "Όροι και προϋποθέσεις",
        "Πολιτική cookies",
        "Πολιτική αποστολής",
        "Πολιτική επιστροφών",
    ),
    "lt": (
        "Apie mus",
        "Kontaktai",
        "Privatumo politika",
        "Sąlygos",
        "Slapukų politika",
        "Pristatymo politika",
        "Grąžinimo politika",
    ),
}

DESC_COUNTRY: dict[str, str] = {
    "ro": "România",
    "cz": "České republice",
    "si": "Sloveniji",
    "sk": "na Slovensku",
    "pl": "w Polsce",
    "pt": "em Portugal",
    "gr": "στην Ελλάδα",
    "hr": "u Hrvatskoj",
    "es": "en España",
    "de": "in Deutschland",
    "hu": "Magyarországon",
    "lt": "Lietuvoje",
    "lv": "Latvijā",
}
