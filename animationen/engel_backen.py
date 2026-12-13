"""Hoch oben auf einer Wolke backen zwei Engel Plätzchen. Beim Kneten staubt das Mehl, und es rieselt als feiner Schnee auf das Dorf hinunter."""
from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel

NAME = "engel_backen"
TITEL = "Engel backen Plätzchen"
MODELL = "Opus 5.5"

WOLKE, MEHL = (225, 228, 240), (250, 250, 255)
KEKS = (220, 160, 70)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=16)
        for x0, y0, w in ((16, 7, 32), (19, 6, 8), (32, 6, 10), (20, 8, 24)):
            b.rechteck(x0, y0, w, 1, WOLKE)
        for x in (3, 9, 50, 57):                        # Dorf unten
            b.rechteck(x, 13, 5, 3, (90, 50, 40))
            b.setze(x + 2, 14, (255, 200, 80))
    n = min(4, f // 45)
    for k in range(n):                                  # fertige Plätzchen
        bild.rechteck(29 + k * 2, 5, 1, 1, KEKS)


def extra(bild, f, leer):
    for k in range(14):
        y = 9 + ((f + k * 5) // 3) % 8
        x = 18 + (k * 11 + f // 9) % 28
        if (f + k) % 4:
            bild.setze(x, y, MEHL)
    if f % 20 < 10:
        bild.setze(26 + (f // 2) % 3, 3, MEHL)          # Mehlwolke beim Kneten


bilder = szene("kammer", [
    fig("engel", P(0, 24, y=6, bewegung="wackeln", **R), P(240, 24, y=6, bewegung="wackeln", **R)),
    fig("engel", P(0, 40, y=6, haltung="singt", **L), P(240, 40, y=6, haltung="singt", **L))],
    [eff("note", 30, 30, 42, 0), eff("note", 120, 30, 42, 0), eff("herz", 200, 30, 32, 1)],
    ende=240, hinten=hinten, extra=extra)
