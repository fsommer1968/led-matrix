"""In einer klaren Winternacht fliegt eine Hexe auf ihrem Besen über den verschneiten Kandel. Wo sie vorbeizieht, rieselt glitzernder Schnee auf den Gipfel."""
from szene import szene
from _winterbild import winterhimmel
import math

NAME = "kandelhexe"
TITEL = "Die Hexe über dem Kandel"
MODELL = "Opus 5.5"

HEXE = (["..k.....", ".kkk....", "..hk....", "bbkkkbbb", "..k.k..."],
        {"k": (150, 70, 200), "h": (150, 230, 120), "b": (220, 160, 70)})


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=16)
        b.rechteck(54, 1, 3, 3, (240, 240, 200))        # Mond
        for x in range(64):                             # Kandel mit Felsen am Gipfel
            h = 5 + abs(x - 26) // 4
            b.rechteck(x, h, 1, 16 - h, (215, 222, 242))
        b.rechteck(24, 4, 4, 2, (110, 100, 110))


def bahn(f):
    p = (f % 120) / 120
    return round(-8 + 80 * p), round(2 + 1.5 * math.sin(p * 9))


def extra(bild, f, leer):
    x, y = bahn(f)
    zeilen, farben = HEXE
    bild.figur(x, y, zeilen, farben, False)
    for k in range(1, 9):                               # Glitzerschnee hinter ihr
        g = f - k * 3
        if g < 0 or (g % 120) > f % 120:
            continue
        gx, gy = bahn(g)
        bild.setze(gx + 1, gy + 4 + k, (230, 235, 255) if k % 2 else (255, 230, 150))


bilder = szene("kammer", [], ende=240, hinten=hinten, extra=extra)
