#!/usr/bin/env python3
import json
from pathlib import Path

path = Path(__file__).resolve().parent / "de.json"
data = json.loads(path.read_text(encoding="utf-8"))

PATCHES = {
    "2500 W, seis niveles de vapor y listo en solo 15 segundos": "2500 W, sechs Dampfstufen und in nur 15 Sekunden einsatzbereit",
    '<span class="hl">Zerovex™</span> es un limpiador de vapor multifunción de <strong>2500 W</strong>, listo en <strong>15 segundos</strong> con <strong>6 niveles de vapor</strong>. Elimina grasa incrustada, suciedad persistente y manchas en cocina, azulejos, baño, muebles y superficies compatibles con vapor.': '<span class="hl">Zerovex™</span> ist ein Multifunktions-<strong>Dampfreiniger mit 2500 W</strong>, in <strong>15 Sekunden</strong> betriebsbereit mit <strong>6 Dampfstufen</strong>. Entfernt eingebranntes Fett, hartnäckigen Schmutz und Flecken in Küche, Fliesen, Bad, Möbeln und dampfgeeigneten Oberflächen.',
    '<span class="tag">1200 ml</span><span class="tag">6 niveles</span><span class="tag">Relleno rápido</span><span class="tag">Diseño compacto</span>': '<span class="tag">1200 ml</span><span class="tag">6 Stufen</span><span class="tag">Schnellbefüllung</span><span class="tag">Kompaktes Design</span>',
    '<span class="tag">2500 W</span><span class="tag">6 niveles</span><span class="tag">15 segundos</span><span class="tag">Depósito 1200 ml</span>': '<span class="tag">2500 W</span><span class="tag">6 Stufen</span><span class="tag">15 Sekunden</span><span class="tag">Tank 1200 ml</span>',
    "Con <strong>seis niveles seleccionables</strong> ajustas la intensidad del chorro; el <strong>depósito de 1200 ml</strong> permite sesiones largas sin rellenar y en <strong>15 segundos</strong> ya estás listo.": "Mit <strong>sechs wählbaren Stufen</strong> passen Sie die Strahlintensität an; der <strong>1200-ml-Tank</strong> ermöglicht lange Sitzungen ohne Nachfüllen — in <strong>15 Sekunden</strong> sind Sie startklar.",
    "Depósito de 1200 ml y 6 niveles — trabajas mucho tiempo sin pausas": "1200-ml-Tank und 6 Stufen — lange arbeiten ohne Pausen",
    "Zerovex™ ofrece 6 niveles para adaptar la potencia al tipo de suciedad y superficie.": "Zerovex™ bietet 6 Stufen, um die Leistung an Schmutzart und Oberfläche anzupassen.",
    "Zerovex™: limpiador de vapor multifunción de 2500 W, depósito de 1200 ml, 6 niveles de vapor. Pago contra reembolso y envío gratis.": "Zerovex™: Multifunktions-Dampfreiniger 2500 W, 1200 ml Tank, 6 Dampfstufen. Nachnahme und kostenloser Versand.",
    "✔ 6 niveles de vapor": "✔ 6 Dampfstufen",
    "✔ Calentamiento en 15 segundos": "✔ Aufheizen in 15 Sekunden",
}

for k, v in PATCHES.items():
    data[k] = v

path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("patched de.json")
