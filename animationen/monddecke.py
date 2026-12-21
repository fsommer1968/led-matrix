"""Vor jedem Knall zieht sich der Mond die Wolke wie eine Bettdecke über den Kopf und blinzelt dann mit einem Auge darüber hinweg. Bei der letzten, schönsten Rakete vergisst er das Verstecken und strahlt über das ganze Gesicht."""
import math

from szene import szene
from _pfad import pfad
from basis import mischen

NAME = "monddecke"
TITEL = "Der Mond unter der Decke"
MODELL = "Opus 5.6"

HIMMEL, MOND, RAND, DUNKEL, WANGE, MUND = (4, 5, 26), (255, 225, 110), (225, 170, 40), (60, 30, 0), (255, 130, 90), (190, 30, 20)
WOLKE, KANTE, SCHATTEN = (150, 165, 215), (230, 236, 255), (95, 108, 165)
MX = 32
HALB = (2, 4, 5, 5, 6, 6, 6, 6, 6, 5, 5, 4, 2)       # der runde Mond, Zeile 1 bis 13
STEIGT = 14
# Raketen: Start, x, y, Farbe
RAKETEN = ((18, 8, 5, (255, 0, 160)), (76, 55, 5, (0, 200, 255)), (134, 8, 5, (0, 230, 80)))
SCHLUSS = 186
FINALE = ((SCHLUSS, 55, 5, (255, 200, 0)), (SCHLUSS + 4, 8, 5, (255, 60, 20)), (SCHLUSS + 27, 55, 5, (190, 90, 255)))
# Oberkante der Wolke: 11 = Kinn frei, 1 = ganz zugedeckt, 7 = ein Auge schaut heraus
DECKE = [(0, 11, 0)]
for _t, *_ in RAKETEN:
    DECKE += [(_t + 5, 11 if _t == 18 else 7, 0), (_t + 11, 1, 0), (_t + STEIGT + 16, 1, 0), (_t + STEIGT + 24, 7, 0)]
DECKE += [(SCHLUSS + 6, 7, 0), (SCHLUSS + 14, 11, 0), (240, 11, 0)]


def rakete(bild, f, t, x, y):
    u = f - t
    if 0 <= u < STEIGT:
        ry = 15 - (15 - y) * u / STEIGT
        bild.setze(x, ry, (255, 255, 255))
        bild.setze(x, ry + 1, (255, 170, 0))
        bild.setze(x, ry + 2, (200, 60, 0))


def bluete(bild, f, t, x, y, farbe):
    """Ein Kranz aus acht Strahlen, der aufgeht und verglüht."""
    u = f - t
    if 0 <= u < 28:
        c = mischen((0, 0, 0), farbe, 1 if u < 17 else 0.5 if u < 23 else 0.25)
        rad = min(5, 1 + u * 0.6)
        for k in range(8):
            w = k * math.pi / 4
            bild.setze(x + rad * math.cos(w), y + rad * math.sin(w), c)
            if u > 5:
                bild.setze(x + (rad - 2.2) * math.cos(w), y + (rad - 2.2) * math.sin(w), c)
        if u < 12:
            bild.setze(x, y, (255, 255, 255))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for x, y in ((2, 1), (4, 13), (61, 12)):
            b.setze(x, y, (150, 150, 190))
        for k, halb in enumerate(HALB):
            b.rechteck(MX - halb, 1 + k, 2 * halb + 1, 1, MOND)


def auge(bild, x, art, blick=0):
    """art: offen, zu, gross; blick schiebt den Blick zur Seite."""
    if art == "zu":
        bild.rechteck(x, 6, 3, 1, DUNKEL)
    elif art == "gross":                            # lachende Augen: kleine Bögen
        bild.setze(x, 6, DUNKEL)
        bild.setze(x + 1, 5, DUNKEL)
        bild.setze(x + 2, 6, DUNKEL)
    else:
        bild.rechteck(x + 1 + blick, 5, 2, 2, DUNKEL)


def wolke(bild, oben):
    """Die Wolke von der Zeile oben bis unten: Buckel am oberen Rand, runde Ecken, ein paar Bäusche."""
    unten = 14
    hoch = unten - oben + 1
    for k in range(hoch):
        von_unten = hoch - 1 - k
        halb = min(17, (9, 14, 16, 17)[k] if k < 4 else 17, (13, 16, 17)[von_unten] if von_unten < 3 else 17)
        bild.rechteck(MX - halb, oben + k, 2 * halb + 1, 1, SCHATTEN if von_unten == 0 else WOLKE)
    for x, breit, tief in ((23, 5, 0), (29, 7, 0), (37, 5, 0), (19, 4, 1), (42, 4, 1), (16, 2, 2), (47, 2, 2)):
        if tief < hoch - 1:
            bild.rechteck(x, oben + tief, breit, 1, KANTE)
    for x, tief in ((21, 5), (38, 4), (29, 7), (43, 8), (19, 9)):   # Bäusche: kleine helle Bögen
        if oben + tief + 1 < unten:
            bild.rechteck(x + 1, oben + tief, 3, 1, KANTE)
            bild.setze(x, oben + tief + 1, KANTE)
            bild.setze(x + 4, oben + tief + 1, KANTE)


def extra(bild, f, leer):
    for t, x, y, farbe in RAKETEN + FINALE:
        rakete(bild, f, t, x, y)
        bluete(bild, f, t + STEIGT, x, y, farbe)
    oben = round(pfad(f, DECKE)[0])
    strahlt = f >= SCHLUSS + STEIGT
    # wohin er schaut: zur nächsten Rakete
    naechste = next((x for t, x, _, _ in RAKETEN + FINALE if t <= f < t + STEIGT + 20), None)
    blick = 0 if naechste is None else 1 if naechste > 32 else -1
    if strahlt:
        for x in (27, 35):
            auge(bild, x, "gross")
        bild.rechteck(29, 8, 7, 1, MUND)            # das Lachen über das ganze Gesicht
        bild.rechteck(30, 9, 5, 1, MUND)
        bild.rechteck(31, 10, 3, 1, MUND)
        bild.rechteck(26, 8, 2, 1, WANGE)
        bild.rechteck(37, 8, 2, 1, WANGE)
    elif oben > 8:
        zu = 6 <= f < 10
        for x in (27, 34):
            auge(bild, x, "zu" if zu else "offen", blick)
        if SCHLUSS <= f:
            bild.rechteck(31, 9, 3, 2, MUND)        # oh!
        else:
            bild.rechteck(31, 10, 3, 1, DUNKEL)
            bild.setze(30, 9, DUNKEL)
            bild.setze(34, 9, DUNKEL)
    else:                                           # nur ein Auge schaut über die Decke
        auge(bild, 27, "zu")
        auge(bild, 34, "offen", blick)
    wolke(bild, oben)
    if oben < 10:                                   # zwei Händchen halten sie fest
        for x in (22, 40):
            bild.rechteck(x, oben, 3, 2, MOND)
            bild.rechteck(x, oben + 1, 3, 1, RAND)


bilder = szene("kammer", [], ende=240, hinten=hinten, extra=extra)
