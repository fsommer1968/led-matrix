"""Die Skifahrerin fährt über einen Buckel, verliert dabei einen Ski, und der saust ganz allein den Hang hinunter. Sie hüpft auf einem Bein hinterher, doch unten steckt der Ski schon aufrecht im Schnee und wartet geduldig auf sie."""
import math

from szene import eff, gestalt, szene
from _pfad import pfad

NAME = "ski_ausreisser"
TITEL = "Der Ski haut ab"
MODELL = "Opus 5.5"

HIMMEL, SCHNEE, KANTE = (70, 120, 200), (165, 180, 225), (235, 242, 255)
SKI = (255, 150, 0)
FARBEN = gestalt("skifahrerin")[1]
FAEHRT = ["..aaa..", "..bbc..", "..ddd..", ".eddd..", "e.fff.."]
TIEF = [".......", "..aaa..", "..bbc..", ".ddde..", ".ffffe."]
RUDERT = ["e.aaa..", ".ebbc..", "..ddd..", "..ddd..", "..fff.."]
HUEPFT = ["..aaa..", "..bbc..", "e.ddd..", ".eddd..", "ff.f..."]   # das freie Bein angewinkelt
JUBELT = ["e.aaa.e", ".ebbce.", "..ddd..", "..ddd..", "..fff.."]
BUCKEL = {22: 1, 23: 2, 24: 2, 25: 1}
VERLIERT, STEHT_AUF, UNTEN, ANGEKOMMEN, DRAN = 58, 104, 92, 168, 184
FAHRERIN = [(0, -1), (VERLIERT, 19), (72, 19), (ANGEKOMMEN, 48), (240, 48)]
AUSREISSER = [(VERLIERT, 20), (UNTEN, 44), (STEHT_AUF - 4, 53), (240, 53)]


def hang(x):
    """Oberste Schneezeile in Spalte x: steiler Hang, unten flach."""
    return round(6 + 7 * min(44, max(0, x)) / 44)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for x in range(64):
            y = hang(x) - BUCKEL.get(x, 0)
            b.rechteck(x, y, 1, 16 - y, SCHNEE)
            b.setze(x, y, KANTE)


def ski(bild, x, laenge=6):
    """Liegender Ski ab Spalte x, er folgt dem Hang (vorn leicht hochgebogen)."""
    for i in range(laenge):
        bild.setze(x + i, hang(x + i) - 1 - BUCKEL.get(x + i, 0), SKI)
    bild.setze(x + laenge, hang(x + laenge) - 2, SKI)


def extra(bild, f, leer):
    x = round(pfad(f, [(t, x, 0) for t, x in FAHRERIN])[0])
    hebt = max(BUCKEL.get(x + 3, 0), BUCKEL.get(x + 4, 0))
    boden = hang(x + 3) - 1 - hebt                      # Zeile des Skis unter ihr
    hoch = 0
    if f < VERLIERT:
        zeilen = TIEF if (f // 12) % 2 else FAEHRT
    elif f < 72:                                        # rudert erschrocken mit den Stöcken
        zeilen = RUDERT if (f // 3) % 2 else FAEHRT
    elif f < ANGEKOMMEN:                                # hüpft auf einem Bein hinterher
        zeilen = HUEPFT
        hoch = round(2 * abs(math.sin(math.pi * (f - 72) / 12)))
    elif f < DRAN + 6:
        zeilen = FAEHRT
    else:
        zeilen = JUBELT if (f // 6) % 2 else FAEHRT
    unten = boden - hoch
    bild.figur(x, unten - len(zeilen), zeilen, FARBEN)
    if f < VERLIERT or f >= DRAN:
        ski(bild, x)                                    # beide Ski an den Füßen
    if VERLIERT <= f < DRAN:                            # der eine Ski, auf dem sie hüpft
        bild.rechteck(x + 1, unten, 5, 1, SKI)
    if VERLIERT <= f < STEHT_AUF:                       # der Ausreißer saust davon
        sx = round(pfad(f, [(t, x, 0) for t, x in AUSREISSER])[0])
        ski(bild, sx)
        if f < UNTEN and f % 4 < 2:                     # Schneestaub dahinter
            bild.setze(sx - 2, hang(sx - 2) - 2, KANTE)
    elif STEHT_AUF <= f < DRAN:                         # steckt aufrecht im Schnee und wartet
        neigt = -1 if 150 <= f < 166 and (f // 4) % 2 else 0
        if f >= ANGEKOMMEN + 4:                         # sie greift ihn sich
            neigt = -1
        bild.rechteck(57, 8, 1, 5, SKI)
        bild.setze(57 + neigt, 7, SKI)


bilder = szene("kammer", [],
    [eff("ausruf", VERLIERT, 14, 28, 1), eff("frage", 112, 20, 57, 1), eff("herz", DRAN + 10, 36, 52, 4)],
    ende=240, hinten=hinten, extra=extra)
