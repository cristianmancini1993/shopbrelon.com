# -*- coding: utf-8 -*-
"""Native Thermoris™ landing copy: DE, ES, PL, PT (CS/IT structure)."""
from __future__ import annotations

from thermoris_langs.pack_defs._table_builder import _reviews, build_table

_REV1 = (
    "«Ich suchte ein Gerät für alle Jahreszeiten. Der Raum heizt oder kühlt schnell, "
    "vom Telefon steuere ich alles. Wir nutzen es fast täglich.»"
)
_REV2 = (
    "«Zuerst fürs Schlafzimmer, jetzt in allen Räumen. Praktisch: kühlt, heizt und entfernt "
    "überschüssige Feuchtigkeit. Sehr einfach.»"
)
_REV3 = (
    "«Zu Hause oft Feuchtigkeit — die Entfeuchtung ist super. Die Luft ist angenehmer, "
    "vom Telefon steuere ich es leicht. Zufrieden mit dem Kauf.»"
)

DE = build_table(
    title="Thermoris™ — 4-in-1-Klimasystem | −50 % nur heute",
    submitting="Wird gesendet...",
    cookie_text=(
        "Wir verwenden technische Cookies und Cookies von Drittanbietern, "
        "um Ihre Erfahrung zu verbessern und für Analysen."
    ),
    cookie_accept="Annehmen",
    cookie_learn="Mehr erfahren",
    topbar="🔥 NUR HEUTE: −50 % + KOSTENLOSE LIEFERUNG — ZAHLUNG PER NACHNAHME 🔥",
    rating="<strong>4,8/5</strong> — Über <strong>10.000 zufriedene Kunden</strong>",
    gift_strip="🌡️ Intelligente Regelung + 🌬️ Mehrstufige Filterung + ⚡ Klasse A+++",
    h1="HEIZEN SIE BIS 90 M² IN 10 MINUTEN UND SPAREN SIE BEIM HEIZEN!",
    lead=(
        '<p class="lead"><strong>Thermoris™</strong> heizt Räume bis 90 m² schnell auf und regelt die Leistung '
        "automatisch — ohne Energie zu verschwenden! Klasse <strong>A+++</strong> — maximale Effizienz bei "
        "minimalem Verbrauch. Im Sommer kühlt, entfeuchtet und reinigt es die Luft. "
        "4 Funktionen in einem — ohne Außengerät und aufwendige Montage!</p>"
    ),
    hero_alt="Thermoris™ — 4-in-1-Klimasystem für Zuhause",
    cta_hero="ICH WILL THERMORIS™ SOFORT →",
    form_note_hero="🔒 Keine Vorauszahlung · Keine Karte · Zahlung nur bei Lieferung",
    feat1_h="Lieferung in 24–48 Stunden",
    feat1_p="Schneller Versand in ganz Deutschland",
    feat2_h="Zahlung per Nachnahme",
    feat2_p="Sie zahlen erst bei Erhalt der Ware",
    feat3_h="2 Jahre Garantie",
    feat3_p="Offizieller Service-Schutz",
    feat4_h="Rückgabe innerhalb von 30 Tagen",
    feat4_p="Einfache und kostenlose Erstattung.",
    countdown_label="⏰ 50 % RABATT ENDET IN",
    cd_h="Std",
    cd_m="Min",
    cd_s="Sek",
    stock_left='<span class="left">Verfügbarkeit:</span>',
    stock_right='<span class="right">Letzte Stücke zum Aktionspreis</span>',
    live_html="<strong>41 Personen</strong> sehen sich Thermoris™ gerade an",
    live_js="el.innerHTML = '<strong>' + count + ' Personen</strong> sehen sich Thermoris™ gerade an';",
    order_h2="Thermoris™ zum Sonderpreis reservieren",
    order_sub=(
        "Füllen Sie das Formular aus: Ein Mitarbeiter ruft an, bestätigt die Bestellung "
        "und vereinbart die Lieferung."
    ),
    label_name="Vor- und Nachname*",
    label_phone="Telefon*",
    label_address="Lieferadresse*",
    form_note_order="🔒 Keine Vorauszahlung · Lieferung 24–48 Std. · Nachnahme",
    cta_order="THERMORIS™ MIT −50 % BESTELLEN →",
    why1_eye="01 — A+++-Effizienz mit bis zu 93 % Energieersparnis",
    why1_h3="Komfort in 10 Minuten, mit weniger Verlusten",
    why1_tags=(
        '<span class="tag">Klasse A+++</span><span class="tag">Intelligente Regelung</span>'
        '<span class="tag">Stabile Temperatur</span>'
    ),
    why1_p1=(
        "Thermoris™ moduliert die Leistung selbst und erreicht die gewünschte Temperatur in wenigen Minuten, "
        "ohne dauernd auf Maximum zu laufen."
    ),
    why1_p2="<strong>Ideale Temperatur in 10 Minuten. Stabiles Klima. Geringerer Verbrauch.</strong>",
    why1_p3="Hält Ihre Einstellungen den ganzen Tag, mit nur der nötigen Energie.",
    why1_alt="Thermoris™ Energieklasse A+++",
    why2_eye="02 — Lösung fürs ganze Jahr, jede Jahreszeit",
    why2_h3="Vier Funktionen in einem Gerät",
    why2_tags=(
        '<span class="tag">Kühlen</span><span class="tag">Heizen</span>'
        '<span class="tag">Entfeuchten</span><span class="tag">Luftreinigung</span>'
    ),
    why2_p1="Ein 4-in-1-System, das kühlt, heizt, entfeuchtet und die Luft das ganze Jahr reinigt.",
    why2_p2="<strong>Thermischer Komfort in 10 Minuten — Feuchtigkeit und Luftqualität unter Kontrolle.</strong>",
    why2_p3="Ersetzt mehrere Geräte und passt sich den Raumbedingungen an.",
    why2_alt="Thermoris™ — 4 Betriebsmodi",
    why3_eye="03 — Gesündere Umgebung ohne Staub, Pollen und Gerüche",
    why3_h3="Mehrstufige Filterung für täglichen Komfort",
    why3_tags=(
        '<span class="tag">HEPA H13</span><span class="tag">Aktivkohle</span>'
        '<span class="tag">Bis 99,8 % Verunreinigungen</span>'
    ),
    why3_p1=(
        "Thermoris™ steuert das Klima und reinigt die Luft: Vorfilter fängt Staub, Haare und Pollen; "
        "HEPA H13 feine Partikel und PM2.5; Aktivkohle reduziert Rauch und Gerüche."
    ),
    why3_p2="Mit einem Gerät harmonieren Sie <strong>Temperatur, Feuchtigkeit und Luftqualität</strong>.",
    why3_p3="Thermoris™ macht Zuhause angenehmer — ohne viele Extra-Geräte.",
    why3_alt="Thermoris™ — mehrstufige Filterung",
    compare_label="Schneller Vergleich",
    compare_h2="WARUM THERMORIS™ MEHRERE GERÄTE AUF EINMAL ERSETZT",
    compare_th_old="Klassische Klimaanlage",
    reviews_h2="VON UNSEREN KUNDEN EMPFOHLEN",
    reviews_sub="Hervorragende Bewertung: 4,8/5 aus über 2.476 verifizierten Rezensionen",
    **_reviews(
        _REV1,
        _REV2,
        _REV3,
        "Berlin",
        "München",
        "Hamburg",
        "verifizierter Kauf",
        "Thermoris™ Bewertung —",
    ),
    kit_eye='<span class="eyebrow">Im Paket.</span>',
    kit_h2="THERMORIS™ — EIN GERÄT STATT VIER",
    kit_h3="Komplettes Thermoris™-Set im Angebot",
    kit_alt="Komplettes Thermoris™-Set im Angebot",
    kit_promo1="KÜHLEN + HEIZEN + ENTFEUCHTEN + LUFTREINIGUNG",
    kit_promo2="4 FUNKTIONEN. 1 THERMORIS™. KOMFORT IN JEDER JAHRESZEIT.",
    kit_promo_accent_tpl="−50 % NUR HEUTE",
    faq_h2="HÄUFIGE FRAGEN",
    footer_blurb="Nützliche Produkte für den Alltag, Lieferung in 24–48 Stunden per Nachnahme.",
    footer_ai=(
        "Einige Bilder auf dieser Seite wurden mit KI erstellt oder bearbeitet und dienen nur zur Illustration. "
        "Sie spiegeln möglicherweise nicht exakt Aussehen, Maße, Farben, Eigenschaften oder Leistung des Produkts."
    ),
    footer_info_h='<h4 class="site-footer__heading">Informationen</h4>',
    footer_contact_h='<h4 class="site-footer__heading">Kontakt</h4>',
    footer_rights="— Alle Rechte vorbehalten.",
)

_ES_REV1 = (
    "«Buscaba un aparato para todas las estaciones. La habitación se calienta o enfría rápido "
    "y desde el móvil lo controlo todo. Lo usamos casi a diario.»"
)
_ES_REV2 = (
    "«Primero para el dormitorio, ahora en todas las habitaciones. Muy práctico: enfría, calienta "
    "y elimina la humedad sobrante. Muy sencillo.»"
)
_ES_REV3 = (
    "«En casa hay mucha humedad; la deshumidificación va genial. El aire es más agradable "
    "y desde el móvil lo controlo fácil. Contento con la compra.»"
)

ES = build_table(
    title="Thermoris™ — Sistema climático 4 en 1 | −50 % solo hoy",
    submitting="Enviando...",
    cookie_text=(
        "Usamos cookies técnicas y de terceros para mejorar su experiencia y para análisis."
    ),
    cookie_accept="Aceptar",
    cookie_learn="Saber más",
    topbar="🔥 SOLO HOY: −50 % + ENVÍO GRATIS — PAGO CONTRA REEMBOLSO 🔥",
    rating="<strong>4,8/5</strong> — Más de <strong>10.000 clientes satisfechos</strong>",
    gift_strip="🌡️ Regulación inteligente + 🌬️ Filtración multinivel + ⚡ Clase A+++",
    h1="¡CALIENTA HASTA 90 M² EN 10 MINUTOS Y AHORRA EN LA CALEFACCIÓN!",
    lead=(
        '<p class="lead"><strong>Thermoris™</strong> calienta espacios hasta 90 m² rápidamente y regula la potencia '
        "automáticamente para no malgastar energía. Clase <strong>A+++</strong> — máxima eficiencia con consumo mínimo. "
        "En verano enfría, deshumidifica y purifica el aire. 4 funciones en uno — sin unidad exterior ni montaje complejo.</p>"
    ),
    hero_alt="Thermoris™ — sistema climático 4 en 1 para el hogar",
    cta_hero="QUIERO THERMORIS™ AHORA →",
    form_note_hero="🔒 Sin pago por adelantado · Sin tarjeta · Paga solo en la entrega",
    feat1_h="Entrega en 24–48 horas",
    feat1_p="Envío rápido en toda España",
    feat2_h="Pago contra reembolso",
    feat2_p="Paga solo cuando recibas el producto",
    feat3_h="Garantía de 2 años",
    feat3_p="Cobertura oficial de servicio",
    feat4_h="Devolución en 30 días",
    feat4_p="Reembolso sencillo y gratuito.",
    countdown_label="⏰ EL 50 % DE DESCUENTO TERMINA EN",
    cd_h="H",
    cd_m="Min",
    cd_s="Seg",
    stock_left='<span class="left">Disponibilidad:</span>',
    stock_right='<span class="right">Últimas unidades a precio promocional</span>',
    live_html="<strong>41 personas</strong> están viendo Thermoris™ ahora",
    live_js="el.innerHTML = '<strong>' + count + ' personas</strong> están viendo Thermoris™ ahora';",
    order_h2="Reserva Thermoris™ a precio reducido",
    order_sub=(
        "Rellena el formulario: un operador te llamará para confirmar el pedido y la entrega."
    ),
    label_name="Nombre y apellidos*",
    label_phone="Teléfono*",
    label_address="Dirección de entrega*",
    form_note_order="🔒 Sin anticipo · Entrega 24–48 h · Contra reembolso",
    cta_order="PEDIR THERMORIS™ CON −50 % →",
    why1_eye="01 — Eficiencia A+++ con ahorro de hasta un 93 % de energía",
    why1_h3="Confort en 10 minutos, con menos pérdidas",
    why1_tags=(
        '<span class="tag">Clase A+++</span><span class="tag">Regulación inteligente</span>'
        '<span class="tag">Temperatura estable</span>'
    ),
    why1_p1=(
        "Thermoris™ modula la potencia solo y alcanza la temperatura deseada en pocos minutos, "
        "sin funcionar siempre al máximo."
    ),
    why1_p2="<strong>Temperatura ideal en 10 minutos. Clima estable. Menor consumo.</strong>",
    why1_p3="Mantiene los ajustes todo el día, usando solo la energía necesaria.",
    why1_alt="Thermoris™ clase energética A+++",
    why2_eye="02 — Solución todo el año, en cada estación",
    why2_h3="Cuatro funciones en una unidad",
    why2_tags=(
        '<span class="tag">Refrigeración</span><span class="tag">Calefacción</span>'
        '<span class="tag">Deshumidificación</span><span class="tag">Purificación</span>'
    ),
    why2_p1="Un sistema 4 en 1 que enfría, calienta, deshumidifica y purifica el aire todo el año.",
    why2_p2="<strong>Confort térmico en 10 minutos — humedad y calidad del aire bajo control.</strong>",
    why2_p3="Sustituye varios aparatos y se adapta a las condiciones de la habitación.",
    why2_alt="Thermoris™ — 4 modos de funcionamiento",
    why3_eye="03 — Entorno más saludable sin polvo, polen ni olores",
    why3_h3="Filtración multinivel para el bienestar diario",
    why3_tags=(
        '<span class="tag">HEPA H13</span><span class="tag">Carbón activo</span>'
        '<span class="tag">Hasta 99,8 % de impurezas</span>'
    ),
    why3_p1=(
        "Thermoris™ gestiona el clima y purifica el aire: el prefiltro retiene polvo, pelo y polen; "
        "HEPA H13 partículas finas y PM2.5; el carbón activo reduce humo y olores."
    ),
    why3_p2="Con un solo aparato coordina <strong>temperatura, humedad y calidad del aire</strong>.",
    why3_p3="Thermoris™ hace el hogar más cómodo sin llenarlo de dispositivos extra.",
    why3_alt="Thermoris™ — filtración multinivel",
    compare_label="Comparación rápida",
    compare_h2="POR QUÉ THERMORIS™ SUSTITUYE A VARIOS APARATOS A LA VEZ",
    compare_th_old="Aire acondicionado tradicional",
    reviews_h2="RECOMENDADO POR NUESTROS CLIENTES",
    reviews_sub="Valoración excelente: 4,8/5 de más de 2.476 reseñas verificadas",
    **_reviews(
        _ES_REV1,
        _ES_REV2,
        _ES_REV3,
        "Madrid",
        "Barcelona",
        "Valencia",
        "compra verificada",
        "Reseña Thermoris™ —",
    ),
    kit_eye='<span class="eyebrow">En la caja.</span>',
    kit_h2="THERMORIS™ — UN DISPOSITIVO EN LUGAR DE CUATRO",
    kit_h3="Kit completo Thermoris™ en promoción",
    kit_alt="Kit completo Thermoris™ en promoción",
    kit_promo1="REFRIGERACIÓN + CALEFACCIÓN + DESHUMIDIFICACIÓN + PURIFICACIÓN DEL AIRE",
    kit_promo2="4 FUNCIONES. 1 THERMORIS™. CONFORT EN CADA ESTACIÓN.",
    kit_promo_accent_tpl="−50 % SOLO HOY",
    faq_h2="PREGUNTAS FRECUENTES",
    footer_blurb="Productos útiles para el día a día, entrega en 24–48 horas con contra reembolso.",
    footer_ai=(
        "Algunas imágenes de esta página se generaron o editaron con IA y son solo ilustrativas. "
        "Pueden no reflejar fielmente el aspecto, tamaño, colores, características o rendimiento del producto."
    ),
    footer_info_h='<h4 class="site-footer__heading">Información</h4>',
    footer_contact_h='<h4 class="site-footer__heading">Contacto</h4>',
    footer_rights="— Todos los derechos reservados.",
)

_PL_REV1 = (
    "«Szukałem jednego urządzenia na wszystkie pory roku. Pokój szybko się grzeje lub chłodzi, "
    "a z telefonu steruję wszystkim. Używamy go prawie codziennie.»"
)
_PL_REV2 = (
    "«Najpierw do sypialni, teraz we wszystkich pokojach. Praktyczne: chłodzi, grzeje "
    "i usuwa nadmiar wilgoci. Bardzo proste.»"
)
_PL_REV3 = (
    "«W domu często wilgoć — osuszanie działa świetnie. Powietrze przyjemniejsze, "
    "z telefonu łatwo steruję. Zadowolony z zakupu.»"
)

PL = build_table(
    title="Thermoris™ — System klimatyczny 4 w 1 | −50 % tylko dziś",
    submitting="Wysyłanie...",
    cookie_text=(
        "Używamy plików cookie technicznych i podmiotów trzecich, aby poprawić doświadczenie i analizę."
    ),
    cookie_accept="Akceptuję",
    cookie_learn="Dowiedz się więcej",
    topbar="🔥 TYLKO DZIŚ: −50 % + DARMOWA DOSTAWA — PŁATNOŚĆ PRZY ODBIORZE 🔥",
    rating="<strong>4,8/5</strong> — Ponad <strong>10 000 zadowolonych klientów</strong>",
    gift_strip="🌡️ Inteligentna regulacja + 🌬️ Wielopoziomowa filtracja + ⚡ Klasa A+++",
    h1="OGRZEJ DO 90 M² W 10 MINUT I OSZCZĘDZAJ NA OGRZEWANIU!",
    lead=(
        '<p class="lead"><strong>Thermoris™</strong> szybko ogrzewa przestrzenie do 90 m² i automatycznie reguluje moc, '
        "by nie marnować energii! Klasa <strong>A+++</strong> — maksymalna sprawność przy minimalnym zużyciu. "
        "Latem chłodzi, osusza i oczyszcza powietrze. 4 funkcje w jednym — bez jednostki zewnętrznej i skomplowanego montażu.</p>"
    ),
    hero_alt="Thermoris™ — system klimatyczny 4 w 1 do domu",
    cta_hero="CHCĘ THERMORIS™ TERAZ →",
    form_note_hero="🔒 Bez przedpłaty · Bez karty · Płacisz przy odbiorze",
    feat1_h="Dostawa w 24–48 godzin",
    feat1_p="Szybka wysyłka w całej Polsce",
    feat2_h="Płatność przy odbiorze",
    feat2_p="Płacisz dopiero po otrzymaniu produktu",
    feat3_h="Gwarancja 2 lata",
    feat3_p="Oficjalna obsługa serwisowa",
    feat4_h="Zwrot w ciągu 30 dni",
    feat4_p="Prosty i bezpłatny zwrot.",
    countdown_label="⏰ ZNIŻKA 50 % KOŃCZY SIĘ ZA",
    cd_h="Godz",
    cd_m="Min",
    cd_s="Sek",
    stock_left='<span class="left">Dostępność:</span>',
    stock_right='<span class="right">Ostatnie sztuki w cenie promocyjnej</span>',
    live_html="<strong>41 osób</strong> ogląda teraz Thermoris™",
    live_js="el.innerHTML = '<strong>' + count + ' osób</strong> ogląda teraz Thermoris™';",
    order_h2="Zarezerwuj Thermoris™ w promocyjnej cenie",
    order_sub="Wypełnij formularz: operator zadzwoni, potwierdzi zamówienie i ustali dostawę.",
    label_name="Imię i nazwisko*",
    label_phone="Telefon*",
    label_address="Adres dostawy*",
    form_note_order="🔒 Bez przedpłaty · Dostawa 24–48 h · Płatność przy odbiorze",
    cta_order="ZAMÓW THERMORIS™ Z −50 % →",
    why1_eye="01 — Sprawność A+++ z oszczędnością do 93 % energii",
    why1_h3="Komfort w 10 minut, mniejsze straty",
    why1_tags=(
        '<span class="tag">Klasa A+++</span><span class="tag">Inteligentna regulacja</span>'
        '<span class="tag">Stabilna temperatura</span>'
    ),
    why1_p1=(
        "Thermoris™ sam moduluje moc i w kilka minut osiąga ustawioną temperaturę, "
        "nie pracując stale na maksimum."
    ),
    why1_p2="<strong>Idealna temperatura w 10 minut. Stały klimat. Niższe zużycie.</strong>",
    why1_p3="Utrzymuje wybrane ustawienia przez cały dzień, zużywając tylko potrzebną energię.",
    why1_alt="Thermoris™ klasa energetyczna A+++",
    why2_eye="02 — Rozwiązanie na cały rok, każdą porę",
    why2_h3="Cztery funkcje w jednej jednostce",
    why2_tags=(
        '<span class="tag">Chłodzenie</span><span class="tag">Ogrzewanie</span>'
        '<span class="tag">Osuszanie</span><span class="tag">Oczyszczanie powietrza</span>'
    ),
    why2_p1="Jeden system 4 w 1, który chłodzi, grzeje, osusza i oczyszcza powietrze przez cały rok.",
    why2_p2="<strong>Komfort cieplny w 10 minut — wilgotność i jakość powietrza pod kontrolą.</strong>",
    why2_p3="Zastępuje wiele urządzeń i dostosowuje się do warunków w pomieszczeniu.",
    why2_alt="Thermoris™ — 4 tryby pracy",
    why3_eye="03 — Zdrowsze otoczenie bez kurzu, pyłków i zapachów",
    why3_h3="Wielopoziomowa filtracja na co dzień",
    why3_tags=(
        '<span class="tag">HEPA H13</span><span class="tag">Węgiel aktywny</span>'
        '<span class="tag">Do 99,8 % zanieczyszczeń</span>'
    ),
    why3_p1=(
        "Thermoris™ zarządza klimatem i oczyszcza powietrze: prefiltor zatrzymuje kurz, sierść i pyłki; "
        "HEPA H13 drobne cząstki i PM2.5; węgiel aktywny redukuje dym i zapachy."
    ),
    why3_p2="Jednym urządzeniem harmonizujesz <strong>temperaturę, wilgotność i jakość powietrza</strong>.",
    why3_p3="Thermoris™ czyni dom wygodniejszym bez wielu dodatkowych sprzętów.",
    why3_alt="Thermoris™ — wielopoziomowa filtracja",
    compare_label="Szybkie porównanie",
    compare_h2="DLACZEGO THERMORIS™ ZASTĘPUJE WIELE URZĄDZEŃ NARAZ",
    compare_th_old="Tradycyjna klimatyzacja",
    reviews_h2="POLECAJĄ NASI KLIENCI",
    reviews_sub="Doskonała ocena: 4,8/5 z ponad 2 476 zweryfikowanych opinii",
    **_reviews(
        _PL_REV1,
        _PL_REV2,
        _PL_REV3,
        "Warszawa",
        "Kraków",
        "Wrocław",
        "zweryfikowany zakup",
        "Opinia Thermoris™ —",
    ),
    kit_eye='<span class="eyebrow">W zestawie.</span>',
    kit_h2="THERMORIS™ — JEDNO URZĄDZENIE ZAMIAST CZTERECH",
    kit_h3="Kompletny zestaw Thermoris™ w promocji",
    kit_alt="Kompletny zestaw Thermoris™ w promocji",
    kit_promo1="CHŁODZENIE + OGRZEWANIE + OSUSZANIE + OCZYSZCZANIE POWIETRZA",
    kit_promo2="4 FUNKCJE. 1 THERMORIS™. KOMFORT W KAŻDYM SEZONIE.",
    kit_promo_accent_tpl="−50 % TYLKO DZIŚ",
    faq_h2="NAJCZĘSTSZE PYTANIA",
    footer_blurb="Przydatne produkty na co dzień, dostawa w 24–48 h z płatnością przy odbiorze.",
    footer_ai=(
        "Niektóre zdjęcia na tej stronie zostały wygenerowane lub zmienione przy użyciu AI i służą wyłącznie do ilustracji. "
        "Mogą nie odzwierciedlać dokładnie wyglądu, wymiarów, kolorów, cech lub wydajności produktu."
    ),
    footer_info_h='<h4 class="site-footer__heading">Informacje</h4>',
    footer_contact_h='<h4 class="site-footer__heading">Kontakt</h4>',
    footer_rights="— Wszelkie prawa zastrzeżone.",
)

_PT_REV1 = (
    "«Procurava um aparelho para todas as estações. O quarto aquece ou arrefece depressa "
    "e pelo telemóvel controlo tudo. Usamo-lo quase todos os dias.»"
)
_PT_REV2 = (
    "«Primeiro para o quarto, agora em todas as divisões. Prático: arrefece, aquece "
    "e remove o excesso de humidade. Muito simples.»"
)
_PT_REV3 = (
    "«Em casa há muita humidade — a desumidificação é ótima. O ar fica mais agradável "
    "e controlo tudo pelo telemóvel. Compra de que estou satisfeito.»"
)

PT = build_table(
    title="Thermoris™ — Sistema climático 4 em 1 | −50 % só hoje",
    submitting="A enviar...",
    cookie_text=(
        "Utilizamos cookies técnicos e de terceiros para melhorar a sua experiência e para análise."
    ),
    cookie_accept="Aceitar",
    cookie_learn="Saber mais",
    topbar="🔥 SÓ HOJE: −50 % + ENVIO GRÁTIS — PAGAMENTO NA ENTREGA 🔥",
    rating="<strong>4,8/5</strong> — Mais de <strong>10 000 clientes satisfeitos</strong>",
    gift_strip="🌡️ Regulação inteligente + 🌬️ Filtração multinível + ⚡ Classe A+++",
    h1="AQUEÇA ATÉ 90 M² EM 10 MINUTOS E POUPE NO AQUECIMENTO!",
    lead=(
        '<p class="lead"><strong>Thermoris™</strong> aquece rapidamente espaços até 90 m² e regula a potência '
        "automaticamente para não desperdiçar energia! Classe <strong>A+++</strong> — máxima eficiência com consumo mínimo. "
        "No verão arrefece, desumidifica e purifica o ar. 4 funções num só — sem unidade exterior nem montagem complexa.</p>"
    ),
    hero_alt="Thermoris™ — sistema climático 4 em 1 para casa",
    cta_hero="QUERO O THERMORIS™ JÁ →",
    form_note_hero="🔒 Sem pagamento antecipado · Sem cartão · Paga só na entrega",
    feat1_h="Entrega em 24–48 horas",
    feat1_p="Envio rápido em todo Portugal",
    feat2_h="Pagamento na entrega",
    feat2_p="Paga só quando recebe o produto",
    feat3_h="Garantia de 2 anos",
    feat3_p="Cobertura oficial de assistência",
    feat4_h="Devolução em 30 dias",
    feat4_p="Reembolso simples e gratuito.",
    countdown_label="⏰ O DESCONTO DE 50 % TERMINA EM",
    cd_h="H",
    cd_m="Min",
    cd_s="Seg",
    stock_left='<span class="left">Disponibilidade:</span>',
    stock_right='<span class="right">Últimas unidades a preço promocional</span>',
    live_html="<strong>41 pessoas</strong> estão a ver o Thermoris™ agora",
    live_js="el.innerHTML = '<strong>' + count + ' pessoas</strong> estão a ver o Thermoris™ agora';",
    order_h2="Reserve o Thermoris™ a preço promocional",
    order_sub="Preencha o formulário: um operador ligará para confirmar a encomenda e a entrega.",
    label_name="Nome e apelido*",
    label_phone="Telefone*",
    label_address="Morada de entrega*",
    form_note_order="🔒 Sem antecipação · Entrega 24–48 h · Pagamento na entrega",
    cta_order="ENCOMENDAR THERMORIS™ COM −50 % →",
    why1_eye="01 — Eficiência A+++ com poupança até 93 % de energia",
    why1_h3="Conforto em 10 minutos, com menos perdas",
    why1_tags=(
        '<span class="tag">Classe A+++</span><span class="tag">Regulação inteligente</span>'
        '<span class="tag">Temperatura estável</span>'
    ),
    why1_p1=(
        "O Thermoris™ modula a potência sozinho e atinge a temperatura definida em poucos minutos, "
        "sem funcionar sempre no máximo."
    ),
    why1_p2="<strong>Temperatura ideal em 10 minutos. Clima estável. Menor consumo.</strong>",
    why1_p3="Mantém as definições escolhidas todo o dia, usando só a energia necessária.",
    why1_alt="Thermoris™ classe energética A+++",
    why2_eye="02 — Solução para todo o ano, em cada estação",
    why2_h3="Quatro funções numa única unidade",
    why2_tags=(
        '<span class="tag">Arrefecimento</span><span class="tag">Aquecimento</span>'
        '<span class="tag">Desumidificação</span><span class="tag">Purificação do ar</span>'
    ),
    why2_p1="Um sistema 4 em 1 que arrefece, aquece, desumidifica e purifica o ar durante todo o ano.",
    why2_p2="<strong>Conforto térmico em 10 minutos — humidade e qualidade do ar sob controlo.</strong>",
    why2_p3="Substitui vários aparelhos e adapta-se às condições da divisão.",
    why2_alt="Thermoris™ — 4 modos de funcionamento",
    why3_eye="03 — Ambiente mais saudável sem pó, pólen e odores",
    why3_h3="Filtração multinível para o bem-estar diário",
    why3_tags=(
        '<span class="tag">HEPA H13</span><span class="tag">Carvão ativo</span>'
        '<span class="tag">Até 99,8 % de impurezas</span>'
    ),
    why3_p1=(
        "O Thermoris™ gere o clima e purifica o ar: o pré-filtro retém pó, pêlos e pólen; "
        "HEPA H13 partículas finas e PM2.5; o carvão ativo reduz fumo e odores."
    ),
    why3_p2="Com um aparelho harmoniza <strong>temperatura, humidade e qualidade do ar</strong>.",
    why3_p3="O Thermoris™ torna a casa mais confortável sem vários equipamentos extra.",
    why3_alt="Thermoris™ — filtração multinível",
    compare_label="Comparação rápida",
    compare_h2="PORQUE O THERMORIS™ SUBSTITUI VÁRIOS APARELHOS DE UMA VEZ",
    compare_th_old="Ar condicionado tradicional",
    reviews_h2="RECOMENDADO PELOS NOSSOS CLIENTES",
    reviews_sub="Excelente avaliação: 4,8/5 de mais de 2 476 avaliações verificadas",
    **_reviews(
        _PT_REV1,
        _PT_REV2,
        _PT_REV3,
        "Lisboa",
        "Porto",
        "Braga",
        "compra verificada",
        "Avaliação Thermoris™ —",
    ),
    kit_eye='<span class="eyebrow">Na caixa.</span>',
    kit_h2="THERMORIS™ — UM DISPOSITIVO EM VEZ DE QUATRO",
    kit_h3="Kit completo Thermoris™ em promoção",
    kit_alt="Kit completo Thermoris™ em promoção",
    kit_promo1="ARREFECIMENTO + AQUECIMENTO + DESUMIDIFICAÇÃO + PURIFICAÇÃO DO AR",
    kit_promo2="4 FUNÇÕES. 1 THERMORIS™. CONFORTO EM TODA A ESTAÇÃO.",
    kit_promo_accent_tpl="−50 % SÓ HOJE",
    faq_h2="PERGUNTAS FREQUENTES",
    footer_blurb="Produtos úteis para o dia a dia, entrega em 24–48 horas com pagamento na entrega.",
    footer_ai=(
        "Algumas imagens desta página foram geradas ou editadas com IA e são apenas ilustrativas. "
        "Podem não refletir fielmente o aspeto, dimensões, cores, características ou desempenho do produto."
    ),
    footer_info_h='<h4 class="site-footer__heading">Informação</h4>',
    footer_contact_h='<h4 class="site-footer__heading">Contacto</h4>',
    footer_rights="— Todos os direitos reservados.",
)
