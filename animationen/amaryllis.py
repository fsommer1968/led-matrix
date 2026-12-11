"""Die Amaryllis schießt in die Höhe und öffnet ihre riesige rote Blüte. Der Kater muss daran schnuppern – und kräftig niesen."""
from basis import GELB, WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "amaryllis"
TITEL = "Die Amaryllis"
MODELL = "Opus 5.5"

KNOSPE = ["..g..", ".ggg.", ".rgr.", "..g.."]
HALB = ["r...r", "rr.rr", "rrrrr", ".rrr.", "..g.."]
BLUETE = ["..rr...rr..", ".rrrr.rrrr.", "rrrRrrrRrrr", "rrRwyyywRrr", "rrrRyyyRrrr", ".rrrRrRrrr.", "..rr.r.rr..", ".....g....."]
FARBEN = {"g": (0, 160, 50), "r": (255, 0, 30), "R": (170, 0, 20), "w": WEISS, "y": GELB}
NIES = 184


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(52, 1, 11, 9, (120, 60, 16))  # Fenster
        b.rechteck(53, 2, 9, 7, (0, 4, 40))
        for k in range(4):
            b.setze(53 + (k * 5 + f // 9) % 9, 2 + (k * 3 + f // 5) % 7, (200, 210, 240))
        b.rechteck(57, 1, 1, 9, (120, 60, 16))
        b.rechteck(30, 10, 9, 1, (225, 100, 40))  # Topf
        b.rechteck(31, 11, 7, 2, (180, 70, 25))


def extra(bild, f, leer):
    oben = round(zwischen(f, 14, 92, 9, 5))
    for y in range(oben, 10):
        bild.setze(34, y, (0, 160, 50))
    blatt = round(zwischen(f, 24, 70, 0, 4))
    for k in range(blatt):
        for s in (-1, 1):
            bild.setze(34 + s * (1 + k), 9 - k + (k > 2), (0, 120, 40))
    if f >= 50:
        if f < 104:
            bild.figur(32, oben - 3, KNOSPE, FARBEN)
        elif f < 118:
            bild.figur(32, oben - 4, HALB, FARBEN)
        else:
            wack = 1 if NIES <= f < NIES + 12 and f // 2 % 2 else 0
            bild.figur(29 + wack, 0, BLUETE, FARBEN)
    u = f - NIES
    if 0 <= u < 34:                             # Blütenstaub
        for k in range(12):
            bild.setze(30 + (k * 7) % 13 - 4 - u / 3, 3 + (k * 5) % 6 + u / 6, GELB)


bilder = szene("kammer", [
    fig("kater", P(0, 9, haltung="sitzt", **R), P(118, 9, **R), P(134, 18, **R), P(150, 23, haltung="aufgerichtet", **R), P(NIES, 23, haltung="buckel", bewegung="wackeln", **R), P(NIES + 8, 23, haltung="springt", bogen=4, **L), P(NIES + 22, 10, haltung="sitzt", **R), P(254, 10))],
    [eff("ausruf", 104, 16, 13, 2), eff("frage", 152, 20, 16, 1), eff("ausruf", NIES - 2, 16, 14, 1), eff("herz", 224, 26, 17, 4)], hinten=hinten, extra=extra)
