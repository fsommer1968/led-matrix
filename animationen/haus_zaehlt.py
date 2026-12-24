"""In dem riesigen Haus gehen die Fenster an und aus, und auf einmal bilden sie eine große 3, dann eine 2 und dann eine 1. Die Maus zählt staunend mit, bei der Null leuchtet es ringsum, und das Feuerwerk platzt. Da werden aus den Fenstern zwei Augen und ein Mund, und das ganze Haus lacht sie an."""
import random

from szene import szene
from _beiwerk import ausruf, frage
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _setzkasten import aufstieg, feuerblume, nacht

NAME = "haus_zaehlt"
TITEL = "Das Haus zählt mit"
MODELL = "Opus 5.6"

WAND, DACH, AUS, AN, ROSA = (84, 62, 136), (120, 92, 180), (44, 34, 92), (255, 226, 110), (255, 110, 150)
X0 = 13                                                 # linke Kante des Hauses, 13 Fenster breit und 7 hoch
DREI, ZWEI, EINS, NULL, GESICHT, ENDE = 58, 86, 114, 142, 178, 268
Z = {
    3: ["11111", "00001", "00001", "01111", "00001", "00001", "11111"],
    2: ["11111", "00001", "00001", "11111", "10000", "10000", "11111"],
    1: ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
    0: ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
}
LACHT = ["0000000000000", "0011000001100", "0011000001100", "0000000000000", "0100000000010", "0011000001100", "0000111110000"]
ZWINKERT = ["0000000000000", "0011000000000", "0011000011110", "0000000000000", "0100000000010", "0011000001100", "0000111110000"]
FEUER = ((6, 6, 3, 3, (255, 90, 150)), (12, 58, 5, 4, (255, 214, 60)), (34, 5, 3, 3, (110, 220, 255)), (42, 58, 6, 4, (140, 240, 130)), (64, 6, 3, 3, (255, 150, 60)), (72, 58, 5, 4, (230, 120, 255)), (92, 5, 3, 3, (140, 240, 130)))


def hinten(bild, f, leer):
    nacht(bild, leer, ((2, 1), (10, 5), (55, 3), (61, 8)), boden=14)


def licht(f, s, r):
    """Brennt im Fenster (Spalte, Reihe) Licht?"""
    if f < DREI - 12:                                   # alle paar Bilder geht irgendwo eines an oder aus
        return random.Random(s * 31 + r * 17 + f // 14 * 7).random() < 0.3
    if f < DREI:
        return False
    if f < GESICHT - 4:
        t, n = next((t, n) for t, n in ((NULL, 0), (EINS, 1), (ZWEI, 2), (DREI, 3)) if f >= t)
        if n and f - t >= 22:                           # vor der nächsten Zahl wird es kurz dunkel
            return False
        if n == 0 and (f // 6) % 2 and f > NULL + 8 and s in (0, 1, 11, 12):
            return True
        return 4 <= s < 9 and Z[n][r][s - 4] == "1"
    m = ZWINKERT if f % 50 < 8 and f > GESICHT + 20 else LACHT
    return m[r][s] == "1"


def extra(bild, f, leer):
    for t, x, y, r, c in FEUER:
        if x > 32:
            aufstieg(bild, f - NULL - t + 12, x, y, 13, 12)
        feuerblume(bild, f - NULL - t, x, y, c, r, 28)
    bild.rechteck(X0 - 1, 0, 40, 14, WAND)
    bild.rechteck(X0 - 2, 0, 1, 14, DACH)
    bild.rechteck(X0 + 39, 0, 1, 14, DACH)
    gesicht = f >= GESICHT - 4
    for s in range(13):
        for r in range(7):
            an = licht(f, s, r)
            c = AN if an else AUS
            if an and gesicht and r >= 4:
                c = ROSA
            bild.rechteck(X0 + 3 * s, 2 * r, 2, 1, c)
            if an and f >= DREI:                        # helle Fenster füllen auch die Fuge darunter
                bild.setze(X0 + 3 * s, 2 * r, c)
    x = wegpunkt(f, ((0, -5), (24, 6), (NULL + 10, 6)))
    hop = 1 if any(t <= f < t + 5 for t in (DREI, ZWEI, EINS)) else huepft(f, 1, 9) if f >= NULL + 6 else 0
    maus(bild, x, 13 - hop, f, schal=(90, 210, 255))
    if 30 <= f < DREI - 8:
        frage(bild, 5, 2)
    if DREI <= f < DREI + 14:
        ausruf(bild, 6, 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
