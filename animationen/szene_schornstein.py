"""Der Weihnachtsmann wirft Pakete in den Schornstein. Der rumpelt und spuckt sie alle wieder aus."""
from basis import dimmen
from szene import P, R, eff, fig, szene

NAME = "szene_schornstein"
TITEL = "Der Schornstein spuckt die Pakete aus"
MODELL = "Opus 5.5"


def extra(bild, f, leer):
    if 50 <= f < 170:
        for y in range(4, 12):
            for xx in range(46, 57):
                bild.px[y][xx] = leer.px[y][xx]
    if 138 <= f < 158:                          # Schornstein rumpelt
        for k in range(5):
            u = (f - 138 + k * 4) % 20
            bild.rechteck(50 + (k * 3) % 5 - 1, 3 - u // 6, 2, 1, dimmen((190, 190, 200), 1 - u / 24))
PK = [(56, 78), (82, 104), (108, 130)]

bilder = szene("dach", [
    fig("weihnachtsmann", P(0, -8), P(45, 30, **R), P(54, 30, haltung="jubelt", **R), P(64, 30, **R), P(80, 30, haltung="jubelt", **R), P(90, 30, **R), P(106, 30, haltung="jubelt", **R), P(116, 30, **R), P(162, 30, bewegung="wackeln", **R), P(254, 30)),
    *[fig("paket", P(a, 36, y=6, bogen=4), P(b - 5, 51, y=4), P(b, 51, y=11)) for a, b in PK],
    fig("paket", P(158, 51, y=3, bogen=6), P(180, 40, y=11), P(254, 40, y=11)),
    fig("paket", P(160, 51, y=3, bogen=7), P(190, 20, y=11), P(254, 20, y=11)),
    fig("paket", P(162, 51, y=3, bogen=7), P(196, 12, y=11), P(254, 12, y=11))],
    [eff("ausruf", 165, 40, 38, 0), eff("konfetti", 158, 40, 51, 0)], extra=extra)
