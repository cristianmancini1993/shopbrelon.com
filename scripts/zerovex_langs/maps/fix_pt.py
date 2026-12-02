#!/usr/bin/env python3
import json
from pathlib import Path

path = Path(__file__).resolve().parent / "pt.json"
data = json.loads(path.read_text(encoding="utf-8"))

PATCHES = {
    '<h4 class="site-footer__heading">Contacto</h4>': '<h4 class="site-footer__heading">Contactos</h4>',
    '<span class="tag">2500 W</span><span class="tag">6 niveles</span><span class="tag">15 segundos</span><span class="tag">Depósito 1200 ml</span>': '<span class="tag">2500 W</span><span class="tag">6 níveis</span><span class="tag">15 segundos</span><span class="tag">Depósito 1200 ml</span>',
    '<span class="tag">1200 ml</span><span class="tag">6 niveles</span><span class="tag">Relleno rápido</span><span class="tag">Diseño compacto</span>': '<span class="tag">1200 ml</span><span class="tag">6 níveis</span><span class="tag">Recarga rápida</span><span class="tag">Design compacto</span>',
    "Contacto": "Contactos",
    "Enviando...": "A enviar...",
    "Detergentes": "Detergentes",
    '<span class="hl">Zerovex™</span> es un limpiador de vapor multifunción de <strong>2500 W</strong>, listo en <strong>15 segundos</strong> con <strong>6 niveles de vapor</strong>. Elimina grasa incrustada, suciedad persistente y manchas en cocina, azulejos, baño, muebles y superficies compatibles con vapor.': '<span class="hl">Zerovex™</span> é um limpador a vapor multifunções de <strong>2500 W</strong>, pronto em <strong>15 segundos</strong> com <strong>6 níveis de vapor</strong>. Remove gordura incrustada, sujidade persistente e manchas na cozinha, azulejos, casa de banho, móveis e superfícies compatíveis com vapor.',
    "Depósito de 1200 ml y 6 niveles — trabajas mucho tiempo sin pausas": "Depósito de 1200 ml e 6 níveis — trabalha muito tempo sem pausas",
    "Zerovex™ ofrece 6 niveles para adaptar la potencia al tipo de suciedad y superficie.": "O Zerovex™ oferece 6 níveis para adaptar a potência ao tipo de sujidade e à superfície.",
    "Zerovex™: limpiador de vapor multifunción de 2500 W, depósito de 1200 ml, 6 niveles de vapor. Pago contra reembolso y envío gratis.": "Zerovex™: limpador a vapor multifunções de 2500 W, depósito de 1200 ml, 6 níveis de vapor. Pagamento à cobrança e envio grátis.",
    "✔ 6 niveles de vapor": "✔ 6 níveis de vapor",
    "Zerovex™ — Limpiador de vapor 2500 W | −50% solo hoy": "Zerovex™ — Limpador a vapor 2500 W | −50% só hoje",
    "No. Pagas en efectivo al mensajero cuando Zerovex™ llegue a tu casa. Ten preparados <strong>__PRICE__</strong>.": "Não. Paga em dinheiro ao estafeta quando o Zerovex™ chegar à sua casa. Tenha preparados <strong>__PRICE__</strong>.",
    "Entrega cómoda en toda España": "Entrega cómoda em todo Portugal",
}

for k, v in PATCHES.items():
    if k in data:
        data[k] = v

path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("patched pt.json")
