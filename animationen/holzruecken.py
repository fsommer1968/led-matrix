"""Ein Rückepferd zieht einen Baumstamm durch den verschneiten Wald. Der Stamm bleibt hängen, der Bauer hilft schieben, und weiter geht es."""
from basis import WEISS
from szene import P, R, eff, fig, szene, zwischen
import baukasten as bk

NAME = "holzruecken"
TITEL = "Das Rückepferd"
MODELL = "Opus 5.5"

PFERD = fig("pferd", P(4, -10, **R), P(76, 42, **R), P(96, 42, haltung="zieht", **R), P(112, 42, **R), P(144, 42, haltung="zieht", **R), P(170, 44, **R), P(240, 102, **R))
ZIEHT = [(4, -42), (76, 10), (170, 12), (240, 70)]


def stamm_x(f):
    if f < 76:
        return zwischen(f, 4, 76, -42, 10)
    if f < 166:
        ruck = (96 <= f < 112 or 144 <= f < 166) and f // 3 % 2
        return 10 + ruck
    return zwischen(f, 170, 240, 12, 70)


def hinten(bild, f, leer):
    for b in (bild, leer):
        bk._tanne(b, 3, 9)
    x = round(stamm_x(f))
    for px in range(0, max(0, x + 4)):          # die Furche
        if px < 64:
            bild.setze(px, 14, (70, 85, 140))
    bild.rechteck(28, 11, 4, 3, (95, 45, 12))   # Baumstumpf, an dem er hängen bleibt
    bild.rechteck(28, 10, 4, 1, WEISS)


def extra(bild, f, leer):
    x = round(stamm_x(f))
    y = 10 - (f // 4 % 2 if 170 <= f < 176 else 0)
    bild.rechteck(x, y, 19, 4, (140, 62, 14))
    bild.rechteck(x, y, 19, 1, (215, 225, 250))
    bild.rechteck(x, y, 2, 4, (235, 180, 100))
    bild.setze(x, y + 1, (150, 90, 30))
    z = bk.zustand(PFERD, f, 13)
    if z:
        bild.linie(x + 19, y + 1, round(z[0]) - 7, 8, (150, 150, 165))


bilder = szene("schneefeld", [PFERD,
    fig("wanderer", P(8, -2, **R), P(76, 54, **R), P(112, 54, **R), P(140, 4, **R), P(144, 4, haltung="beugt", **R), P(168, 5, **R), P(176, 5, haltung="jubelt", bewegung="huepfen", **R), P(194, 5, **R), P(246, 70, **R))],
    [eff("frage", 84, 22, 54, 1), eff("rauch", 98, 20, 50, 6), eff("rauch", 146, 20, 50, 6), eff("ausruf", 168, 14, 24, 4)], ende=250, hinten=hinten, extra=extra)
