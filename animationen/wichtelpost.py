"""Wichtelpost: In der Poststube beim Weihnachtsmann endet oben links eine dicke gläserne
Rohrpost-Röhre mit Messingmündung. Ein Wunschzettel saust durch die Röhre herein, fällt aus der
Mündung, und der Wichtel (rote Zipfelmütze, grüner Kittel) fängt ihn mit ausgestreckten Armen auf.
Er trägt ihn unter das Wandregal mit den fünf Fächern, hüpft und steckt ihn in das Fach, dessen
Schild die Farbe des Siegels hat, dann läuft er zurück zur Röhre. Drei Zettel je Runde; hinten
holt der Weihnachtsmann die Post ab (das Fach leuchtet kurz warm auf, der Zettel ist weg) –
255 Bilder, die Runde schließt ohne Sprung.

Neu gezeichnet (07.12.2026): ein großer Wichtel (9 Zeilen hoch, 5 breit) statt zwei winziger,
die Röhre fünf Zeilen dick mit Mündung nach unten, das Regal als helle Holzfächer an der Wand über
dem Laufweg, sodass der Wichtel nie etwas verdeckt. Sparsam: dunkle Wand in einer Fläche, eine
Bodenzeile, Röhre und Fächer aus gleichen Nachbarspalten.
"""
from basis import HAUT, ROT, SCHWARZ, WEISS, Bild

NAME = "wichtelpost"
TITEL = "Wichtelpost per Rohrpost"
MODELL = "Fable xhigh"

# ── Farben ─────────────────────────────────────────────────────────
WAND = (0, 4, 30)
BODEN = (49, 19, 0)
GLAS = (70, 130, 170)                          # Rand der Röhre
GLANZ = (20, 60, 85)                           # Lichtstreifen im Glas
INNEN = (0, 22, 34)                            # Innenraum der Röhre
MESSING = (230, 150, 0)
HOLZ = (82, 40, 4)                             # Bretter des Regals
POST = (165, 170, 190)                         # Zettel, die schon im Fach liegen
SCHEIN = (230, 160, 20)                        # Licht von hinten, wenn abgeholt wird
SCHIMMER = (120, 70, 0)                        # … beim Auf- und Zugehen der Klappe
KITTEL = (0, 170, 0)
BEIN = (150, 0, 20)
AUGE = (50, 25, 10)
SIEGEL = [(0, 60, 255), ROT, (255, 150, 0), (0, 200, 60), (170, 0, 255)]     # Schild je Fach

# ── Aufbau ─────────────────────────────────────────────────────────
MUND_X = 11                                    # Mündung der Röhre, innen 5 breit (Spalten 11..15)
REGAL_X, TEILUNG, FAECHER = 22, 8, 5           # Regal: Spalten 22..62, je Fach innen 7 breit, 4 hoch
WARTE_X = MUND_X - 6                           # hier steht der Wichtel unter der Röhre
ZIELE = (1, 3, 0)                              # in diese Fächer kommen die drei Zettel der Runde
FEST = (2, 4)                                  # hier liegt immer Post

# Wichtel (Blick nach rechts): m Mütze, h Haut, a Auge, j Kittel, b Bein
KOPF = ["..m....",
        ".mmm...",
        "mmmmm..",
        ".hhah..",
        ".hhhh.."]
RUMPF = [".jjjj..",
         ".jjjj.."]
BEINE = {"weit": [".b..b..", ".b..b.."], "eng": ["..bb...", "..bb..."], "hocke": [".b..b.."]}
# Arme: (Spalte, Zeile, Zeichen) über dem Grundbild
ARME = {"ab": [],
        "schwung_vor": [(5, 6, "h")],
        "schwung_rueck": [(0, 6, "h")],
        "vor": [(5, 6, "j"), (6, 6, "h")],
        "halb": [(5, 5, "j"), (6, 5, "h")],
        "schraeg": [(5, 5, "j"), (6, 4, "h")],
        "hoch": [(5, 4, "j"), (5, 3, "j")],
        "gestreckt": [(5, 4, "j"), (5, 3, "j"), (5, 2, "h")]}
FARBEN = {"m": ROT, "h": HAUT, "a": AUGE, "j": KITTEL, "b": BEIN}


def fach_mitte(i):
    return REGAL_X + TEILUNG * i + 4


def brief(bild, x, y, siegel, farbe=WEISS, hoch=3):
    """Wunschzettel: Umschlag 5×3 mit farbigem Siegel in der Mitte (in der Röhre nur 2 hoch)."""
    bild.rechteck(x, y, 5, hoch, farbe)
    bild.setze(x + 2, y + hoch - 2, siegel)


def roehre(bild):
    """Glasröhre von links, vier Zeilen dick; rechts biegt sie nach unten zur Messingmündung."""
    bild.rechteck(0, 0, MUND_X + 5, 1, GLAS)
    bild.rechteck(0, 1, MUND_X + 5, 1, GLANZ)
    bild.rechteck(0, 2, MUND_X + 5, 1, INNEN)
    bild.rechteck(0, 3, MUND_X - 1, 1, GLAS)
    bild.rechteck(MUND_X, 3, 5, 3, INNEN)                            # Bogen nach unten
    bild.rechteck(MUND_X - 1, 3, 1, 2, GLAS)
    bild.rechteck(MUND_X + 5, 1, 1, 4, GLAS)
    bild.rechteck(3, 0, 1, 4, MESSING)                               # Muffe
    bild.rechteck(MUND_X - 2, 5, 2, 1, MESSING)                      # Flansch der Mündung
    bild.rechteck(MUND_X + 5, 5, 2, 1, MESSING)


def regal(bild, inhalt):
    """Wandregal; inhalt[i] = None (leer), 0 (Zettel liegt da) oder 1.. (Schritt beim Abholen)."""
    bild.rechteck(REGAL_X, 0, TEILUNG * FAECHER + 1, 6, HOLZ)
    for i in range(FAECHER):
        x0 = REGAL_X + TEILUNG * i + 1
        schritt = inhalt[i]
        if not schritt:
            bild.rechteck(x0, 1, 7, 4, SCHWARZ)
            if schritt == 0:
                brief(bild, x0 + 1, 2, SIEGEL[i], POST)
        else:                                                        # hinten geht die Klappe auf
            bild.rechteck(x0, 1, 7, 4, SCHEIN if 1 < schritt < 8 else SCHIMMER)
            if schritt < 4:
                brief(bild, x0 + 1, 2, SIEGEL[i])
            elif schritt < 6:                                        # der Zettel wird nach hinten gezogen
                bild.rechteck(x0 + 2, 3, 3, 2, WEISS)
        bild.rechteck(x0 + 2, 5, 3, 1, SIEGEL[i])                    # Schild am Brett


def wichtel(bild, x, y, arm="ab", beine="weit", links=False, zipfel=0):
    """x = linke Spalte des Körpers, y = Mützenspitze (im Stand 6); zipfel -1 = Spitze weht nach."""
    zeilen = [list(z) for z in KOPF + RUMPF + BEINE[beine]]
    if zipfel:
        zeilen[0] = list(".m....." if zipfel < 0 else "...m...")
    for dx, dy, c in ARME[arm]:
        zeilen[dy][dx] = c
    if beine == "hocke":
        y += 1
    bild.figur(x - (2 if links else 0), y, ["".join(z) for z in zeilen], FARBEN, spiegeln=links)


def drehbuch():
    """Je Bild: (x, hoch, Arm, Beine, links, Zipfel, Brief) mit Brief = None oder (x, y, Fach).
    Dazu die Bilder, in denen ein Zettel ins Fach kommt: {Fach: Bild}."""
    szenen, abgelegt = [], {}
    pausen = [2, 2, 2]
    for nr, fach in enumerate(ZIELE):
        ziel = fach_mitte(fach) - 7
        weg = ziel - WARTE_X
        for _ in range(pausen[nr]):                                  # wartet mit ausgestreckten Armen
            szenen.append((WARTE_X, 0, "vor", "weit", False, 0, None))
        for y in range(2, 10):                                       # der Zettel fällt aus der Mündung
            szenen.append((WARTE_X, 0, "vor", "weit", False, 0, (MUND_X, y, fach)))
        for hocke in (True, True, False):                            # gefangen: federt in den Knien
            szenen.append((WARTE_X, 0, "vor", "hocke" if hocke else "weit", False, 1 if hocke else 0,
                           (MUND_X, 10 if hocke else 9, fach)))
        schritte = -(-weg * 4 // 3)
        for i in range(schritte):                                    # trägt ihn unter das Fach
            x = WARTE_X + min(weg, (3 * i + 5) // 4)                 # drei Spalten in vier Bildern
            szenen.append((x, 0, "vor", "eng" if (i // 4) % 2 else "weit", False, -1, (x + 6, 9, fach)))
        for hoch, arm, dx, by in ((0, "halb", 6, 8), (0, "schraeg", 6, 7), (0, "hoch", 5, 6),
                                  (-1, "hoch", 5, 7), (1, "hoch", 5, 5), (2, "gestreckt", 5, 3)):
            szenen.append((ziel, max(hoch, 0), arm, "hocke" if hoch < 0 else "weit", False, 0,
                           (ziel + dx, by, fach)))                   # hebt ihn, holt Schwung, hüpft
        abgelegt[fach] = len(szenen)                                 # ab hier liegt er im Fach
        for hoch, arm, links, zipfel in ((2, "gestreckt", False, 0), (2, "gestreckt", False, 0),
                                         (1, "hoch", False, 1), (0, "vor", False, 1), (0, "ab", False, 0),
                                         (0, "ab", False, 0), (0, "ab", True, 0)):
            szenen.append((ziel, hoch, arm, "weit", links, zipfel, None))
        for i in range(weg):                                         # läuft zurück zur Röhre
            eng = (i // 3) % 2
            x = ziel - i - 1
            szenen.append((x, 0, "schwung_vor" if eng else "schwung_rueck",
                           "eng" if eng else "weit", True, -eng, None))                 # der Zipfel wippt
        szenen.append((WARTE_X, 0, "ab", "weit", False, 0, None))    # dreht sich um
    assert len(szenen) == 255, len(szenen)
    return szenen, abgelegt


ROHR_WEG = [-4, -1, 2, 5, 8, 10, 11]           # der Zettel in der Röhre (linke Spalte), dann fällt er
ABHOLEN = {1: 182, 3: 24, 0: 134}              # Fach: Bild, in dem hinten abgeholt wird (9 Bilder lang)


def bilder():
    szenen, abgelegt = drehbuch()
    fall_ab = [f for f in range(255) if szenen[f][6] and not szenen[f - 1][6]]
    liste = []
    for f in range(255):
        x, hoch, arm, beine, links, zipfel, post = szenen[f]
        bild = Bild(WAND)
        bild.rechteck(0, 15, 64, 1, BODEN)
        roehre(bild)
        inhalt = [0 if i in FEST else None for i in range(FAECHER)]
        for fach in ZIELE:
            seit = (f - abgelegt[fach]) % 255
            dauer = (ABHOLEN[fach] - abgelegt[fach]) % 255
            if seit < dauer + 9:
                inhalt[fach] = max(0, seit - dauer + 1)
        regal(bild, inhalt)
        for nr, start in enumerate(fall_ab):                         # der nächste Zettel saust durch die Röhre
            vor = (start - f) % 255
            if 1 <= vor <= len(ROHR_WEG):
                brief(bild, ROHR_WEG[-vor], 1, SIEGEL[ZIELE[nr]], hoch=3 if vor == 1 else 2)
        wichtel(bild, x, 6 - hoch, arm, beine, links, zipfel)
        if post:
            brief(bild, post[0], post[1], SIEGEL[post[2]])
        liste.append(bild)
    return liste
