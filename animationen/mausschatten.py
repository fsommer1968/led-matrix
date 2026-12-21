"""Im Kerzenschein wächst an der Wand ein riesiger Schatten mit runden Ohren, und die Katze macht vor Schreck einen Buckel. Doch je näher es kommt, desto kleiner wird das Ungeheuer, bis nur noch das winzige Mäuschen vor ihr steht und winkt."""
import math

from szene import eff, flamme, gestalt, szene
from _pfad import pfad

NAME = "mausschatten"
TITEL = "Der große Mausschatten"
MODELL = "Opus 5.6"

WAND, SCHATTEN, BODEN, DIELE = (105, 38, 95), (14, 2, 22), (150, 80, 14), (80, 38, 6)
WACHS, WACHS_D, TELLER = (230, 20, 40), (150, 0, 30), (255, 200, 0)
KF = dict(gestalt("tiger")[1], a=(130, 34, 0))
SITZT = [gestalt("tiger", "sitzt", k)[0] for k in range(2)]
BUCKEL = gestalt("tiger", "buckel")[0]
MF = {"b": (200, 200, 215), "a": (255, 110, 150), "k": (10, 10, 20), "n": (255, 60, 110)}
# das Mäuschen, 7 breit und nur 5 hoch, Blick nach rechts
MAUS = [[".aa.aa.", ".abbab.", "bbbbkbn", "bbbbbb.", ".b..b.."], [".aa.aa.", ".abbab.", "bbbbkbn", "bbbbbb.", "..bb..."]]
WINKT = [[".aa.aa..b", ".abbab.bb", "bbbbkbnb.", "bbbbbbb..", ".b..b...."], [".aa.aa...", ".abbab...", "bbbbkbn.b", "bbbbbbbbb", ".b..b...."]]
KERZE = 4                                           # linke Kante der Kerze
WEG = [(0, -8, 0), (24, -8, 0), (60, 10, 0), (98, 13, 0), (160, 41, 0), (240, 41, 0)]    # linke Kante des Mäuschens
SCHRECK, KLEIN, GRUESST = 62, 150, 172


def schatten(bild, mitte, hoch):
    """Der Mausschatten: hoch Zeilen hoch, steht auf Zeile 12, Blick nach rechts."""
    s = hoch / 5
    for y in range(0, 13):
        for x in range(64):
            u, v = (x + 0.5 - mitte) / s, (12.5 - y) / s        # 0..5 von den Füßen zu den Ohren
            ohr = (u + 1.35) ** 2 + (v - 3.9) ** 2 < 1.05 or (u - 1.45) ** 2 + (v - 3.9) ** 2 < 1.05
            kopf = ((u - 0.6) / 2.5) ** 2 + ((v - 2.3) / 1.35) ** 2 < 1
            nase = 1 < u < 3.7 and abs(v - 2.1) < 0.5
            leib = ((u + 1.2) / 2.6) ** 2 + ((v - 1.7) / 1.4) ** 2 < 1
            bein = v < 1 and (0.4 < abs(u + 0.6) < 1.7)
            if ohr or kopf or nase or leib or bein:
                bild.setze(x, y, SCHATTEN)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, WAND)
        b.rechteck(0, 13, 64, 1, BODEN)
        b.rechteck(0, 14, 64, 2, DIELE)
        b.rechteck(KERZE, 7, 4, 5, WACHS)
        b.rechteck(KERZE + 3, 7, 1, 5, WACHS_D)
        b.rechteck(KERZE - 2, 12, 8, 1, TELLER)
        flamme(b, f if b is bild else 0, KERZE + 1, 6)


def extra(bild, f, leer):
    x = pfad(f, WEG)[0]
    laeuft = pfad(f + 1, WEG)[0] != x
    mx = round(x)
    # je näher an der Kerze, desto größer der Schatten
    hoch = pfad(f, [(0, 13.2, 0), (98, 13.2, 0), (160, 5, 0), (240, 5, 0)])[0]
    mitte = pfad(f, [(24, -13, 0), (60, 24, 0), (98, 27, 0), (160, 43, 0), (240, 43, 0)])[0]
    if 24 < f < GRUESST - 8:
        schatten(bild, mitte, hoch)
        bild.rechteck(KERZE, 7, 4, 5, WACHS)        # die Kerze steht davor
        bild.rechteck(KERZE + 3, 7, 1, 5, WACHS_D)
        flamme(bild, f, KERZE + 1, 6)
    if f > 24:
        zeilen = MAUS[(f // 4) % 2 if laeuft else 0]
        if f >= GRUESST:
            zeilen = WINKT[(f // 6) % 2]
        bild.figur(mx, 8, zeilen, MF)
    # die große Katze
    def sitzt(zu):
        zeilen = list(SITZT[(f // 10) % 2])
        if zu:
            zeilen[2] = zeilen[2].replace("c", "e")
        bild.figur(54, 3, zeilen, KF)

    if f < SCHRECK:
        sitzt(f < 44 and (f // 12) % 3 != 0)        # sie döst und blinzelt
    elif f < KLEIN:
        u = f - SCHRECK
        sprung = 2 if u < 6 else 0
        bild.figur(46 + (f // 2) % 2, 2 - sprung, BUCKEL, KF, spiegeln=True)
    else:
        sitzt(f >= GRUESST + 20 and (f // 10) % 3 != 0)    # erleichtert die Augen zu


bilder = szene("kammer", [],
    [eff("ausruf", SCHRECK, 22, 43, 0), eff("frage", KLEIN + 4, 18, 50, 0), eff("herz", GRUESST + 16, 40, 49, 4)],
    ende=240, hinten=hinten, extra=extra)
