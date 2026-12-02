# -*- coding: utf-8 -*-
"""Native Thermoris™ landing copy: HR, HU, SI (sl), LV."""
from __future__ import annotations

from thermoris_langs.pack_defs._table_builder import _reviews, build_table

_HR = build_table(
    title="Thermoris™ — Klimatski sustav 4 u 1 | −50 % samo danas",
    submitting="Slanje...",
    cookie_text="Koristimo tehničke kolačiće i kolačiće trećih strana za poboljšanje iskustva i analitiku.",
    cookie_accept="Prihvati",
    cookie_learn="Saznaj više",
    topbar="🔥 SAMO DANAS: −50 % + BESPLATNA DOSTAVA — PLAĆANJE POUZEĆEM 🔥",
    rating="<strong>4,8/5</strong> — Više od <strong>10.000 zadovoljnih kupaca</strong>",
    gift_strip="🌡️ Pametna regulacija + 🌬️ Višestupanjska filtracija + ⚡ Klasa A+++",
    h1="GRIJAJTE DO 90 M² ZA 10 MINUTA I UŠTEDITE NA GRIJANJU!",
    lead=(
        '<p class="lead"><strong>Thermoris™</strong> brzo grije prostore do 90 m² i automatski regulira snagu '
        "bez rasipanja energije! Klasa <strong>A+++</strong> — maksimalna učinkovitost uz minimalnu potrošnju. "
        "Ljeti hladi, odvlažuje i pročišćava zrak. 4 funkcije u jednom — bez vanjske jedinice i složene ugradnje.</p>"
    ),
    hero_alt="Thermoris™ — klimatski sustav 4 u 1 za dom",
    cta_hero="ŽELIM THERMORIS™ ODMAH →",
    form_note_hero="🔒 Bez predujma · Bez kartice · Plaćate tek pri dostavi",
    feat1_h="Dostava u 24–48 sati",
    feat1_p="Brza dostava diljem Hrvatske",
    feat2_h="Plaćanje pouzećem",
    feat2_p="Plaćate tek kad primite proizvod",
    feat3_h="Jamstvo 2 godine",
    feat3_p="Službeno servisno pokriće",
    feat4_h="Povrat u 30 dana",
    feat4_p="Jednostavan i besplatan povrat.",
    countdown_label="⏰ POPUST OD 50 % ZAVRŠAVA ZA",
    cd_h="Sat",
    cd_m="Min",
    cd_s="Sek",
    stock_left='<span class="left">Dostupnost:</span>',
    stock_right='<span class="right">Posljednji komadi po promotivnoj cijeni</span>',
    live_html="<strong>41 osoba</strong> trenutačno gleda Thermoris™",
    live_js="el.innerHTML = '<strong>' + count + ' osoba</strong> trenutačno gleda Thermoris™';",
    order_h2="Rezervirajte Thermoris™ po povoljnijoj cijeni",
    order_sub="Ispunite obrazac: operater će nazvati, potvrditi narudžbu i dogovoriti dostavu.",
    label_name="Ime i prezime*",
    label_phone="Telefon*",
    label_address="Adresa za dostavu*",
    form_note_order="🔒 Bez predujma · Dostava 24–48 h · Pouzeće",
    cta_order="NARUČITE THERMORIS™ S −50 % →",
    why1_eye="01 — Učinkovitost A+++ s uštedom do 93 % energije",
    why1_h3="Udobnost za 10 minuta, manji gubici",
    why1_tags=(
        '<span class="tag">Klasa A+++</span><span class="tag">Pametna regulacija</span>'
        '<span class="tag">Stabilna temperatura</span>'
    ),
    why1_p1=(
        "Thermoris™ sam modulira snagu i za nekoliko minuta postiže zadanu temperaturu, "
        "bez stalnog rada na maksimumu."
    ),
    why1_p2="<strong>Idealna temperatura za 10 minuta. Stabilna klima. Manja potrošnja.</strong>",
    why1_p3="Održava odabrane postavke cijeli dan, koristeći samo potrebnu energiju.",
    why1_alt="Thermoris™ energetska klasa A+++",
    why2_eye="02 — Rješenje cijele godine, svake sezone",
    why2_h3="Četiri funkcije u jednoj jedinici",
    why2_tags=(
        '<span class="tag">Hlađenje</span><span class="tag">Grijanje</span>'
        '<span class="tag">Odvlaživanje</span><span class="tag">Pročišćavanje zraka</span>'
    ),
    why2_p1="Jedan sustav 4 u 1 koji hladi, grije, odvlažuje i pročišćava zrak tijekom cijele godine.",
    why2_p2="<strong>Toplinska udobnost za 10 minuta — vlaga i kvaliteta zraka pod kontrolom.</strong>",
    why2_p3="Zamjenjuje više uređaja i prilagođava se uvjetima u prostoriji.",
    why2_alt="Thermoris™ — 4 načina rada",
    why3_eye="03 — Zdravije okruženje bez prašine, peludi i mirisa",
    why3_h3="Višestupanjska filtracija za svakodnevnu udobnost",
    why3_tags=(
        '<span class="tag">HEPA H13</span><span class="tag">Aktivni ugljen</span>'
        '<span class="tag">Do 99,8 % nečistoća</span>'
    ),
    why3_p1=(
        "Thermoris™ upravlja klimom i pročišćava zrak: predfiltar zadržava prašinu, dlake i pelud; "
        "HEPA H13 fine čestice i PM2.5; aktivni ugljen smanjuje dim i mirise."
    ),
    why3_p2="Jednim uređajem usklađujete <strong>temperaturu, vlagu i kvalitetu zraka</strong>.",
    why3_p3="Thermoris™ čini dom ugodnijim bez gomile dodatnih uređaja.",
    why3_alt="Thermoris™ — višestupanjska filtracija",
    compare_label="Brza usporedba",
    compare_h2="ZAŠTO THERMORIS™ ZAMJENJUJE VIŠE UREĐAJA ODJEDNOM",
    compare_th_old="Klasična klima",
    reviews_h2="PREPORUČUJU NAŠI KUPCI",
    reviews_sub="Izvrsna ocjena: 4,8/5 iz više od 2.476 provjerenih recenzija",
    **_reviews(
        "«Tražio sam jedan uređaj za sva godišnja doba. Prostorija se brzo zagrije ili rashladi, s telefona sve kontroliram. Gotovo svaki dan ga koristimo.»",
        "«Prvo za spavaću sobu, sada u svim sobama. Praktično: hladi, grije i uklanja višak vlage. Vrlo jednostavno.»",
        "«Kod kuće često vlaga, odvlaživanje je odlično. Zrak je ugodniji, s telefona lako upravljam. Zadovoljan kupnjom.»",
        "Zagreb",
        "Split",
        "Rijeka",
        "provjerena kupnja",
        "Recenzija Thermoris™ —",
    ),
    kit_eye='<span class="eyebrow">U paketu.</span>',
    kit_h2="THERMORIS™ — JEDAN UREĐAJ UMJESTO ČETIRI",
    kit_h3="Komplet Thermoris™ u akciji",
    kit_alt="Komplet Thermoris™ u akciji",
    kit_promo1="HLAĐENJE + GRIJANJE + ODVLŽIVANJE + PROČIŠĆAVANJE ZRAKA",
    kit_promo2="4 FUNKCIJE. 1 THERMORIS™. UDOBNOST U SVAKOJ SEZONI.",
    kit_promo_accent_tpl="−50 % SAMO DANAS",
    faq_h2="ČESTA PITANJA",
    footer_blurb="Korisni proizvodi za svakodnevicu, dostava u 24–48 sati s plaćanjem pouzećem.",
    footer_ai=(
        "Neke slike na stranici generirane su ili uređene pomoću AI-ja i služe samo za ilustraciju. "
        "Možda ne odražavaju točno izgled, dimenzije, boje, značajke ili performanse proizvoda."
    ),
    footer_info_h='<h4 class="site-footer__heading">Informacije</h4>',
    footer_contact_h='<h4 class="site-footer__heading">Kontakt</h4>',
    footer_rights="— Sva prava pridržana.",
)

_HU = build_table(
    title="Thermoris™ — 4 az 1-ben klímarendszer | −50 % csak ma",
    submitting="Küldés...",
    cookie_text="Technikai és harmadik féltől származó sütiket használunk a jobb élményért és elemzéshez.",
    cookie_accept="Elfogadom",
    cookie_learn="Tudj meg többet",
    topbar="🔥 CSAK MA: −50 % + INGYENES SZÁLLÍTÁS — UTÁNVÉTES FIZETÉS 🔥",
    rating="<strong>4,8/5</strong> — Több mint <strong>10 000 elégedett vásárló</strong>",
    gift_strip="🌡️ Intelligens szabályozás + 🌬️ Többlépcsős szűrés + ⚡ A+++ osztály",
    h1="FŰTSÖN AKÁR 90 M²-T 10 PERC ALATT ÉS SPÓROLJON A FŰTÉSEN!",
    lead=(
        '<p class="lead"><strong>Thermoris™</strong> gyorsan fűt akár 90 m²-es helyiségeket és automatikusan szabályozza '
        "a teljesítményt — <strong>A+++</strong> osztály, minimális fogyasztás. Nyáron hűt, párátlanít és tisztítja a levegőt. "
        "4 funkció egyben — kültéri egység és bonyolult szerelés nélkül.</p>"
    ),
    hero_alt="Thermoris™ — 4 az 1-ben klímarendszer otthonra",
    cta_hero="THERMORIS™-T AZONNAL KÉREM →",
    form_note_hero="🔒 Nincs előleg · Nincs kártya · Csak átvételkor fizet",
    feat1_h="Szállítás 24–48 órán belül",
    feat1_p="Gyors kiszállítás Magyarországon",
    feat2_h="Utánvétes fizetés",
    feat2_p="Csak átvételkor fizet",
    feat3_h="2 év garancia",
    feat3_p="Hivatalos szervizfedezet",
    feat4_h="Visszaküldés 30 napon belül",
    feat4_p="Egyszerű és ingyenes visszatérítés.",
    countdown_label="⏰ A 50 %-OS KEDVEZMÉNY VÉGE:",
    cd_h="Óra",
    cd_m="Perc",
    cd_s="Mp",
    stock_left='<span class="left">Elérhetőség:</span>',
    stock_right='<span class="right">Utolsó darabok akciós áron</span>',
    live_html="<strong>41 ember</strong> nézi épp a Thermoris™-t",
    live_js="el.innerHTML = '<strong>' + count + ' ember</strong> nézi épp a Thermoris™-t';",
    order_h2="Foglalja le a Thermoris™-t kedvezményes áron",
    order_sub="Töltse ki az űrlapot: operátor hívja, megerősíti a rendelést és egyezteti a szállítást.",
    label_name="Név*",
    label_phone="Telefon*",
    label_address="Szállítási cím*",
    form_note_order="🔒 Nincs előleg · Szállítás 24–48 óra · Utánvét",
    cta_order="THERMORIS™ RENDELÉS −50%-KAL →",
    why1_eye="01 — A+++ hatékonyság, akár 93 % energiamegtakarítás",
    why1_h3="Kényelem 10 perc alatt, kevesebb veszteség",
    why1_tags=(
        '<span class="tag">A+++ osztály</span><span class="tag">Intelligens szabályozás</span>'
        '<span class="tag">Stabil hőmérséklet</span>'
    ),
    why1_p1=(
        "A Thermoris™ maga modulálja a teljesítményt és pár perc alatt eléri a beállított hőmérsékletet, "
        "állandó maximum nélkül."
    ),
    why1_p2="<strong>Ideális hőmérséklet 10 perc alatt. Állandó klíma. Alacsonyabb fogyasztás.</strong>",
    why1_p3="Egész nap tartja a beállításokat, csak a szükséges energiát használva.",
    why1_alt="Thermoris™ A+++ energiaosztály",
    why2_eye="02 — Megoldás egész évre, minden évszakban",
    why2_h3="Négy funkció egy készülékben",
    why2_tags=(
        '<span class="tag">Hűtés</span><span class="tag">Fűtés</span>'
        '<span class="tag">Párátlanítás</span><span class="tag">Légtisztítás</span>'
    ),
    why2_p1="Egy 4 az 1-ben rendszer, amely hűt, fűt, párátlanít és tisztítja a levegőt egész évben.",
    why2_p2="<strong>Thermikus komfort 10 perc alatt — páratartalom és levegőminőség ellenőrzés alatt.</strong>",
    why2_p3="Több készüléket helyettesít és alkalmazkodik a helyiség feltételeihez.",
    why2_alt="Thermoris™ — 4 üzemmód",
    why3_eye="03 — Egészségesebb környezet por, pollen és szagok nélkül",
    why3_h3="Többlépcsős szűrés a mindennapi kényelemért",
    why3_tags=(
        '<span class="tag">HEPA H13</span><span class="tag">Aktív szén</span>'
        '<span class="tag">Akár 99,8 % szennyeződés</span>'
    ),
    why3_p1=(
        "A Thermoris™ irányítja a klímát és tisztítja a levegőt: előszűrő por, szőr, pollent fog; "
        "HEPA H13 finom részecskék és PM2.5; az aktív szén csökkenti a füstöt és szagokat."
    ),
    why3_p2="Egy készülékkel összehangolja a <strong>hőmérsékletet, páratartalmat és levegőminőséget</strong>.",
    why3_p3="A Thermoris™ kényelmesebbé teszi otthonát extra készülékek nélkül.",
    why3_alt="Thermoris™ — többlépcsős szűrés",
    compare_label="Gyors összehasonlítás",
    compare_h2="MIÉRT HELYETTESÍTI A THERMORIS™ TÖBB KÉSZÜLÉKET EGYSZERRE",
    compare_th_old="Hagyományos légkondicionáló",
    reviews_h2="ÜGYFELEINK AJÁNLJÁK",
    reviews_sub="Kiváló értékelés: 4,8/5 több mint 2 476 ellenőrzött véleményből",
    **_reviews(
        "«Egy készüléket kerestem minden évszakhoz. A szoba gyorsan felmelegszik vagy lehűl, telefonról mindent irányítok. Szinte naponta használjuk.»",
        "«Először a hálószobába, most minden szobában. Praktikus: hűt, fűt és csökkenti a felesleges párát. Nagyon egyszerű.»",
        "«Otthon gyakori a pára, a párátlanítás szuper. Kellemesebb a levegő, telefonról könnyen kezelem. Elégedett vagyok a vásárlással.»",
        "Budapest",
        "Debrecen",
        "Szeged",
        "ellenőrzött vásárlás",
        "Thermoris™ vélemény —",
    ),
    kit_eye='<span class="eyebrow">A csomagban.</span>',
    kit_h2="THERMORIS™ — EGY KÉSZÜLÉK NÉGY HELYETT",
    kit_h3="Teljes Thermoris™ készlet akcióban",
    kit_alt="Teljes Thermoris™ készlet akcióban",
    kit_promo1="HŰTÉS + FŰTÉS + PÁRÁTLANÍTÁS + LÉGTISZTÍTÁS",
    kit_promo2="4 FUNKCIÓ. 1 THERMORIS™. KÉNYELEM MINDEN ÉVSZAKBAN.",
    kit_promo_accent_tpl="−50 % CSAK MA",
    faq_h2="GYAKORI KÉRDÉSEK",
    footer_blurb="Hasznos termékek mindennapokra, szállítás 24–48 órán belül utánvéttel.",
    footer_ai=(
        "Egyes képek mesterséges intelligenciával készültek vagy szerkesztettek, csak illusztrációk. "
        "Lehet, hogy nem tükrözik pontosan a termék megjelenését, méretét, színét vagy teljesítményét."
    ),
    footer_info_h='<h4 class="site-footer__heading">Információ</h4>',
    footer_contact_h='<h4 class="site-footer__heading">Kapcsolat</h4>',
    footer_rights="— Minden jog fenntartva.",
)

SI = build_table(
    title="Thermoris™ — Klimatski sistem 4 v 1 | −50 % samo danes",
    submitting="Pošiljanje...",
    cookie_text="Uporabljamo tehnične piškotke in piškotke tretjih oseb za izboljšanje izkušnje in analitiko.",
    cookie_accept="Sprejmi",
    cookie_learn="Več o tem",
    topbar="🔥 SAMO DANES: −50 % + BREZPLAČNA DOSTAVA — PLAČILO POVZETJU 🔥",
    rating="<strong>4,8/5</strong> — Več kot <strong>10.000 zadovoljnih strank</strong>",
    gift_strip="🌡️ Pametno upravljanje + 🌬️ Večstopenjsko filtriranje + ⚡ Razred A+++",
    h1="OGREJTE DO 90 M² V 10 MINUTAH IN PRIHRANITE PRI OGREVANJU!",
    lead=(
        '<p class="lead"><strong>Thermoris™</strong> hitro ogreva prostore do 90 m² in samodejno uravlja moč '
        "brez zapravljanja energije! Razred <strong>A+++</strong> — največja učinkovitost pri minimalni porabi. "
        "Poleti hladi, razvlažuje in čisti zrak. 4 funkcije v enem — brez zunanje enote in zapletene montaže.</p>"
    ),
    hero_alt="Thermoris™ — klimatski sistem 4 v 1 za dom",
    cta_hero="ŽELIM THERMORIS™ ZDAJ →",
    form_note_hero="🔒 Brez predplačila · Brez kartice · Plačate ob prevzemu",
    feat1_h="Dostava v 24–48 urah",
    feat1_p="Hitra dostava po Sloveniji",
    feat2_h="Plačilo ob prevzemu",
    feat2_p="Plačate šele ob prejemu izdelka",
    feat3_h="2 leti garancije",
    feat3_p="Uradno servisno kritje",
    feat4_h="Vračilo v 30 dneh",
    feat4_p="Enostavno in brezplačno vračilo.",
    countdown_label="⏰ 50-ODSTOTNI POPUST SE KONČA ČEZ",
    cd_h="Ura",
    cd_m="Min",
    cd_s="Sek",
    stock_left='<span class="left">Razpoložljivost:</span>',
    stock_right='<span class="right">Zadnji kosi po promocijski ceni</span>',
    live_html="<strong>41 oseb</strong> si zdaj ogleduje Thermoris™",
    live_js="el.innerHTML = '<strong>' + count + ' oseb</strong> si zdaj ogleduje Thermoris™';",
    order_h2="Rezervirajte Thermoris™ po znižani ceni",
    order_sub="Izpolnite obrazec: operater pokliče, potrdi naročilo in dogovori dostavo.",
    label_name="Ime in priimek*",
    label_phone="Telefon*",
    label_address="Naslov za dostavo*",
    form_note_order="🔒 Brez predplačila · Dostava 24–48 h · Plačilo ob prevzemu",
    cta_order="NAROČITE THERMORIS™ S −50 % →",
    why1_eye="01 — Učinkovitost A+++ z varčevanjem do 93 % energije",
    why1_h3="Udobje v 10 minutah, manjše izgube",
    why1_tags=(
        '<span class="tag">Razred A+++</span><span class="tag">Pametno upravljanje</span>'
        '<span class="tag">Stabilna temperatura</span>'
    ),
    why1_p1=(
        "Thermoris™ sam modulira moč in v nekaj minutah doseže nastavljeno temperaturo, "
        "brez stalnega dela na maksimumu."
    ),
    why1_p2="<strong>Idealna temperatura v 10 minutah. Stabilno klima. Manjša poraba.</strong>",
    why1_p3="Ohranja izbrane nastavitve ves dan z le potrebno energijo.",
    why1_alt="Thermoris™ energijski razred A+++",
    why2_eye="02 — Rešitev za celo leto, vsako sezono",
    why2_h3="Štiri funkcije v eni napravi",
    why2_tags=(
        '<span class="tag">Hlajenje</span><span class="tag">Ogrevanje</span>'
        '<span class="tag">Razvlaževanje</span><span class="tag">Čiščenje zraka</span>'
    ),
    why2_p1="En sistem 4 v 1, ki hladi, greje, razvlažuje in čisti zrak vse leto.",
    why2_p2="<strong>Toplotno udobje v 10 minutah — vlaga in kakovost zraka pod nadzorom.</strong>",
    why2_p3="Zamenja več naprav in se prilagaja razmeram v prostoru.",
    why2_alt="Thermoris™ — 4 načini delovanja",
    why3_eye="03 — Zdravje okolje brez prahu, cvetnega prahu in vonjav",
    why3_h3="Večstopenjsko filtriranje za vsakodnevno udobje",
    why3_tags=(
        '<span class="tag">HEPA H13</span><span class="tag">Aktivno oglje</span>'
        '<span class="tag">Do 99,8 % nečistoč</span>'
    ),
    why3_p1=(
        "Thermoris™ upravlja s klimo in čisti zrak: predfilter zadrži prah, dlake in cvetni prah; "
        "HEPA H13 fine delce in PM2.5; aktivno oglje zmanjša dim in vonjave."
    ),
    why3_p2="Z eno napravo uskladite <strong>temperaturo, vlago in kakovost zraka</strong>.",
    why3_p3="Thermoris™ naredi dom udobnejši brez množice dodatnih naprav.",
    why3_alt="Thermoris™ — večstopenjsko filtriranje",
    compare_label="Hiter primerjalnik",
    compare_h2="ZAKAJ THERMORIS™ NADOMESTI VEČ NAPRAV HKRATI",
    compare_th_old="Klasična klimatska naprava",
    reviews_h2="PRIPOROČAJO NAŠE STRANKE",
    reviews_sub="Odlična ocena: 4,8/5 iz več kot 2.476 preverjenih mnenj",
    **_reviews(
        "«Iskal sem eno napravo za vse letne čase. Prostor se hitro ogreje ali ohladi, s telefona upravljam vse. Skoraj vsak dan ga uporabljamo.»",
        "«Najprej za spalnico, zdaj v vseh prostorih. Praktično: hladi, greje in odstrani odvečno vlago. Zelo preprosto.»",
        "«Doma je pogosto vlaga, razvlaževanje je super. Zrak je prijetnejši, s telefona enostavno upravljam. Zadovoljen z nakupom.»",
        "Ljubljana",
        "Maribor",
        "Celje",
        "preverjen nakup",
        "Mnenje Thermoris™ —",
    ),
    kit_eye='<span class="eyebrow">V paketu.</span>',
    kit_h2="THERMORIS™ — ENA NAPRAVA NAMESTO ŠTIRIH",
    kit_h3="Celoten komplet Thermoris™ v akciji",
    kit_alt="Celoten komplet Thermoris™ v akciji",
    kit_promo1="HLAJENJE + OGREVANJE + RAZVLAŽEVANJE + ČIŠČENJE ZRAKA",
    kit_promo2="4 FUNKCIJE. 1 THERMORIS™. UDOBJE V VSAKI SEZONI.",
    kit_promo_accent_tpl="−50 % SAMO DANES",
    faq_h2="POGOSTA VPRAŠANJA",
    footer_blurb="Koristni izdelki za vsak dan, dostava v 24–48 urah s plačilom ob prevzemu.",
    footer_ai=(
        "Nekatere slike so ustvarjene ali urejene z AI in so le ilustrativne. "
        "Morda ne odražajo natančno videza, dimenzij, barv, lastnosti ali zmogljivosti izdelka."
    ),
    footer_info_h='<h4 class="site-footer__heading">Informacije</h4>',
    footer_contact_h='<h4 class="site-footer__heading">Kontakt</h4>',
    footer_rights="— Vse pravice pridržane.",
)

LV = build_table(
    title="Thermoris™ — 4 vienā 1 klimata sistēma | −50 % tikai šodien",
    submitting="Sūta...",
    cookie_text="Izmantojam tehniskās un trešo pušu sīkdatnes, lai uzlabotu pieredzi un analītiķi.",
    cookie_accept="Pieņemt",
    cookie_learn="Uzzināt vairāk",
    topbar="🔥 TIKAI ŠODIEN: −50 % + BEZMAKSAS PIEGĀDE — APMAKSA PIEGĀDĒ 🔥",
    rating="<strong>4,8/5</strong> — Vairāk nekā <strong>10 000 apmierinātu klientu</strong>",
    gift_strip="🌡️ Vieda regulācija + 🌬️ Daudzpakāpju filtrācija + ⚡ A+++ klase",
    h1="APKURI LĪDZ 90 M² 10 MINŪTĒS UN IETAUPI PAR APKURI!",
    lead=(
        '<p class="lead"><strong>Thermoris™</strong> ātri sasilda līdz 90 m² un automātiski regulē jaudu '
        "bez enerģijas izšķērdēšanas! <strong>A+++</strong> klase — maksimāla efektivitāte ar minimālu patēriņu. "
        "Vasarā dzesē, sausina un attīra gaisu. 4 funkcijas vienā — bez āra bloka un sarežģītas uzstādīšanas.</p>"
    ),
    hero_alt="Thermoris™ — 4 vienā 1 klimata sistēma mājām",
    cta_hero="GRIBU THERMORIS™ TAGAD →",
    form_note_hero="🔒 Bez priekšapmaksas · Bez kartes · Maksājat pie piegādes",
    feat1_h="Piegāde 24–48 stundās",
    feat1_p="Ātra piegāde Latvijā",
    feat2_h="Apmaksa piegādē",
    feat2_p="Maksājat tikai saņemot preci",
    feat3_h="2 gadu garantija",
    feat3_p="Oficiāls servisa segums",
    feat4_h="Atgriešana 30 dienās",
    feat4_p="Vienkārša un bezmaksas atmaksa.",
    countdown_label="⏰ 50 % ATLAIDE BEIGAS PĒC",
    cd_h="St",
    cd_m="Min",
    cd_s="Sek",
    stock_left='<span class="left">Pieejamība:</span>',
    stock_right='<span class="right">Pēdējās vienības akcijas cenā</span>',
    live_html="<strong>41 cilvēki</strong> šobrīd skatās Thermoris™",
    live_js="el.innerHTML = '<strong>' + count + ' cilvēki</strong> šobrīd skatās Thermoris™';",
    order_h2="Rezervējiet Thermoris™ par izdevīgu cenu",
    order_sub="Aizpildiet formu: operators piezvanīs, apstiprinās pasūtījumu un vienojās par piegādi.",
    label_name="Vārds un uzvārds*",
    label_phone="Tālrunis*",
    label_address="Piegādes adrese*",
    form_note_order="🔒 Bez priekšapmaksas · Piegāde 24–48 h · Apmaksa piegādē",
    cta_order="PASŪTĪT THERMORIS™ AR −50 % →",
    why1_eye="01 — A+++ efektivitāte ar līdz 93 % enerģijas ietaupījumu",
    why1_h3="Komforts 10 minūtēs, mazāki zudumi",
    why1_tags=(
        '<span class="tag">A+++ klase</span><span class="tag">Vieda regulācija</span>'
        '<span class="tag">Stabila temperatūra</span>'
    ),
    why1_p1=(
        "Thermoris™ pats modulē jaudu un dažu minūšu laikā sasniedz iestatīto temperatūru, "
        "nestrādājot pastāvīgi uz maksimumu."
    ),
    why1_p2="<strong>Ideāla temperatūra 10 minūtēs. Stabils klimats. Mazāks patēriņš.</strong>",
    why1_p3="Saglabā izvēlētos iestatījumus visu dienu, izmantojot tikai nepieciešamo enerģiju.",
    why1_alt="Thermoris™ A+++ enerģijas klase",
    why2_eye="02 — Risinājums visam gadam, katrai sezonai",
    why2_h3="Četras funkcijas vienā ierīcē",
    why2_tags=(
        '<span class="tag">Dzesēšana</span><span class="tag">Apkure</span>'
        '<span class="tag">Sausināšana</span><span class="tag">Gaisa attīrīšana</span>'
    ),
    why2_p1="Viena 4 vienā 1 sistēma, kas dzesē, silda, sausina un attīra gaisu visu gadu.",
    why2_p2="<strong>Siltuma komforts 10 minūtēs — mitrums un gaisa kvalitāte kontrolēta.</strong>",
    why2_p3="Aizstāj vairākas ierīces un pielāgojas telpas apstākļiem.",
    why2_alt="Thermoris™ — 4 darba režīmi",
    why3_eye="03 — Veselīgāka vide bez putekļiem, pollena un smakām",
    why3_h3="Daudzpakāpju filtrācija ikdienas komfortam",
    why3_tags=(
        '<span class="tag">HEPA H13</span><span class="tag">Aktivētā ogle</span>'
        '<span class="tag">Līdz 99,8 % netīrumiem</span>'
    ),
    why3_p1=(
        "Thermoris™ pārvalda klimatu un attīra gaisu: priekšfiltrs notur putekļus, spalvas un polenu; "
        "HEPA H13 smalkās daļiņas un PM2.5; aktivētā ogle samazina dūmus un smakas."
    ),
    why3_p2="Ar vienu ierīci saskaņojat <strong>temperatūru, mitrumu un gaisa kvalitāti</strong>.",
    why3_p3="Thermoris™ padara mājas mājīgākas bez kaudzēm papildu iekārtu.",
    why3_alt="Thermoris™ — daudzpakāpju filtrācija",
    compare_label="Ātra salīdzināšana",
    compare_h2="KĀPĒC THERMORIS™ AIZSTĀJ VAIRĀKAS IERĪCES REIZĒ",
    compare_th_old="Tradicionālā gaisa kondicionēšana",
    reviews_h2="IESAKA MŪSU KLIENTI",
    reviews_sub="Izcila vērtējums: 4,8/5 no vairāk nekā 2 476 verificētām atsauksmēm",
    **_reviews(
        "«Meklēju vienu ierīci visām sezonām. Istaba ātri uzsilst vai atdzesē, no telefona vadu visu. Lietojam gandrīz katru dienu.»",
        "«Vispirms guļamistabai, tagad visās istabās. Praktiski: dzesē, silda un noņem lieko mitrumu. Ļoti vienkārši.»",
        "«Mājās bieži mitrums, sausināšana lieliska. Gaisa kvalitāte patīkamāka, no telefona viegli vadīt. Apmierināts ar pirkumu.»",
        "Rīga",
        "Daugavpils",
        "Liepāja",
        "verificēts pirkums",
        "Thermoris™ atsauksme —",
    ),
    kit_eye='<span class="eyebrow">Komplektā.</span>',
    kit_h2="THERMORIS™ — VIENA IERĪCE NE VISAS ČETRAS",
    kit_h3="Pilns Thermoris™ komplekts akcijā",
    kit_alt="Pilns Thermoris™ komplekts akcijā",
    kit_promo1="DZESĒŠANA + APKURE + SAUSINĀŠANA + GAISA ATTĪRĪŠANA",
    kit_promo2="4 FUNKCIJAS. 1 THERMORIS™. KOMFORTS KATRĀ SEZONĀ.",
    kit_promo_accent_tpl="−50 % TIKAI ŠODIEN",
    faq_h2="BIEBIEŽĀKIE JAUTĀJUMI",
    footer_blurb="Noderīgi produkti ikdienai, piegāde 24–48 stundās ar apmaksu piegādē.",
    footer_ai=(
        "Dažas bildes ir izveidotas vai rediģētas ar MI un ir tikai ilustratīvas. "
        "Tās var neprecīzi atspoguļot izskatu, izmērus, krāsas, īpašības vai veiktspēju."
    ),
    footer_info_h='<h4 class="site-footer__heading">Informācija</h4>',
    footer_contact_h='<h4 class="site-footer__heading">Kontakti</h4>',
    footer_rights="— Visas tiesības aizsargātas.",
)

HR = _HR
HU = _HU
