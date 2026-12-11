"""Zwei Pinguine bleiben zufällig unter dem Mistelzweig stehen. Ein Küsschen, ein Herz – und die Kinder kichern."""
from basis import WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "mistelzweig"
TITEL = "Unter dem Mistelzweig"
MODELL = "Opus 5.5"

ROSA = (255, 60, 120)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(31, 0, 1, 1, (200, 30, 30))
        for x, y in ((29, 1), (30, 1), (31, 1), (32, 1), (33, 1), (28, 2), (30, 2), (32, 2), (34, 2), (29, 3), (33, 3)):
            b.setze(x, y, (0, 150, 50))
        for x, y in ((31, 2), (29, 2), (33, 2)):
            b.setze(x, y, WEISS)


def extra(bild, f, leer):
    if 60 <= f < 108 and f // 6 % 2:            # der Zweig glitzert
        for x, y in ((26, 1), (36, 1), (31, 4)):
            bild.setze(x, y, (255, 230, 120))
    if 116 <= f < 250:                          # rote Backen
        for x in (27, 35):
            pass
    if 120 <= f < 176:                          # das große Herz
        gross = 1 if f < 126 else 2
        y = round(zwischen(f, 120, 176, 4, -6))
        z = [".hh.hh.", "hhhhhhh", "hhhhhhh", ".hhhhh.", "..hhh..", "...h..."] if gross == 2 else ["h.h", "hhh", ".h."]
        b = len(z[0])
        bild.figur(31 - b // 2, y, z, {"h": ROSA})


bilder = szene("schneefeld", [
    fig("pinguin", P(4, -8, **R), P(48, 25, **R), P(70, 25, **L), P(84, 25, **R), P(106, 25, **R), P(114, 28, **R), P(126, 28, **R), P(134, 25, **R), P(140, 25, haltung="jubelt", bewegung="huepfen", **R), P(176, 25, **R), P(184, 25, **R), P(250, 70, **R)),
    fig("pinguin_blau", P(4, 72, **L), P(48, 37, **L), P(70, 37, **R), P(84, 37, **L), P(106, 37, **L), P(114, 34, **L), P(126, 34, **L), P(134, 37, **L), P(140, 37, haltung="jubelt", bewegung="huepfen", **L), P(176, 37, **R), P(184, 37, **R), P(250, 82, **R)),
    fig("kind_pink", P(92, -6, **R), P(110, 6, **R), P(122, 6, bewegung="wackeln", **R), P(184, 6, haltung="winkt", **R), P(252, 6)),
    fig("kind_gelb", P(96, 70, **L), P(112, 57, **L), P(122, 57, bewegung="wackeln", **L), P(184, 57, haltung="winkt", **L), P(252, 57))],
    [eff("ausruf", 52, 14, 22, 0), eff("ausruf", 56, 14, 41, 0), eff("herz", 146, 24, 22, 4), eff("herz", 152, 24, 41, 4), eff("herz", 206, 26, 46, 3)], ende=252, hinten=hinten, extra=extra)
