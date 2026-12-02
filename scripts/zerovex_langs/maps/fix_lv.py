#!/usr/bin/env python3
import json
from pathlib import Path

path = Path(__file__).resolve().parent / "lv.json"
data = json.loads(path.read_text(encoding="utf-8"))

PATCHES = {
    "2500 W, seis niveles de vapor y listo en solo 15 segundos": "2500 W, seši tvaika līmeņi un gatavs tikai 15 sekundēs",
    '<span class="hl">Zerovex™</span> es un limpiador de vapor multifunción de <strong>2500 W</strong>, listo en <strong>15 segundos</strong> con <strong>6 niveles de vapor</strong>. Elimina grasa incrustada, suciedad persistente y manchas en cocina, azulejos, baño, muebles y superficies compatibles con vapor.': '<span class="hl">Zerovex™</span> ir <strong>2500 W</strong> daudzfunkciju tvaika tīrītājs, gatavs <strong>15 sekundēs</strong> ar <strong>6 tvaika līmeņiem</strong>. Noņem noturīgu tauku, netīrumus un traipus virtuvē, uz flīzēm, vannas istabā, mēbelēm un ar tvaiku saderīgām virsmām.',
    '<span class="tag">1200 ml</span><span class="tag">6 niveles</span><span class="tag">Relleno rápido</span><span class="tag">Diseño compacto</span>': '<span class="tag">1200 ml</span><span class="tag">6 līmeņi</span><span class="tag">Ātra uzpilde</span><span class="tag">Kompakts dizains</span>',
    '<span class="tag">2500 W</span><span class="tag">6 niveles</span><span class="tag">15 segundos</span><span class="tag">Depósito 1200 ml</span>': '<span class="tag">2500 W</span><span class="tag">6 līmeņi</span><span class="tag">15 sekundes</span><span class="tag">Tvertne 1200 ml</span>',
    "Con <strong>seis niveles seleccionables</strong> ajustas la intensidad del chorro; el <strong>depósito de 1200 ml</strong> permite sesiones largas sin rellenar y en <strong>15 segundos</strong> ya estás listo.": "Ar <strong>sešiem līmeņiem</strong> regulējat tvaika intensitāti; <strong>1200 ml tvertne</strong> ļauj ilgi strādāt bez uzpildes — <strong>15 sekundēs</strong> esat gatavs.",
    "Depósito de 1200 ml y 6 niveles — trabajas mucho tiempo sin pausas": "Tvertne 1200 ml un 6 līmeņi — ilgs darbs bez pārtraukumiem",
    "<strong>El generoso depósito de 1200 ml</strong> reduce los rellenos, mientras <strong>los seis niveles de vapor</strong> pasan de lo delicado a la suciedad más dura.": "<strong>Plaša 1200 ml tvertne</strong> samazina uzpildes, bet <strong>seši tvaika līmeņi</strong> iet no smalkiem līdz noturīgiem netīrumiem.",
    "Zerovex™ ofrece 6 niveles para adaptar la potencia al tipo de suciedad y superficie.": "Zerovex™ piedāvā 6 līmeņus, lai pielāgotu jaudu netīrumu un virsmas veidam.",
    "Zerovex™: limpiador de vapor multifunción de 2500 W, depósito de 1200 ml, 6 niveles de vapor. Pago contra reembolso y envío gratis.": "Zerovex™: 2500 W daudzfunkciju tvaika tīrītājs, 1200 ml tvertne, 6 tvaika līmeņi. Apmaksa piegādes brīdī un bezmaksas piegāde.",
    "✔ 6 niveles de vapor": "✔ 6 tvaika līmeņi",
    "✔ Calentamiento en 15 segundos": "✔ Uzsildīšana 15 sekundēs",
    "Entrega cómoda en toda España": "Ērta piegāde visā Latvijā",
}

for k, v in PATCHES.items():
    data[k] = v

path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("patched lv.json")
