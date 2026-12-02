#!/usr/bin/env python3
import json
from pathlib import Path

path = Path(__file__).resolve().parent / "hu.json"
data = json.loads(path.read_text(encoding="utf-8"))

PATCHES = {
    "2500 W, seis niveles de vapor y listo en solo 15 segundos": "2500 W, hat gőzszint és mindössze 15 másodperc alatt kész",
    '<span class="hl">Zerovex™</span> es un limpiador de vapor multifunción de <strong>2500 W</strong>, listo en <strong>15 segundos</strong> con <strong>6 niveles de vapor</strong>. Elimina grasa incrustada, suciedad persistente y manchas en cocina, azulejos, baño, muebles y superficies compatibles con vapor.': '<span class="hl">Zerovex™</span> egy <strong>2500 W</strong> teljesítményű többfunkciós gőztisztító, <strong>15 másodperc</strong> alatt használatra kész, <strong>6 gőzszinttel</strong>. Eltávolítja a makacs zsírt, szennyeződést és foltokat a konyhában, csempén, fürdőben, bútorokon és gőzbarát felületeken.',
    '<span class="tag">1200 ml</span><span class="tag">6 niveles</span><span class="tag">Relleno rápido</span><span class="tag">Diseño compacto</span>': '<span class="tag">1200 ml</span><span class="tag">6 szint</span><span class="tag">Gyors feltöltés</span><span class="tag">Kompakt kialakítás</span>',
    '<span class="tag">2500 W</span><span class="tag">6 niveles</span><span class="tag">15 segundos</span><span class="tag">Depósito 1200 ml</span>': '<span class="tag">2500 W</span><span class="tag">6 szint</span><span class="tag">15 másodperc</span><span class="tag">1200 ml tartály</span>',
    "Con <strong>seis niveles seleccionables</strong> ajustas la intensidad del chorro; el <strong>depósito de 1200 ml</strong> permite sesiones largas sin rellenar y en <strong>15 segundos</strong> ya estás listo.": "<strong>Hat választható szinttel</strong> állítod a gőz erősségét; a <strong>1200 ml-es tartály</strong> hosszú munkameneteket tesz lehetővé, és <strong>15 másodperc</strong> alatt kész.",
    "Depósito de 1200 ml y 6 niveles — trabajas mucho tiempo sin pausas": "1200 ml tartály és 6 szint — hosszan dolgozhatsz szünetek nélkül",
    "<strong>El generoso depósito de 1200 ml</strong> reduce los rellenos, mientras <strong>los seis niveles de vapor</strong> pasan de lo delicado a la suciedad más dura.": "A <strong>nagy 1200 ml-es tartály</strong> kevesebb utántöltést igényel, a <strong>hat gőzszint</strong> pedig a finomtól a makacs szennyeződésig skáláz.",
    "Zerovex™ ofrece 6 niveles para adaptar la potencia al tipo de suciedad y superficie.": "A Zerovex™ 6 szintet kínál a teljesítmény szennyeződéshez és felülethez igazítására.",
    "Zerovex™: limpiador de vapor multifunción de 2500 W, depósito de 1200 ml, 6 niveles de vapor. Pago contra reembolso y envío gratis.": "Zerovex™: 2500 W többfunkciós gőztisztító, 1200 ml tartály, 6 gőzszint. Utánvétes fizetés és ingyenes szállítás.",
    "✔ 6 niveles de vapor": "✔ 6 gőzszint",
    "✔ Calentamiento en 15 segundos": "✔ Felfűtés 15 másodperc alatt",
    "Entrega cómoda en toda España": "Kényelmes kiszállítás egész Magyarországon",
}

for k, v in PATCHES.items():
    data[k] = v

path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("patched hu.json")
