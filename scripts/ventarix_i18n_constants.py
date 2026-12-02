# -*- coding: utf-8 -*-
"""Italian source fragments for Ventarix™ landing (it/ventarix-3990)."""

COMPARE_IT: list[tuple[str, str, str]] = [
    ("Riscaldamento e raffrescamento", "Dipende dal modello", "✔ Sì"),
    ("Deumidificazione", "Dipende dal modello", "✔ Sì"),
    ("Purificazione dell'aria", "Dipende dal modello", "✔ HEPA H13 + carbone attivo"),
    ("Classe energetica A+++", "Dipende dal modello", "✔ A+++"),
    ("Comfort in 10 minuti", "Dipende dalle condizioni", "✔ 10 minuti"),
    ("Controllo AI da smartphone", "Dipende dal modello", "✔ Sì"),
    ("Senza unità esterna", "Generalmente no", "✔ Sì"),
]

KIT_ITEMS_IT: list[str] = [
    "Riscaldamento efficace in 10 minuti",
    "Copertura fino a 90 m²",
    "4 funzioni: caldo, freddo, deumidificazione e purificazione",
    "Classe energetica A+++",
    "Controllo intelligente con AI",
    "Stabilizzazione automatica della temperatura",
    "Display touchscreen moderno",
    "Gestione tramite app sullo smartphone",
    "Telecomando incluso",
    "Doppia filtrazione HEPA H13 + carbone attivo",
    "Nessuna unità esterna né installazione complessa",
    "Spedizione gratuita",
    "Pagamento alla consegna",
    "Garanzia di 4 anni",
]

WHY1_TAGS_IT = (
    '<span class="tag">A+++</span><span class="tag">10 minuti</span>'
    '<span class="tag">Fino a 90 m²</span>'
)
WHY2_TAGS_IT = (
    '<span class="tag">Controllo AI</span><span class="tag">Display touchscreen</span>'
    '<span class="tag">Wi-Fi</span><span class="tag">Telecomando</span>'
)
WHY3_TAGS_IT = (
    '<span class="tag">4 in 1</span><span class="tag">Doppia filtrazione HEPA + carbone attivo</span>'
    '<span class="tag">Installazione semplice</span>'
)

LIVE_JS_IT = (
    "el.innerHTML = '<strong>' + count + ' persone</strong> stanno guardando Ventarix™ in questo momento';"
)
