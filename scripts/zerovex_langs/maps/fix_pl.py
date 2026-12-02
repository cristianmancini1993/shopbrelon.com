#!/usr/bin/env python3
import json
from pathlib import Path

path = Path(__file__).resolve().parent / "pl.json"
data = json.loads(path.read_text(encoding="utf-8"))

PATCHES = {
    "2500 W, seis niveles de vapor y listo en solo 15 segundos": "2500 W, sześć poziomów pary i gotowy w zaledwie 15 sekund",
    '<span class="hl">Zerovex™</span> es un limpiador de vapor multifunción de <strong>2500 W</strong>, listo en <strong>15 segundos</strong> con <strong>6 niveles de vapor</strong>. Elimina grasa incrustada, suciedad persistente y manchas en cocina, azulejos, baño, muebles y superficies compatibles con vapor.': '<span class="hl">Zerovex™</span> to wielofunkcyjny odkurzacz parowy <strong>2500 W</strong>, gotowy w <strong>15 sekund</strong> z <strong>6 poziomami pary</strong>. Usuwa uporczywy tłuszcz, brud i plamy z kuchni, płytek, łazienek, mebli i powierzchni odpornych na parę.',
    '<span class="tag">1200 ml</span><span class="tag">6 niveles</span><span class="tag">Relleno rápido</span><span class="tag">Diseño compacto</span>': '<span class="tag">1200 ml</span><span class="tag">6 poziomów</span><span class="tag">Szybkie napełnianie</span><span class="tag">Kompaktowa budowa</span>',
    '<span class="tag">2500 W</span><span class="tag">6 niveles</span><span class="tag">15 segundos</span><span class="tag">Depósito 1200 ml</span>': '<span class="tag">2500 W</span><span class="tag">6 poziomów</span><span class="tag">15 sekund</span><span class="tag">Zbiornik 1200 ml</span>',
    "Con <strong>seis niveles seleccionables</strong> ajustas la intensidad del chorro; el <strong>depósito de 1200 ml</strong> permite sesiones largas sin rellenar y en <strong>15 segundos</strong> ya estás listo.": "Dzięki <strong>sześciu poziomom</strong> regulujesz intensywność strumienia; <strong>zbiornik 1200 ml</strong> pozwala na długą pracę bez uzupełniania — w <strong>15 sekund</strong> jesteś gotowy.",
    "Depósito de 1200 ml y 6 niveles — trabajas mucho tiempo sin pausas": "Zbiornik 1200 ml i 6 poziomów — długa praca bez przerw",
    "<strong>El generoso depósito de 1200 ml</strong> reduce los rellenos, mientras <strong>los seis niveles de vapor</strong> pasan de lo delicado a la suciedad más dura.": "<strong>Pojemny zbiornik 1200 ml</strong> ogranicza uzupełnianie, a <strong>sześć poziomów pary</strong> pozwala od delikatnych po najtrudniejsze zabrudzenia.",
    "Zerovex™ ofrece 6 niveles para adaptar la potencia al tipo de suciedad y superficie.": "Zerovex™ oferuje 6 poziomów, aby dopasować moc do rodzaju zabrudzenia i powierzchni.",
    "Zerovex™: limpiador de vapor multifunción de 2500 W, depósito de 1200 ml, 6 niveles de vapor. Pago contra reembolso y envío gratis.": "Zerovex™: wielofunkcyjny odkurzacz parowy 2500 W, zbiornik 1200 ml, 6 poziomów pary. Płatność przy odbiorze i bezpłatna wysyłka.",
    "✔ 6 niveles de vapor": "✔ 6 poziomów pary",
    "✔ Calentamiento en 15 segundos": "✔ Nagrzewanie w 15 sekund",
    "Entrega cómoda en toda España": "Wygodna dostawa w całej Polsce",
}

for k, v in PATCHES.items():
    data[k] = v

path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("patched pl.json")
