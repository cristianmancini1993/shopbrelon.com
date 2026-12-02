#!/usr/bin/env python3
import json
from pathlib import Path

path = Path(__file__).resolve().parent / "sk.json"
data = json.loads(path.read_text(encoding="utf-8"))

PATCHES = {
    "2500 W, seis niveles de vapor y listo en solo 15 segundos": "2500 W, šesť úrovní pary a pripravený už za 15 sekúnd",
    '<span class="hl">Zerovex™</span> es un limpiador de vapor multifunción de <strong>2500 W</strong>, listo en <strong>15 segundos</strong> con <strong>6 niveles de vapor</strong>. Elimina grasa incrustada, suciedad persistente y manchas en cocina, azulejos, baño, muebles y superficies compatibles con vapor.': '<span class="hl">Zerovex™</span> je multifunkčný parný čistič <strong>2500 W</strong>, pripravený za <strong>15 sekúnd</strong> so <strong>6 úrovňami pary</strong>. Odstraňuje zažratý tuk, špinu a škvrny v kuchyni, na obkladačkách, v kúpeľni, na nábytku a parne kompatibilných povrchoch.',
    '<span class="tag">1200 ml</span><span class="tag">6 niveles</span><span class="tag">Relleno rápido</span><span class="tag">Diseño compacto</span>': '<span class="tag">1200 ml</span><span class="tag">6 úrovní</span><span class="tag">Rýchle plnenie</span><span class="tag">Kompaktný dizajn</span>',
    '<span class="tag">2500 W</span><span class="tag">6 niveles</span><span class="tag">15 segundos</span><span class="tag">Depósito 1200 ml</span>': '<span class="tag">2500 W</span><span class="tag">6 úrovní</span><span class="tag">15 sekúnd</span><span class="tag">Nádrž 1200 ml</span>',
    "Con <strong>seis niveles seleccionables</strong> ajustas la intensidad del chorro; el <strong>depósito de 1200 ml</strong> permite sesiones largas sin rellenar y en <strong>15 segundos</strong> ya estás listo.": "So <strong>šiestimi nastaviteľnými úrovňami</strong> upravíte intenzitu pary; <strong>nádrž 1200 ml</strong> umožňuje dlhé používanie bez dopĺňania — za <strong>15 sekúnd</strong> ste pripravení.",
    "Depósito de 1200 ml y 6 niveles — trabajas mucho tiempo sin pausas": "Nádrž 1200 ml a 6 úrovní — dlhá práca bez prestávok",
    "<strong>El generoso depósito de 1200 ml</strong> reduce los rellenos, mientras <strong>los seis niveles de vapor</strong> pasan de lo delicado a la suciedad más dura.": "<strong>Veľká nádrž 1200 ml</strong> znižuje dopĺňanie, zatiaľ čo <strong>šesť úrovní pary</strong> ide od jemného po odolnú špinu.",
    "Zerovex™ ofrece 6 niveles para adaptar la potencia al tipo de suciedad y superficie.": "Zerovex™ ponúka 6 úrovní na prispôsobenie výkonu typu špiny a povrchu.",
    "Zerovex™: limpiador de vapor multifunción de 2500 W, depósito de 1200 ml, 6 niveles de vapor. Pago contra reembolso y envío gratis.": "Zerovex™: multifunkčný parný čistič 2500 W, nádrž 1200 ml, 6 úrovní pary. Dobierka a doprava zdarma.",
    "✔ 6 niveles de vapor": "✔ 6 úrovní pary",
    "✔ Calentamiento en 15 segundos": "✔ Zahriatie za 15 sekúnd",
    "Entrega cómoda en toda España": "Pohodné doručenie po celom Slovensku",
}

for k, v in PATCHES.items():
    data[k] = v

path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("patched sk.json")
