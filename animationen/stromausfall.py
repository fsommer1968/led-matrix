"""Auf einmal sind alle Lichter aus. Eine Kerze wird angezündet, alle rücken zusammen – und als das Licht wieder angeht, wird es einfach wieder ausgemacht."""
from basis import GELB, mischen
from szene import L, P, R, eff, fig, flamme, szene

NAME = "stromausfall"
TITEL = "Stromausfall"
MODELL = "Opus 5.5"

BUNT = ((255, 0, 0), (255, 200, 0), (0, 200, 60), (0, 110, 255), (255, 0, 190))
ALLE = [(0, 56), (206, 226)]
KERZE = 92


def hinten(bild, f, leer):
    for b in (bild, leer):
        for x in range(64):                     # Lichterkette
            y = 1 + (1 if 4 < x % 16 < 12 else 0)
            b.setze(x, y, BUNT[x // 8 % 5]) if x % 8 == 1 else None
        b.rechteck(27, 11, 10, 1, (150, 75, 15))
        b.rechteck(28, 12, 1, 2, (110, 52, 10))
        b.rechteck(35, 12, 1, 2, (110, 52, 10))


def extra(bild, f, leer):
    hell = any(a <= f < b for a, b in ALLE) or f >= 250
    flacker = 58 > f >= 50 and f % 3 == 0
    kerze = f >= KERZE
    if not hell or flacker:
        for y in range(16):
            for x in range(64):
                d = ((x - 32) ** 2 + ((y - 9) * 1.6) ** 2) ** 0.5
                if not kerze:
                    h = 0
                else:
                    r = 15
                    h = 0.95 if d < r else 0.5 if d < r + 9 else 0
                c = bild.px[y][x]
                bild.px[y][x] = mischen((0, 0, 6), c, h) if not kerze else mischen((0, 0, 6), mischen(c, (255, 150, 40), 0.12), h)
    if not hell:
        bild.px = [[tuple(min(255, round(v / 24) * 24) for v in c) for c in z] for z in bild.px]
    if not hell and not kerze:                  # nur Augen
        for x in (9, 45, 54):
            if (f + x) % 23 > 3:
                bild.setze(x, 8, (200, 200, 210))
                bild.setze(x + 2, 8, (200, 200, 210))
    if f > 235:                                 # am Ende nicht ausblenden
        leer.px = bild.px
    if kerze:
        bild.rechteck(31, 8, 2, 3, (220, 0, 0))
        flamme(bild, f, 31, 8)


bilder = szene("kammer", [
    fig("opa", P(0, 10, **R), P(74, 10, **R), P(88, 24, **R), P(228, 24, **R), P(254, 24)),
    fig("kind_pink", P(0, 46, **L), P(104, 46, **L), P(122, 41, **L), P(208, 41, haltung="jubelt", **L), P(226, 41, **L), P(254, 41)),
    fig("kind_gelb", P(0, 55, **L), P(108, 55, **L), P(130, 49, **L), P(208, 49, haltung="jubelt", **L), P(226, 49, **L), P(254, 49)),
    fig("katze", P(126, -8, **R), P(152, 13, haltung="sitzt", **R), P(254, 13))],
    [eff("note", 140, 24, 24, 2), eff("note", 160, 24, 44, 2), eff("herz", 176, 26, 36, 4), eff("ausruf", 208, 14, 30, 1), eff("herz", 230, 24, 36, 4)],
    ende=250, hinten=hinten, extra=extra)
