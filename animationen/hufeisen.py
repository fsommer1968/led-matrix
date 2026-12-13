"""Das Pferd trottet in der Silvesternacht am Stall vorbei und verliert dabei ein Hufeisen im Schnee. Das Kind findet es und hängt es als Glücksbringer über die Stalltür, wo es zu funkeln beginnt."""
from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel

NAME = "hufeisen"
TITEL = "Das Glückshufeisen"
MODELL = "Opus 5.5"

WAND, DACH, TUER, WEISS = (70, 35, 8), (130, 20, 20), (110, 75, 10), (240, 245, 255)
EISEN = (255, 200, 60)
VERLOREN, FUND, HAENGT = 55, 140, 190
FX = 28


def eisen(bild, x, y):
    for dx, dy in ((0, 0), (2, 0), (0, 1), (1, 1), (2, 1)):
        bild.setze(x + dx, y + dy, EISEN)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        b.rechteck(46, 3, 18, 10, WAND)
        b.rechteck(45, 2, 19, 1, DACH)
        b.rechteck(45, 1, 19, 1, WEISS)
        b.rechteck(53, 7, 5, 6, TUER)


def extra(bild, f, leer):
    if VERLOREN <= f < FUND:
        y = min(11, 9 + (f - VERLOREN) // 3)
        eisen(bild, FX, y)
    elif FUND <= f < HAENGT:
        x = 28 + (f - FUND) * 24 / (HAENGT - FUND)
        eisen(bild, round(x) + 2, 8 if f < HAENGT - 8 else 6)
    elif f >= HAENGT:
        eisen(bild, 54, 4)


bilder = szene("kammer", [
    fig("pferd", P(0, 72, **L), P(110, 10, **L), P(140, -12, **L)),
    fig("kind_gelb", P(90, 55, **L), P(FUND - 8, FX + 1, **L), P(FUND, FX + 1, **L), P(FUND + 2, FX, **R), P(HAENGT - 8, 55, **R), P(HAENGT, 55, **R), P(HAENGT + 14, 47, **L), P(HAENGT + 16, 47, haltung="jubelt", **R), P(240, 47, haltung="jubelt", **R))],
    [eff("ausruf", FUND - 8, 15, FX + 1, 0), eff("funken", HAENGT + 16, 40, 55, 4), eff("stern", HAENGT + 30, 60, 50, 1)],
    ende=240, hinten=hinten, extra=extra)
