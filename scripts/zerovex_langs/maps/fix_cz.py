#!/usr/bin/env python3
import json
from pathlib import Path

path = Path(__file__).resolve().parent / "cz.json"
data = json.loads(path.read_text(encoding="utf-8"))

PATCHES = {
    "2500 W, seis niveles de vapor y listo en solo 15 segundos": "2500 W, šest úrovní páry a připraveno za pouhých 15 sekund",
    '<span class="hl">Zerovex™</span> es un limpiador de vapor multifunción de <strong>2500 W</strong>, listo en <strong>15 segundos</strong> con <strong>6 niveles de vapor</strong>. Elimina grasa incrustada, suciedad persistente y manchas en cocina, azulejos, baño, muebles y superficies compatibles con vapor.': '<span class="hl">Zerovex™</span> je multifunkční parní čistič <strong>2500 W</strong>, připravený za <strong>15 sekund</strong> se <strong>6 úrovněmi páry</strong>. Odstraňuje odolný tuk, špínu a skvrny v kuchyni, na dlaždicích, v koupelně, na nábytku a parně kompatibilních površích.',
    '<span class="tag">1200 ml</span><span class="tag">6 niveles</span><span class="tag">Relleno rápido</span><span class="tag">Diseño compacto</span>': '<span class="tag">1200 ml</span><span class="tag">6 úrovní</span><span class="tag">Rychlé plnění</span><span class="tag">Kompaktní design</span>',
    '<span class="tag">2500 W</span><span class="tag">6 niveles</span><span class="tag">15 segundos</span><span class="tag">Depósito 1200 ml</span>': '<span class="tag">2500 W</span><span class="tag">6 úrovní</span><span class="tag">15 sekund</span><span class="tag">Nádrž 1200 ml</span>',
    "Con <strong>seis niveles seleccionables</strong> ajustas la intensidad del chorro; el <strong>depósito de 1200 ml</strong> permite sesiones largas sin rellenar y en <strong>15 segundos</strong> ya estás listo.": "Se <strong>šesti nastavitelnými úrovněmi</strong> upravíte intenzitu páry; <strong>nádoba 1200 ml</strong> umožňuje dlouhé sezení bez doplňování — za <strong>15 sekund</strong> jste připraveni.",
    "Depósito de 1200 ml y 6 niveles — trabajas mucho tiempo sin pausas": "Nádrž 1200 ml a 6 úrovní — dlouhá práce bez přestávek",
    "<strong>El generoso depósito de 1200 ml</strong> reduce los rellenos, mientras <strong>los seis niveles de vapor</strong> pasan de lo delicado a la suciedad más dura.": "<strong>Velká nádrž 1200 ml</strong> snižuje doplňování, zatímco <strong>šest úrovní páry</strong> jde od jemného po odolnou špínu.",
    "Zerovex™ ofrece 6 niveles para adaptar la potencia al tipo de suciedad y superficie.": "Zerovex™ nabízí 6 úrovní pro přizpůsobení výkonu typu nečistot a povrchu.",
    "Zerovex™: limpiador de vapor multifunción de 2500 W, depósito de 1200 ml, 6 niveles de vapor. Pago contra reembolso y envío gratis.": "Zerovex™: multifunkční parní čistič 2500 W, nádrž 1200 ml, 6 úrovní páry. Dobírka a doprava zdarma.",
    "✔ 6 niveles de vapor": "✔ 6 úrovní páry",
    "✔ Calentamiento en 15 segundos": "✔ Zahřátí za 15 sekund",
    "Entrega cómoda en toda España": "Pohodlné doručení po celé České republice",
}

for k, v in PATCHES.items():
    data[k] = v

path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("patched cz.json")
