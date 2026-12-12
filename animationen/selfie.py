"""Der Weihnachtsmann stellt sich mit seinen Rentieren zum Selfie auf. Der Blitz ist so hell, dass alle danach Sternchen sehen – doch das Foto wird herrlich."""
from basis import WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "selfie"
TITEL = "Das Selfie"
MODELL = "Opus 5.5"

BLITZ, FOTO = 104, 150


def extra(bild, f, leer):
    if f < FOTO:
        hoch = round(zwischen(f, 40, 60, 8, 3))
        if f >= 40:
            bild.linie(40, 7, 43, hoch + 2, (214, 173, 143))
            bild.rechteck(43, hoch, 3, 4, (40, 40, 50))
            if BLITZ - 30 <= f < BLITZ and f % 10 < 5:
                bild.setze(44, hoch, (255, 0, 0))
    if BLITZ <= f < BLITZ + 3:                          # der Blitz
        for y in range(16):
            for x in range(64):
                bild.setze(x, y, WEISS if f == BLITZ else bild.hole(x, y))
    if FOTO <= f:                                       # das Foto in groß
        p = zwischen(f, FOTO, FOTO + 10, 0, 1)
        b = round(4 + 20 * p)
        h = round(3 + 9 * p)
        x0, y0 = 32 - b // 2, 7 - h // 2
        bild.rechteck(x0 - 1, y0 - 1, b + 2, h + 2, WEISS)
        bild.rechteck(x0, y0, b, h, (20, 30, 80))
        if p >= 1:
            for x, farbe in ((x0 + 3, (110, 70, 40)), (x0 + 10, (220, 20, 30)), (x0 + 17, (110, 70, 40))):
                bild.rechteck(x, y0 + 3, 4, 6, farbe)
                bild.rechteck(x + 1, y0 + 4, 2, 1, (214, 173, 143) if farbe == (220, 20, 30) else (90, 50, 30))
                bild.setze(x + 1, y0 + 1, (230, 200, 160) if farbe != (220, 20, 30) else WEISS)
                bild.setze(x + 2, y0 + 1, (230, 200, 160) if farbe != (220, 20, 30) else WEISS)
            bild.rechteck(x0 + 11, y0 + 7, 2, 1, WEISS)


bilder = szene("schneefeld", [
    fig("rentier", P(0, -8, **R), P(30, 22, **R), P(BLITZ, 22, **R), P(BLITZ + 3, 22, bewegung="wackeln", **R), P(BLITZ + 30, 22, **R), P(FOTO - 1, 22, **R)),
    fig("weihnachtsmann", P(0, 72, **L), P(30, 36, **L), P(36, 36, **R), P(BLITZ + 3, 36, bewegung="wackeln", **R), P(BLITZ + 30, 36, **R), P(FOTO - 1, 36, **R)),
    fig("rentier", P(0, 82, **L), P(34, 52, **L), P(BLITZ, 52, **L), P(BLITZ + 3, 52, bewegung="wackeln", **L), P(BLITZ + 30, 52, **L), P(FOTO - 1, 52, **L))],
    [eff("stern", BLITZ + 4, 30, 22, 0), eff("stern", BLITZ + 6, 30, 36, 0), eff("stern", BLITZ + 8, 30, 52, 0), eff("herz", FOTO + 16, 30, 6, 2), eff("herz", FOTO + 24, 30, 56, 2), eff("stern", FOTO + 14, 20, 48, 0)],
    ende=236, extra=extra)
