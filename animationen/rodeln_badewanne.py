"""Zwei Kinder rodeln in einer alten Badewanne den Hang hinunter, vorn sitzt die Gummiente. Unten springt die Wanne über eine Schneewelle und landet sicher im Tal."""
from basis import WEISS
from szene import eff, szene, zwischen

NAME = "rodeln_badewanne"
TITEL = "Rodeln in der Badewanne"
MODELL = "Opus 5.5"

START, SCHANZE = 40, 136
WANNE = [".wwwwwwww.", "wwwwwwwwww", ".wwwwwwww.", ".k......k."]
FW = {"w": (235, 235, 245), "k": (200, 160, 40)}
HAUT = (214, 173, 143)


def hang(x):
    return 5 + round(7 * min(x, 52) / 52)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, (4, 6, 30))
        for sx, sy in ((20, 1), (36, 0), (50, 2), (60, 5), (44, 4)):
            b.setze(sx, sy, (150, 150, 190))
        for x in range(64):
            y = hang(x)
            b.rechteck(x, y, 1, 16 - y, (120, 130, 175))
            b.setze(x, y, (215, 225, 250))
        b.rechteck(54, 11, 4, 1, (215, 225, 250))


def wx(f):
    if f < START:
        return 2
    p = min(1.0, (f - START) / (SCHANZE - START))
    return round(2 + 48 * p * p)


def extra(bild, f, leer):
    x = wx(f)
    y = hang(x + 5) - 4
    u = f - SCHANZE
    if 0 <= u < 24:                                     # der Sprung über die Welle
        x = round(50 + u * 0.6)
        y = round(8 - 8 * (u / 24) * (1 - u / 24) * 4 * 0.6)
    elif u >= 24:
        x, y = min(54, 52 + (u - 24) // 6), hang(60) - 4
    for kx, muetze in ((x + 2, (220, 20, 40)), (x + 5, (255, 0, 160))):
        bild.rechteck(kx, y - 2, 2, 1, muetze)
        bild.rechteck(kx, y - 1, 2, 1, HAUT)
    bild.figur(x, y, WANNE, FW)
    bild.rechteck(x + 8, y - 2, 2, 2, (255, 220, 0))    # die Gummiente
    bild.setze(x + 10, y - 1, (255, 120, 0))
    if START <= f < SCHANZE and (f // 3) % 2:           # Schneestaub
        bild.setze(x - 1, y + 3, WEISS)
        bild.setze(x - 2, y + 2, WEISS)


bilder = szene("kammer", [], [eff("ausruf", START - 10, 14, 6, 0), eff("stern", SCHANZE + 4, 20, 54, 0), eff("herz", SCHANZE + 40, 30, 50, 0), eff("herz", SCHANZE + 60, 30, 56, 0)],
               ende=240, hinten=hinten, extra=extra)
