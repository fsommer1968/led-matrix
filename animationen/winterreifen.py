"""Kaum fallen die ersten Flocken, wollen alle gleichzeitig Winterreifen: Vor der Werkstatt wächst eine lange Schlange. Der Mechaniker rollt Reifen um Reifen heraus."""
from basis import WEISS
from szene import eff, szene, zwischen

NAME = "winterreifen"
TITEL = "Der erste Schnee"
MODELL = "Opus 5.5"

SCHNEE = 30
AUTOS = [(40, (220, 30, 40)), (60, (40, 90, 230)), (80, (255, 200, 0)), (100, (0, 160, 80)), (120, (180, 0, 200))]
FLOCKEN = [((k * 37) % 64, (k * 11) % 16, 1 + k % 2) for k in range(14)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, (4, 6, 30))
        b.rechteck(0, 13, 64, 3, (70, 70, 85))
        b.rechteck(46, 1, 18, 12, (150, 150, 165))      # die Werkstatt
        b.rechteck(49, 5, 12, 8, (60, 60, 70))
        b.kreis(54, 2, 1, (20, 20, 20))
        b.rechteck(57, 1, 4, 3, (255, 200, 0))


def auto(bild, x, farbe):
    bild.rechteck(x, 9, 11, 3, farbe)
    bild.rechteck(x + 2, 7, 6, 2, farbe)
    bild.rechteck(x + 3, 7, 2, 1, (150, 200, 240))
    bild.rechteck(x + 1, 12, 2, 1, (20, 20, 20))
    bild.rechteck(x + 8, 12, 2, 1, (20, 20, 20))


def extra(bild, f, leer):
    if f >= SCHNEE:                                     # die ersten Flocken
        dichte = min(len(FLOCKEN), (f - SCHNEE) // 3)
        for x, y, v in FLOCKEN[:dichte]:
            bild.setze((x + f // 7) % 64, (y + f * v // 4) % 13, WEISS)
        weiss = min(13, (f - SCHNEE) // 12)
        for x in range(0, 64, 2):
            if (x * 7) % 13 < weiss:
                bild.setze(x, 13, WEISS)
    for i, (t, farbe) in enumerate(AUTOS):              # die Schlange
        ziel = 36 - 12 * i
        if f >= t:
            auto(bild, round(zwischen(f, t, t + 16, -12, ziel)), farbe)
            if f > t + 20 and (f // 9 + i) % 5 == 0:    # hupen
                bild.setze(ziel + 11, 8, (255, 230, 120))
    for k in range(min(6, max(0, (f - 150) // 12))):    # Reifenstapel
        bild.rechteck(44 - 0, 12 - 2 * k, 4, 2, (20, 20, 20))
        bild.setze(45, 12 - 2 * k, (90, 90, 90))


bilder = szene("kammer", [], [eff("frage", 34, 30, 40, 0), eff("ausruf", 90, 14, 20, 0), eff("ausruf", 130, 14, 2, 0), eff("stern", 200, 30, 54, 0)],
               ende=226, hinten=hinten, extra=extra)
