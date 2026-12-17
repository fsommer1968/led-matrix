"""Zwei Kinder schwingen in der Silvesternacht eine lange bunte Luftschlange als Springseil, und der Hase hüpft im Takt darüber. Beim großen Knall springt er vor Schreck so hoch, dass die Luftschlange zweimal unter ihm durchschwingt, bevor er wieder sicher im Schnee landet."""
import math

from szene import blume, eff, gestalt, szene

NAME = "luftschlangenseil"
TITEL = "Hasenhüpfen"
MODELL = "Opus 5.5"

LINKS, RECHTS, HAND = 9, 52, 11                     # Hände der beiden Kinder (Spalten) und ihre Zeile
FARBEN = ((255, 0, 160), (255, 220, 0), (0, 200, 255))
HX = 26                                             # linke Kante des Hasen
TAKT = 24                                           # Bilder je Umschwung
STEIGT, KNALL, SATZ, LANDET = 118, 136, 138, 162   # große Rakete, Knall, großer Sprung, Landung
HASE, SATZBILD = gestalt("hase", "geht"), gestalt("hase", "satz")
KIND_L, KIND_R = gestalt("kind_rot"), gestalt("kind_gelb")


def phase(f):
    """Winkel der Luftschlange; 0 = ganz unten. Während des großen Sprungs schwingt sie doppelt so schnell."""
    schnell = min(max(f - SATZ, 0), LANDET - SATZ)
    return 2 * math.pi * (f + schnell) / TAKT


def seil(bild, w, vorn):
    """Die Luftschlange als Bogen zwischen den Händen; vorn: nur die vordere Hälfte des Umschwungs."""
    if (math.sin(w) >= 0) != vorn:
        return
    tief = -1.5 + 3.5 * math.cos(w)                # +2: liegt am Boden, −5: hoch über dem Hasen
    for x in range(LINKS, RECHTS + 1):
        s = (x - LINKS) / (RECHTS - LINKS)
        bild.setze(x, round(HAND + tief * 4 * s * (1 - s)), FARBEN[(x // 3) % 3])


def hinten(bild, f, leer):
    for b in (bild, leer):                          # Nachthimmel und Schnee im Schatten, damit der weiße Hase heraussticht
        b.rechteck(0, 0, 64, 13, (4, 6, 30))
        b.rechteck(0, 13, 64, 3, (60, 70, 120))
        b.rechteck(0, 13, 64, 1, (105, 118, 165))
        for sx, sy in ((24, 1), (31, 5), (40, 2)):
            b.setze(sx, sy, (150, 150, 190))


def aufstieg(bild, f, t, dauer, x, y):
    u = f - t
    if 0 <= u < dauer:
        yy = 12 - u * (12 - y) // dauer
        bild.setze(x, yy, (255, 230, 150))
        bild.setze(x, yy + 1, (255, 90, 0))


def extra(bild, f, leer):
    for t, x, y, farbe in ((30, 56, 3, (0, 200, 255)), (74, 6, 2, (255, 0, 160)), (204, 57, 3, (120, 255, 80))):
        # kleines Feuerwerk über den Kindern
        aufstieg(bild, f, t - 10, 10, x, y)
        blume(bild, f, t, x, y, farbe, 3)
    aufstieg(bild, f, STEIGT, KNALL - STEIGT, 17, 3)    # die große Rakete, ihr Knall und zwei Nachzügler
    for k, (x, y, farbe, r) in enumerate(((17, 3, (255, 255, 230), 6), (44, 3, (255, 40, 20), 5), (56, 2, (255, 220, 0), 3))):
        blume(bild, f, KNALL + k * 5, x, y, farbe, r)
    w = phase(f)
    seil(bild, w, vorn=False)
    if SATZ <= f < LANDET:                              # großer Satz bis unter den Himmel
        p = (f - SATZ) / (LANDET - SATZ)
        y = round(8 - 8 * min(1, 2.2 * math.sin(math.pi * p)))
        bild.figur(HX - 1, y, *SATZBILD)
    else:
        hoch = round(3.4 * max(0, math.cos(w)) ** 0.7)   # hüpft, während die Luftschlange unten durchschwingt
        if LANDET <= f < LANDET + 6:
            hoch = 0
        zeilen, farben = SATZBILD if hoch >= 2 else HASE
        bild.figur(HX, 8 - hoch + (1 if hoch >= 2 else 0), zeilen, farben)
    seil(bild, w, vorn=True)
    bild.figur(LINKS - 5, 6, *KIND_L)
    bild.figur(RECHTS - 1, 6, *KIND_R, spiegeln=True)


bilder = szene("kammer", [],
    [eff("herz", LANDET + 6, 36, HX + 5, 4)],
    ende=240, hinten=hinten, extra=extra)
