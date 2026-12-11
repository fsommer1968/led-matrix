"""Ein Wichtel steht auf der langen Leiter und putzt die Sterne blank. Einer fällt herunter, er holt ihn und hängt ihn wieder auf."""
from basis import GELB, WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "sternenputzer"
TITEL = "Der Sternenputzer"
MODELL = "Opus 5.5"

STERN = ["..s..", ".sss.", "sssss", ".sss.", ".s.s."]
MATT, HOLZ = (70, 62, 25), (150, 85, 25)


def hinten(bild, f, leer):
    for b in (bild, leer):
        for x in (28, 33):
            b.rechteck(x, 2, 1, 12, HOLZ)
        for y in (4, 7, 10, 13):
            b.rechteck(28, y, 6, 1, HOLZ)


def stern(bild, x, y, farbe):
    bild.figur(round(x) - 2, round(y) - 2, STERN, {"s": farbe})


def glanz(bild, f, x, y):
    for k in range(4):
        if (f // 3 + k) % 4 == 0:
            bild.setze(x + (-3, 3, 0, 3)[k], y + (-2, -1, -4, 3)[k], WEISS)


def extra(bild, f, leer):
    for x, y in ((8, 3), (56, 4)):              # die anderen Sterne sind noch matt
        stern(bild, x, y, GELB if f >= 226 + x // 6 else MATT)
    stern(bild, 21, 5, GELB if f >= 70 else MATT)
    if 36 <= f < 92:
        glanz(bild, f, 21, 5)
    x, y = 41, 5
    if 122 <= f < 178:                          # fällt herunter
        y = min(11, 5 + (f - 122) ** 2 / 30)
        x = 41 + min(4, (f - 122) / 4)
    elif 178 <= f < 192:
        x, y = 43, 8
    elif 192 <= f < 218:                        # wird hinaufgetragen
        x, y = 36, zwischen(f, 192, 214, 8, 4)
    stern(bild, x, y, GELB if f >= 112 else MATT)
    if 98 <= f < 122 or 222 <= f:
        glanz(bild, f, 41, 5)
    if 36 <= f < 70 or 94 <= f < 120:           # Lappen
        s = -1 if f < 70 else 1
        bild.rechteck(31 + s * 5 + (f // 3 % 2) * s, 5, 2, 2, (80, 160, 255))


bilder = szene("schneefeld", [
    fig("wichtel", P(0, 4, **R), P(16, 30, y=13), P(34, 30, y=10, **L), P(92, 31, y=10, **R), P(134, 31, y=10, **R), P(150, 31, y=13), P(174, 39, y=13, **R), P(180, 39, y=13), P(192, 31, y=13), P(214, 31, y=10, **R), P(222, 31, y=10, haltung="jubelt", **R), P(254, 31, y=10))],
    [eff("ausruf", 124, 24, 34, 0)], hinten=hinten, extra=extra)
