"""Beim Einpacken rollt die Geschenkpapierrolle vom Tisch und quer durchs Zimmer, das Papier wickelt sich ab. Die Katze jagt hinterher und landet mitten im Papier."""
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "papierrolle"
TITEL = "Die Papierrolle"
MODELL = "Opus 5.5"

LOS, ENDE = 40, 130
ROT, GOLD = (200, 20, 40), (255, 200, 0)


def rx(f):
    return round(zwischen(f, LOS, ENDE, 14, 58))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(2, 8, 16, 1, (120, 72, 36))
        b.rechteck(3, 9, 1, 5, (120, 72, 36))
        b.rechteck(16, 9, 1, 5, (120, 72, 36))


def extra(bild, f, leer):
    x = rx(f)
    if f < LOS:
        bild.rechteck(6, 6, 9, 2, ROT)
        bild.setze(10, 6, GOLD)
    else:
        y = 12 if f > LOS + 6 else 6 + (f - LOS)
        for xx in range(14, x):                         # abgewickeltes Papier
            bild.setze(xx, 13, ROT if (xx // 2) % 2 else GOLD)
        r = max(1, 2 - (f - LOS) // 45)
        bild.kreis(x, y - r + 1, r, ROT)
        bild.setze(x, y - r + 1, GOLD)


bilder = szene("kammer", [
    fig("mama", P(0, 4, **R), P(LOS, 4, **R), P(LOS + 4, 4, bewegung="wackeln", **R), P(240, 4, **R)),
    fig("katze", P(0, 20, haltung="sitzt", **R), P(LOS + 10, 20, haltung="lauert", **R), P(LOS + 20, 24, haltung="springt", **R), *[P(t, rx(t) - 12, **R) for t in range(LOS + 30, ENDE + 1, 15)], P(ENDE + 10, 44, haltung="springt", bogen=5, **R), P(ENDE + 20, 46, haltung="lauert", **R), P(ENDE + 40, 46, haltung="sitzt", **L), P(240, 46, haltung="sitzt", **L))],
    [eff("ausruf", LOS + 2, 16, 4, 0), eff("frage", ENDE + 30, 30, 50, 0), eff("herz", ENDE + 70, 30, 50, 0)],
    ende=240, hinten=hinten, extra=extra)
