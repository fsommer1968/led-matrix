"""Zwei Engel formen auf ihrer Wolke Schneebälle und treffen damit zwei Kinder im Schnee. Die werfen zurück – und am Ende lachen alle."""
from basis import WEISS
from szene import L, P, R, ball, eff, fig, szene

NAME = "engel_schneeball"
TITEL = "Schneebälle von oben"
MODELL = "Opus 5.5"

WUERFE = ((36, 18, 14, 3, 44, 9), (64, 18, 27, 3, 56, 9), (112, 18, 44, 7, 14, 1), (116, 18, 56, 7, 26, 1),
          (160, 16, 44, 7, 12, 2))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, (8, 10, 40))
        for sx, sy in ((40, 2), (50, 5), (61, 1), (35, 8)):
            b.setze(sx, sy, (150, 150, 190))
        b.rechteck(0, 14, 64, 2, (200, 215, 240))
        b.rechteck(0, 14, 64, 1, WEISS)
        for x, y, w in ((2, 6, 30), (5, 5, 24), (9, 7, 18)):   # Wolke
            b.rechteck(x, y, w, 1, (205, 210, 230))


def extra(bild, f, leer):
    for t, d, x, y, x2, y2 in WUERFE:
        ball(bild, f, t, d, x, y, x2, y2, bogen=5)


bilder = szene("kammer", [
    fig("engel", P(0, 13, y=5), P(30, 13, y=5), P(118, 13, y=5), P(122, 13, y=1, bogen=2), P(132, 13, y=5), P(176, 13, y=5, bewegung="wackeln"), P(240, 13, y=5, haltung="singt", bewegung="schweben")),
    fig("engel", P(0, 26, y=5, **L), P(124, 26, y=5, **L), P(128, 26, y=1, **L), P(138, 26, y=5, **L), P(240, 26, y=5, haltung="singt", bewegung="schweben", **L)),
    fig("knirps_rot", P(0, 44, y=15, **L), P(54, 44, y=15, **L), P(55, 44, y=15, haltung="getroffen", **L), P(72, 44, y=15, **L), P(98, 44, y=15, haltung="ausholen", **L), P(108, 44, y=15, haltung="wurf", **L), P(118, 44, y=15, **L), P(148, 44, y=15, haltung="ausholen", **L), P(158, 44, y=15, haltung="wurf", **L), P(170, 44, y=15, haltung="jubelt", **L), P(240, 44, y=15, haltung="jubelt", **L)),
    fig("knirps_pink", P(0, 56, y=15, **L), P(82, 56, y=15, **L), P(83, 56, y=15, haltung="getroffen", **L), P(98, 56, y=15, **L), P(102, 56, y=15, haltung="ausholen", **L), P(112, 56, y=15, haltung="wurf", **L), P(122, 56, y=15, **L), P(180, 56, y=15, haltung="jubelt", **L), P(240, 56, y=15, haltung="jubelt", **L))],
    [eff("ausruf", 55, 16, 44, 0), eff("ausruf", 83, 16, 56, 0), eff("frage", 134, 18, 20, 0),
     eff("ausruf", 177, 14, 13, 0), eff("herz", 192, 30, 20, 1), eff("herz", 200, 30, 50, 1)],
    ende=240, hinten=hinten, extra=extra)
