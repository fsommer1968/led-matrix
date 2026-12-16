"""Der kleine Engel ist in der Mondsichel eingeschlafen und schnarcht leise vor sich hin. Da hüpft ein vorwitziger Stern von Wolke zu Wolke herbei, landet ihm mitten auf dem Kopf, und der Engel fährt hoch und singt sofort los, als wäre nichts gewesen."""
import math

from szene import P, R, L, eff, fig, gestalt, schnarchen, sternchen, szene
from _pfad import pfad

NAME = "engel_wecker"
TITEL = "Sternwecker"
MODELL = "Opus 5.5"

MX, MY = 22, 4                                      # linke obere Ecke des Mondes
EX, EY = MX + 3, MY + 1                             # Engel in der Sichel
HIMMEL, FUNKEL, MOND = (4, 6, 30), (150, 150, 190), (130, 100, 30)
LANDET, SINGT = 118, 132
HUEPFER = [(56, 66), (76, 52), (96, 40), (LANDET, EX + 3)]   # Landepunkte des Sterns (Bild, x)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for sx, sy in ((4, 3), (12, 12), (47, 2), (58, 11), (16, 6)):
            b.setze(sx, sy, FUNKEL)
        b.figur(MX, MY, gestalt("mond")[0], {"m": MOND})       # gedämpft, damit der Engel heraussticht


def sternweg(f):
    """Der Stern hüpft in Bögen von rechts heran und sitzt dann auf dem Kopf."""
    if f < HUEPFER[0][0] - 12:
        return None
    if f >= LANDET:
        if f < SINGT:
            return EX + 3, EY - 2
        return EX + 9, EY - 1 - round(math.sin(f / 6))   # tanzt neben dem singenden Engel
    t0, x0 = HUEPFER[0][0] - 12, 70
    for t1, x1 in HUEPFER:
        if f < t1:
            p = (f - t0) / (t1 - t0)
            y1 = EY - 2 if t1 == LANDET else 12
            y0 = 12 if t0 != HUEPFER[0][0] - 12 else 12
            return round(x0 + (x1 - x0) * p), round(y0 + (y1 - y0) * p - 9 * math.sin(math.pi * p))
        t0, x0 = t1, x1
    return None


def extra(bild, f, leer):
    y = EY
    if LANDET <= f < LANDET + 8:                        # fährt erschrocken hoch
        y -= 2 if f < LANDET + 5 else 1
    if f >= SINGT:
        zeilen, farben = gestalt("engel", "singt")
        if (f // 8) % 2:
            y -= 1
    else:
        zeilen, farben = gestalt("engel")
        zeilen = zeilen[:1] + ["..hhh.."] * 2 + zeilen[3:]
    bild.figur(EX, y, zeilen, farben)
    if f < LANDET:
        schnarchen(bild, f, EX + 6, EY - 4)
    s = sternweg(f)
    if s:
        sternchen(bild, *s)


bilder = szene("kammer", [],
    [eff("ausruf", LANDET + 2, 12, EX - 2, 0), eff("note", SINGT + 4, 18, EX + 12, 4), eff("note", SINGT + 30, 18, EX + 13, 3),
     eff("note", SINGT + 56, 18, EX + 12, 4), eff("note", SINGT + 82, 18, EX + 14, 3), eff("herz", 212, 24, MX - 4, 6)],
    ende=240, extra=extra, hinten=hinten)
