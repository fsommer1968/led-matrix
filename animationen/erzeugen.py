#!/usr/bin/env python3
"""Erzeugt die Matrix-Animationen als GIF (64×16) nach gifs/ und die 8-fache Vorschau nach vorschau/.

Aufruf (vom Repo-Ordner):
  .venv/bin/python animationen/erzeugen.py            alle
  .venv/bin/python animationen/erzeugen.py kamin …    nur diese (Modulnamen)
  .venv/bin/python animationen/erzeugen.py --bogen    zusätzlich Bildbogen (PNG) je Animation
  … erzeugen.py --ziel /opt/matrix/gifs --ohne-vorschau adventskalender   (auf dem Pi, täglich)

Die Reihenfolge in ANIMATIONEN ist auch die Reihenfolge für den täglichen Wechsel
(MATRIX_GIFS in pi/matrix-waechter.default).
"""
import importlib
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from basis import B, H, MAX_BILDER, speichern  # noqa: E402

ANIMATIONEN = ["bunt", "kamin", "schlitten", "schneemann", "polarlicht", "advent", "lebkuchen",
               "glocken", "pinguine", "krippe", "hohoho", "schneeflocken", "eislaufen", "zug", "rentier",
               "auspacken", "werkstatt", "geschenkeberg", "plaetzchen", "wunschzettel",
               "adventskalender", "hirten", "stille_nacht", "nikolaus",
               "weihnachtsmarkt", "lichterhaus", "baum_schmuecken", "schneeballschlacht", "rodeln",
               "futterhaus", "winterwald", "bratapfel", "stadt_schnee",
               # Winter ohne Weihnachtsbezug
               "skifahrer", "schneepflug", "schneekugel", "hundeschlitten", "eisbaer", "iglu", "eule",
               "schneemann_bauen",
               # Erzgebirge, Schwarzwald und Katze
               "kuckucksuhr",
               "schwibbogen",
               "nussknacker",
               "schwarzwald",
               "katze_baum",
               "pyramide",
               "raeuchermann",
               "gluecksschwein",
               "weihnachtsmann_kamin",
               "kirschtorte",
               "rakete",
               "kirchturm",
               "wunderkerzen",
               "hermelin",
               "muehle",
               "holzfaeller",
               "pistenraupe",
               "wasserfall",
               "eishockey",
               "kerze",
               "wachsgiessen",
               "spaziergang",
               "bescherung",
               "festessen",
               "christmette",
               "raclette",
               "christkind",
               "feuerzangenbowle",
               "glasblaeser",
               "neujahrsbrezel",
               "orgel",
               "krippenspiel",
               "barbarazweig",
               "schornsteinfeger",
               "eichhoernchen",
               "rentier_flugschule",
               "wichtel_teig",
               "schneesturm",
               "maronen",
               "christbaumkauf",
               "postbote",
               "gluehwein",
               "strohsterne",
               "rotkehlchen",
               "igel",
               "eisstock",
               "schneehase",
               "tischfeuerwerk",
               "schneeschuh",
               "windlichter",
               "silvesterparty",
               "sternschnuppen",
               "nachtwaechter",
               "eiszapfen",
               "schneeschippen",
               "pferdeschlitten",
               "turmblasen",
               "christstollen",
               "riesenrad",
               "keksdieb",
               "schlitten_beladen",
               "rentierfutter",
               "skispringen",
               "schneeburg",
               "langlauf",
               "futterkrippe",
               "fuchs_mausen",
               "schwarzwaldbahn",
               "uhrentraeger",
               "spieluhr",
               "modellbahn",
               "eisangeln",
               "weihnachtskarte",
               "robbe",
               "lichterbaum",
               "brettspiel",
               "weihnachtsmann_schlaf",
               "flockenfaenger",
               "baeckerei",
               "feuerwerk_tal",
               "drehorgel",
               "spekulatius",
               "geschenkband",
               "bobfahren",
               "schlitten_test",
               "schneeengel",
               "wildschweine",
               "schneemaus",
               "schlepplift",
               "kuhstall",
               "kranz_binden",
               "vorlesen",
               "wal",
               "baumkerzen",
               "engelchor",
               "nachtrodeln",
               "raketenbatterie",
               "sauna",
               "geschenk_testen",
               "glueckspilz",
               "bollenhut",
               "holzschnitzer",
               "schwarzwaldhof",
               "auerhahn",
               "feldbergturm",
               "dachlawine",
               "glatteis",
               "lichterkette_entwirren",
               "lichterduell",
               "eisblumen",
               "stiefel_putzen",
               "plattenspieler",
               "kerzenziehen",
               "kaminholz",
               "kinderkarussell",
               "gebrannte_mandeln",
               "kasperle",
               "zimtsterne",
               "lebkuchenhaus_bauen",
               "lebkuchenherz",
               "vanillekipferl",
               "spielzeugband",
               "sternkarte",
               "wichtelpost",
               "weihnachtsmann_anziehen",
               "rentier_training",
               "schlitten_ziehen",
               "schneetunnel",
               "po_rutscher",
               "gaemse",
               "schlittschuh_lernen",
               "hirsch",
               "eisvogel",
               "dachs",
               "raben",
               "eisbrecher",
               "polarfuchs",
               "rentierherde",
               "walross",
               "sternsinger",
               "hund_versteckt",
               "drei_koenige",
               "berliner_senf",
               "konfetti",
               "christbaum_nadelt",
               "fondue",
               "neujahrsschwimmen",
               "tauwetter",
               "schneemann_frost",
               "puzzle",
               "trachtenkapelle",
               "uhrmacher",
               "hornschlitten",
               "bergwacht",
               "specht",
               "schinken_raeuchern",
               "thermalbad",
               "fischotter",
               "spatzenbad",
               "schwaene",
               "elch",
               "orca",
               "schneemobil",
               "huskywelpen",
               "flammkuchen",
               "schmied",
               "bratwurststand",
               "springerle",
               "zauberer",
               "linzer_augen",
               "teig_naschen",
               "geschenkerutsche",
               "schlitten_waschanlage",
               "rentier_schmiede",
               "schneeballkanone",
               "schneefrau",
               "lupe_schneeflocke",
               "geschenke_verstecken",
               "christbaumkugel_spiegel",
               "glocke_bescherung",
               "katze_im_karton",
               "familie_singt",
               "hirtenfeuer",
               "kinoabend",
               "papierberg",
               "reste_essen",
               "ochs_und_esel",
               "silvesterlauf",
               "rakete_kippt",
               "mitternachtsglocke",
               "geschenke_vertauscht",
               "oma_strickt",
               "maus_lebkuchenhaus",
               "rentier_tankstelle",
               "troete",
               "luchs",
               "lametta",
               "bausatz_puff",
               "gedicht_aufsagen",
               "opa_marschmusik",
               "riesenschneeball",
               "koehler",
               "herbergssuche",
               "weihnachtsmann_urlaub",
               "wolf",
               "sternenputzer",
               "himmelsampel",
               "polonaise",
               "muetze_weg",
               "verflogen",
               "hund_schneeball",
               "schaf_verirrt",
               "wildgaense",
               "geschenk_zu_gross",
               "familienfoto",
               "maulwurf",
               "eisberg",
               "laternenumzug",
               "baum_schief",
               "sack_loch",
               "spuren",
               "waschbaer",
               "yeti",
               "stromausfall",
               "blockfloete",
               "skikurs",
               "neujahrsjogger",
               "holzruecken",
               "sterntaler",
               "schlittenschanze",
               "warten_aufs_christkind",
               "katze_schnee",
               "losbude",
               "mistelzweig",
               "weihnachtsmann_waage",
               "mehlwolke",
               "wichteltuer",
               "handschuh",
               "roboter",
               "malerwichtel",
               "knallbonbon",
               "schneelaterne",
               "schneefraese",
               "bernhardiner",
               "heissluftballon",
               "leuchtturm",
               "kaminstruempfe",
               "sternwarte",
               "pirouette",
               "snowboard",
               "rehe",
               "meisenknoedel",
               "amaryllis",
               "narwal",
               "zuckerwatte",
               "dominosteine",
               "kakao",
               "weihnachtsmann_friseur",
               "unter_dem_eis",
               "biber",
               "glockenspiel",
               "siebenschlaefer",
               "auto_freikratzen",
               "eisschnitzer",
               "fackelabfahrt",
               "baumabholung",
               "schaukelpferd",
               "zinnsoldaten",
               "polarstation",
               "eismaschine",
               "frau_holle",
               "teddy_naehen",
               "sessellift",
               "wetterhaeuschen",
               "neujahrsmorgen",
               # HEIMAT
               # kleine Szenen mit Figuren aus den anderen Animationen (szene.py); nicht in der Wechselliste
               "szene_teddy", "szene_rutschpartie", "szene_baumspitze", "szene_versteckt", "szene_treffer",
               "szene_drache", "szene_eisenbahn", "szene_schneemuetze", "szene_sternenengel",
               "szene_schneemann", "szene_grosser_freund", "szene_rote_nase", "szene_schornstein",
               "szene_ueberraschung", "szene_schlittentausch", "szene_eisbaerball", "szene_schneemann_wirft",
               "szene_glueckskleeblatt", "szene_herzrakete", "szene_schaefchen", "szene_wer_jagt_wen",
               "szene_verzaubert", "szene_schatten", "szene_paket_verloren", "szene_angelglueck",
               "szene_punktlandung", "szene_falscher_pinguin", "szene_raketenschwein",
               "szene_halbes_plaetzchen",
               # Silvester (ab 27.12.) und der Gruß um 23:59
               "feuerwerk", "countdown", "sekt", "gluecksbringer", "jahreswechsel", "neujahr_2027"]
LED = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GIFS = os.path.join(LED, "gifs")                 # GIFs für die Matrix
VORSCHAU = os.path.join(LED, "vorschau")         # 8-fach vergrößerte Vorschau


def bogen(bilder, pfad, anzahl=16, faktor=5):
    schritt = len(bilder) / anzahl
    auswahl = [bilder[int(i * schritt)] for i in range(anzahl)]
    w, h = B * faktor + 6, H * faktor + 6
    b = Image.new("RGB", (2 * w, (anzahl // 2) * h), (45, 45, 45))
    for k, im in enumerate(auswahl):
        b.paste(im.resize((B * faktor, H * faktor), Image.NEAREST), ((k % 2) * w, (k // 2) * h))
    b.save(pfad)


def erzeugen(modulname, mit_bogen=False, ordner=GIFS, vorschau=True):
    m = importlib.import_module(modulname)
    for name, titel, kw in getattr(m, "VARIANTEN", [(m.NAME, m.TITEL, {})]):
        _eine(m, name, titel, kw, mit_bogen, ordner, vorschau)


def _eine(m, name, titel, kw, mit_bogen, ordner, vorschau):
    bilder = [b.image() for b in m.bilder(**kw)]
    assert len(bilder) <= MAX_BILDER, f"{name}: {len(bilder)} Bilder"
    ziel = os.path.join(ordner, f"{name}_64x16.gif")
    tmp = ziel + ".neu.gif"                     # erst fertig schreiben, dann tauschen
    n = speichern(bilder, tmp)
    os.replace(tmp, ziel)
    if vorschau:
        speichern(bilder, os.path.join(VORSCHAU if ordner == GIFS else ordner, f"{name}_64x16_vorschau.gif"),
                  faktor=8)
    if mit_bogen:
        bogen(bilder, os.path.join(LED if ordner == GIFS else ordner, f"{name}_bogen.png"))
    print(f"{name}_64x16.gif: {len(bilder)} Bilder, {n} Farben – {titel}")


if __name__ == "__main__":
    argv = sys.argv[1:]
    ordner = GIFS
    if "--ziel" in argv:
        i = argv.index("--ziel")
        ordner = argv[i + 1]
        del argv[i:i + 2]
    args = [a for a in argv if not a.startswith("--")]
    for name in args or ANIMATIONEN:
        erzeugen(name, "--bogen" in argv, ordner, "--ohne-vorschau" not in argv)
