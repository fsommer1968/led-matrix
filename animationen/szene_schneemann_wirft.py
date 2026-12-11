"""Zwei Kinder treffen aus Versehen den Schneemann. Der wirft zurück, und alle freuen sich."""
from szene import L, P, R, ball, eff, fig, szene

NAME = "szene_schneemann_wirft"
TITEL = "Der Schneemann wirft zurück"
MODELL = "Opus 5.5"


def extra(bild, f, leer):
    ball(bild, f, 28, 15, 14, 8, 29, 8, 4)
    ball(bild, f, 66, 15, 50, 8, 37, 5, 4)
    ball(bild, f, 132, 16, 28, 6, 12, 8, 5)
    ball(bild, f, 132, 16, 38, 6, 54, 8, 5)

bilder = szene("schneefeld", [
    fig("schneemann", P(0, 33), P(44, 33, bewegung="wackeln"), P(56, 33), P(82, 33, bewegung="wackeln"), P(96, 33), P(122, 33, bewegung="huepfen"), P(146, 33), P(190, 33, bewegung="wackeln"), P(254, 33)),
    fig("knirps_rot", P(0, 10, **R), P(16, 10, haltung="ausholen", **R), P(28, 10, haltung="wurf", **R), P(42, 10, **R), P(146, 10, haltung="getroffen", **R), P(174, 10, haltung="jubelt", bewegung="huepfen", **R), P(254, 10)),
    fig("knirps_pink", P(0, 55, **L), P(54, 55, haltung="ausholen", **L), P(66, 55, haltung="wurf", **L), P(80, 55, **L), P(146, 55, haltung="getroffen", **L), P(174, 55, haltung="jubelt", bewegung="huepfen", **L), P(254, 55))],
    [eff("ausruf", 98, 24, 42, 1), eff("herz", 180, 34, 21, 4), eff("herz", 200, 34, 45, 4)], extra=extra)
