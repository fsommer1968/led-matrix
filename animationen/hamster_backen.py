"""Die kleine Maus sammelt für den Winter Nüsse und stopft sich die Backen immer voller. Am Ende passt sie nicht mehr in ihr Loch und muss erst die Hälfte wieder ausspucken."""
from szene import P, R, eff, fig, szene
from _winterbild import winterhimmel

NAME = "hamster_backen"
TITEL = "Volle Backen"
MODELL = "Opus 5.5"

NUESSE = (10, 20, 30, 40)
LOCH, SPUCKT = 150, 175
NUSS, BACKE, STUMPF = (150, 95, 40), (200, 150, 110), (110, 70, 35)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        b.rechteck(48, 5, 12, 8, STUMPF)                # Baumstumpf
        b.rechteck(47, 4, 14, 1, (235, 240, 255))
        b.rechteck(50, 10, 3, 3, (30, 20, 15))          # Mauseloch


def x_maus(f):
    return min(46, 2 + f * 0.3)


def extra(bild, f, leer):
    gesammelt = sum(1 for x in NUESSE if x_maus(f) >= x)
    for x in NUESSE:
        if x_maus(f) < x:
            bild.rechteck(x, 12, 2, 1, NUSS)
    if f >= SPUCKT:
        gesammelt = 1
        for k in range(3):                              # ausgespuckte Nüsse
            u = min(f - SPUCKT, 12)
            bild.rechteck(43 - k * 3 - u // 3 * (k + 1) // 2, 12 if u >= 12 else 9 + u // 4, 2, 1, NUSS)
    if f < SPUCKT + 25 or True:
        mx = round(x_maus(f)) if f < SPUCKT + 25 else None
        if mx is not None and gesammelt:
            r = min(2, gesammelt // 2 + 1)
            bild.rechteck(mx + 1, 11 - r, r + 1, r + 1, BACKE)


bilder = szene("kammer", [
    fig("maeuschen", P(0, -2, **R), P(LOCH, 46, **R), P(LOCH + 2, 46, bewegung="wackeln", **R), P(SPUCKT, 46, **R), P(SPUCKT + 25, 46, **R), P(SPUCKT + 35, 52, **R), P(SPUCKT + 36, 80, **R))],
    [eff("frage", LOCH + 5, 20, 46, 2), eff("ausruf", SPUCKT, 12, 46, 2), eff("herz", 225, 15, 51, 0)],
    ende=240, hinten=hinten, extra=extra)
