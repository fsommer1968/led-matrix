"""Zwei Kinder bauen um die Wette einen Schneemann. Das eine rollt einen Riesen zusammen, das andere baut einen winzigen – und der Kleine bekommt den größten Applaus."""
from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel

NAME = "schneemann_wettbau"
TITEL = "Der Schneemann-Wettbau"
MODELL = "Opus 5.5"

WEISS, SCHWARZ, MOEHRE = (240, 245, 255), (20, 20, 25), (255, 140, 0)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)


def extra(bild, f, leer):
    s = min(3, f // 45)                                 # großer Schneemann
    if s >= 1:
        bild.rechteck(14, 8, 8, 5, WEISS)
    if s >= 2:
        bild.rechteck(15, 4, 6, 4, WEISS)
    if s >= 3:
        bild.rechteck(16, 1, 4, 3, WEISS)
        bild.setze(17, 2, SCHWARZ)
        bild.setze(19, 2, SCHWARZ)
        bild.setze(20, 3, MOEHRE)
    if f >= 150:                                        # winziger Schneemann
        bild.rechteck(43, 11, 3, 2, WEISS)
        bild.rechteck(44, 10, 1, 1, WEISS)
        bild.setze(45, 10, MOEHRE)


bilder = szene("kammer", [
    fig("kind_rot", P(0, -4, **R), P(20, 6, **R), P(180, 6, **R), P(185, 6, haltung="jubelt", **R), P(240, 6, haltung="jubelt", **R)),
    fig("kind_pink", P(0, 70, **L), P(20, 50, **L), P(150, 50, bewegung="wackeln", **L), P(160, 50, haltung="jubelt", **L), P(240, 50, haltung="jubelt", **L)),
    fig("mama", P(160, 72, **L), P(190, 58, **L), P(240, 58, **L))],
    [eff("frage", 155, 20, 6, 0), eff("herz", 195, 40, 44, 6), eff("note", 200, 30, 58, 0)],
    ende=240, hinten=hinten, extra=extra)
