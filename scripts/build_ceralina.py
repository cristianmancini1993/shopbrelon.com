#!/usr/bin/env python3
"""Build it/ceralina landing from Domella source with Ceralina™ branding."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "_tmp_domella_source.html"
OUT = ROOT / "it" / "ceralina" / "landing.html"

text = SRC.read_text(encoding="utf-8")

# Domain & assets
replacements = [
    ("ghostbustersstore.com", "shopbrelon.com"),
    ("info@ghostbustersstore.com", "info@shopbrelon.com"),
    ("Domella™", "Ceralina™"),
    ("DOMELLA™", "CERALINA™"),
    ("Domella", "Ceralina"),
    ("domella", "ceralina"),
    ("ghostbustersstore", "shopbrelon"),
    ("AW-18372826476", "AW-18369062499"),
    ("domella-it-landing.css?v=5", "ceralina-it-landing.css?v=1"),
    ("lp-domella", "lp-ceralina"),
    ("domella-landing.js", "ceralina-landing.js"),
    ("/assets/img/reviews/domella/", "/assets/img/reviews/ceralina/"),
    ("VOGLIO CERALINA™ ORA", "VOGLIO Ceralina™ ORA"),
    ("The Lead Empire L.L.C-FZ", "The Media Scalers LTD"),
    ("Gabriele Bonanno</li>\n          <li>Gabriele Bonanno, Meydan Grandstand, 6th floor, Meydan Road, إمارة دبيّ, Emirati Arabi Uniti",
     "Agiou Andreou, 3, Pallouriotissa</li>\n          <li>Lefkosia 1040</li>\n          <li>Cipro"),
    ("https://shopbrelon.com/it/ceralina/thank-you.html",
     "https://shopbrelon.com/it/ceralina/thank-you.html?offer_id=2924"),
    ("https://hook.eu2.make.com/kqi6b93t9go350panolohipcym4yn5o6",
     "https://hook.eu2.make.com/92u9ud4uispl6bfofh2akkxjb1krhmce"),
    ('value="25e9f0fe18a5592b5f78270c3587495302ba9512"',
     'value="1a3bc1f27e85ce75c2c8dcbf481c0c36dc3ffd6c"'),
    ("OFFER_NAME: 'Ceralina IT 2924'", "OFFER_NAME: 'Ceralina IT 2924'"),
    ("LP_ID: 'it-ceralina-v2'", "LP_ID: 'it-ceralina-v1'"),
    ("PRODUCT_SLUG: 'ceralina'", "PRODUCT_SLUG: 'ceralina'"),
]

for old, new in replacements:
    text = text.replace(old, new)

# Fix double VOGLIO case
text = text.replace("VOGLIO Ceralina™", "VOGLIO CERALINA™")

# Rephrased body blocks (hero h1 + first lead paragraph untouched)
text = text.replace(
    "Con le pentole tradizionali, il cibo si attacca spesso al fondo, costringendoti a lasciarle in ammollo per ore e a strofinare a lungo.",
    "Nelle pentole comuni gli alimenti restano spesso incollati sul fondo: servono ammollo lungo e molto sfregamento.",
)
text = text.replace(
    "Con Ceralina™ <strong>il rivestimento antiaderente liscio impedisce al cibo di attaccarsi.</strong> Bastano acqua e una normale spugna per pulire tutto rapidamente.",
    "Con Ceralina™ <strong>la superficie antiaderente uniforme limita l'adesione del cibo.</strong> Acqua e una spugna bastano per ripulire in pochi istanti.",
)
text = text.replace(
    "<strong>Niente ammollo, niente lunghe pulizie: basta sciacquare con acqua ed è fatto.</strong>",
    "<strong>Niente vasche d'acqua né fatica: un rapido risciacquo e hai finito.</strong>",
)
text = text.replace(
    "Le pentole economiche si deformano rapidamente: il fondo si piega, il rivestimento si danneggia e i manici iniziano ad allentarsi.",
    "I modelli economici cedono in fretta: fondo che si ondula, rivestimento che si rovina e manici che si allentano.",
)
text = text.replace(
    "Ceralina™ ha <strong>una robusta struttura multistrato, resistente alle alte temperature e all'uso quotidiano.</strong> Le pentole mantengono la loro forma e rimangono stabili sul piano cottura.",
    "Ceralina™ offre <strong>un corpo multistrato solido, pensato per alte temperature e cucina quotidiana.</strong> Restano stabili sul piano cottura senza deformarsi.",
)
text = text.replace(
    "<strong>Durano per anni, senza dover acquistare continuamente nuove pentole.</strong>",
    "<strong>Resistono per anni, senza rimetterti a comprare pentole ogni stagione.</strong>",
)
text = text.replace(
    "Con le pentole tradizionali, alcune zone del fondo si surriscaldano mentre altre rimangono fredde. Per questo il cibo cuoce in modo irregolare e si brucia.",
    "Con le pentole classiche il calore non è uguale ovunque: zone troppo calde, altre tiepide — cottura irregolare e cibi bruciati.",
)
text = text.replace(
    "Il fondo multistrato di Ceralina™ <strong>distribuisce il calore uniformemente dal centro ai bordi</strong>, garantendo una cottura omogenea di tutti gli ingredienti.",
    "Il fondo multistrato di Ceralina™ <strong>spalma il calore dal centro al bordo</strong>, per una cottura omogenea di ogni ingrediente.",
)
text = text.replace(
    "<strong>Cottura uniforme, senza bruciature e senza dover mescolare continuamente.</strong>",
    "<strong>Risultati uniformi, meno bruciature e meno bisogno di girare continuamente.</strong>",
)
text = text.replace(
    "<strong>Ceralina™ — superficie antiaderente, lavaggio facile, calore uniforme e struttura solida in un kit completo.</strong>",
    "<strong>Ceralina™ — antiaderente, lavaggio rapido, calore costante e corpo solido in un unico kit completo.</strong>",
)
text = text.replace(
    "Uso questo set da quasi un mese e sono molto soddisfatta. Il cibo non si attacca al fondo e lavare le pentole è diventato molto più semplice. Prima dovevo sempre lasciarle in ammollo, ora basta una normale spugna.",
    "Uso il kit da quasi un mese e sono entusiasta: nulla si incolla e il lavaggio è velocissimo. Prima lasciavo tutto a bagno, oggi passo solo la spugna.",
)
text = text.replace(
    "Set molto comodo, con pentole di diverse dimensioni che uso tutte. Sono robuste e stabili sui fornelli. Ho già preparato carne, verdure e sughi: niente si è bruciato. Sono davvero contenta dell'acquisto!",
    "Praticissimo, con misure diverse che sfrutto tutte. Stabili sui fornelli: carne, verdure e sugo senza bruciature. Acquisto che rifarei subito!",
)
text = text.replace(
    "Ho comprato questo set per sostituire quello vecchio e ho notato subito la differenza. Il cibo cuoce in modo uniforme e non si brucia. Ma la cosa che mi piace di più è che non devo più perdere tempo a lavare le pentole.",
    "L'ho preso al posto del vecchio set e la differenza si sente subito. Cottura regolare, zero bruciature. Il vantaggio migliore? Meno tempo perso a lavare.",
)
text = text.replace(
    "<span class=\"eyebrow\">NEL SET CERALINA™ TROVI TUTTO PER LA CUCINA DI OGNI GIORNO</span>",
    "<span class=\"eyebrow\">CON CERALINA™ HAI TUTTO IL NECESSARIO PER LA CUCINA QUOTIDIANA</span>",
)
text = text.replace(
    "<strong>Ceralina™</strong> — tutto ciò che serve per bollire, friggere, stufare e cucinare ogni giorno con meno stress.",
    "<strong>Ceralina™</strong> — bollire, friggere, stufare e cucinare ogni giorno con meno stress e meno tempo al lavello.",
)

# FAQ light paraphrase
faq = [
    (
        "Ceralina™ offre un rivestimento interno liscio e antiaderente che riduce il rischio che gli alimenti restino incollati nelle cotture di tutti i giorni.",
        "Ceralina™ ha un rivestimento interno liscio e antiaderente che limita l'adesione degli alimenti nelle cotture quotidiane.",
    ),
    (
        "In genere no. Acqua e spugna sono sufficienti per rimuovere i residui, senza grattare né lavaggi prolungati.",
        "Di solito no: acqua e spugna bastano per togliere i residui, senza grattare o lavaggi lunghi.",
    ),
    (
        "Adatto a gas, elettrico e induzione nella maggior parte delle cucine di casa.",
        "Compatibile con gas, elettrico e induzione nella maggior parte delle cucine domestiche.",
    ),
    (
        "Pentole di varie misure, padelle, coperchi in vetro, mestolo, spatola, pinze, due presine termoresistenti e sottopentola.",
        "Pentole in diverse misure, padelle, coperchi in vetro, mestolo, spatola, pinze, due presine termoresistenti e sottopentola.",
    ),
    (
        "Sì, il kit include coperchi in vetro pensati per l'uso quotidiano.",
        "Sì: nel kit trovi coperchi in vetro pensati per l'uso di tutti i giorni.",
    ),
    (
        "Sì. Corpo robusto e fondo rinforzato per cucinare spesso mantenendo le prestazioni.",
        "Sì. Corpo robusto e fondo rinforzato, pensato per un uso frequente senza perdere prestazioni.",
    ),
    (
        "Ceralina™ è protetto da garanzia di 4 anni.",
        "Ceralina™ è coperto da garanzia di 4 anni sul set.",
    ),
]
for old, new in faq:
    text = text.replace(old, new)

# First paragraph: restore brand in lead only (user asked keep first para text — only Ceralina swap done above)
# Ensure lead still uses Ceralina with original wording
lead_orig = (
    "<strong>Ceralina™</strong> elimina il problema del cibo che si attacca grazie al rivestimento "
    "antiaderente e al fondo multistrato che distribuisce il calore uniformemente. Niente cibo "
    "attaccato, meno bruciature e pulizia in 1 minuto, senza ammollo!"
)

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(text, encoding="utf-8")
print(f"Wrote {OUT} ({len(text)} bytes)")
