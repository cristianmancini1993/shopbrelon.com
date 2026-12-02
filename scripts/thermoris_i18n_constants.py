# -*- coding: utf-8 -*-
"""Italian source fragments for Thermoris™ landing (it/thermoris-3990)."""

COMPARE_IT: list[tuple[str, str, str]] = [
    ("Raffrescamento e riscaldamento", "Dipende dal modello", "✔ Sì"),
    ("Deumidificazione", "Dipende dal modello", "✔ Sì"),
    ("Purificazione dell'aria", "Dipende dal modello", "✔ HEPA H13 + carbone attivo"),
    ("Classe energetica A+++", "Dipende dal modello", "✔ Sì"),
    ("Comfort termico in circa 10 minuti", "Dipende dal modello", "✔ Sì"),
    ("Unità esterna e installazione complessa", "Generalmente necessarie", "✔ Non necessarie"),
]

KIT_ITEMS_IT: list[str] = [
    "Raffrescamento dell'aria ad alta efficienza",
    "Funzione riscaldamento integrata",
    "Deumidificazione automatica incorporata",
    "Purificazione dell'aria a più stadi",
    "Comfort termico in circa 10 minuti",
    "Pre-filtro ad alta densità incluso",
    "Filtro HEPA H13",
    "Filtro ai carboni attivi",
    "Classe energetica A+++",
    "Regolazione intelligente della potenza",
    "Controllo da smartphone",
    "Telecomando incluso nel kit",
    "App di gestione inclusa",
    "Spedizione gratuita in 24–48 ore",
    "Pagamento in contrassegno alla consegna",
    "Garanzia di 4 anni",
]

WHY1_TAGS_IT = (
    '<span class="tag">Classe A+++</span><span class="tag">Regolazione intelligente</span>'
    '<span class="tag">Temperatura stabile</span>'
)
WHY2_TAGS_IT = (
    '<span class="tag">Raffrescamento</span><span class="tag">Riscaldamento</span>'
    '<span class="tag">Deumidificazione</span><span class="tag">Purificazione</span>'
)
WHY3_TAGS_IT = (
    '<span class="tag">HEPA H13</span><span class="tag">Carbone attivo</span>'
    '<span class="tag">Fino al 99,8% delle impurità</span>'
)

LIVE_JS_IT = (
    "el.innerHTML = '<strong>' + count + ' persone</strong> stanno guardando Thermoris™ in questo momento';"
)

FAQ_IT: list[tuple[str, str]] = [
    (
        "È necessaria un'installazione professionale?",
        "No. Thermoris™ non richiede unità esterna ingombrante, tubazioni complicate né lavori costosi: lo posizioni dove ti serve, lo colleghi alla presa e scegli la modalità.",
    ),
    (
        "Quali funzioni include Thermoris™?",
        "Include quattro funzioni — raffrescamento, riscaldamento, deumidificazione e purificazione — utili non solo d'estate ma durante tutto l'anno.",
    ),
    (
        "Quale superficie può coprire?",
        "Thermoris™ copre ambienti fino a 120 m²; il risultato reale dipende da layout, isolamento, finestre, esposizione solare e clima esterno.",
    ),
    (
        "Si può controllare dallo smartphone?",
        "Sì: dall'app accendi e spegni, imposti la temperatura, cambi modalità e segui il funzionamento anche a distanza.",
    ),
    (
        "Il telecomando è incluso?",
        "Sì. Il telecomando è già nel kit, senza costi aggiuntivi.",
    ),
    (
        "Thermoris™ purifica davvero l'aria?",
        "Sì, grazie alla filtrazione multilivello: pre-filtro, HEPA H13 e carboni attivi, efficace contro polvere, pollini, peli, particelle fini e odori.",
    ),
    (
        "Si deve pagare in anticipo?",
        "No: paghi al corriere alla consegna, senza carta né pagamento online anticipato.",
    ),
    (
        "Entro quanto tempo arriva?",
        "Di regola arriva entro 24–48 ore dalla conferma telefonica dell'ordine.",
    ),
    (
        "Quanto dura la garanzia?",
        "Su Thermoris™ è prevista una garanzia di 4 anni.",
    ),
]
