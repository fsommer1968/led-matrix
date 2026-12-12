"""An Silvester binden die Kinder Wunschzettel an bunte Luftballons und lassen sie los. Die Ballons steigen in den Nachthimmel, bis sie zwischen den Sternen funkeln."""
from basis import BUNT, WEISS
from szene import L, P, R, eff, fig, szene, sternchen, zwischen

NAME = "wunschballons"
TITEL = "Wunschballons"
MODELL = "Opus 5.5"

LOS = 60
BALLONS = [(12, (230, 40, 60), 0), (22, (40, 140, 230), 14), (34, (240, 200, 0), 6), (44, (180, 60, 200), 20)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, (4, 6, 30))
        b.rechteck(0, 14, 64, 2, (200, 215, 240))


def extra(bild, f, leer):
    for i, (x, farbe, d) in enumerate(BALLONS):
        t0 = LOS + d
        y = 6 if f < t0 else round(6 - (f - t0) * 0.12)
        xx = x + (round(2 * ((f // 15 + i) % 3 - 1)) if f >= t0 else 0)
        if y > -6:
            bild.rechteck(xx, y, 3, 3, farbe)
            bild.setze(xx + 1, y + 3, farbe)
            bild.linie(xx + 1, y + 4, xx + 1, y + 6, (180, 180, 190))
            bild.setze(xx + 2, y + 6, WEISS)            # Wunschzettel
        else:
            if (f // 5 + i) % 3:
                sternchen(bild, x + 8, 1 + i % 3, gross=False, farbe=farbe)
    for sx, sy in ((58, 2), (5, 1), (50, 6)):
        bild.setze(sx, sy, (150, 150, 190))


bilder = szene("kammer", [
    fig("kind_rot", P(0, 8, **R), P(LOS, 8, **R), P(LOS + 4, 8, haltung="jubelt"), P(240, 8, haltung="winkt", **R)),
    fig("kind_gelb", P(0, 30, **L), P(LOS, 30, **L), P(LOS + 4, 30, haltung="jubelt"), P(240, 30, haltung="winkt", **L)),
    fig("kind_pink", P(0, 50, **L), P(LOS + 20, 50, **L), P(LOS + 24, 50, haltung="jubelt", bewegung="huepfen"), P(240, 50, haltung="jubelt"))],
    [eff("herz", LOS + 6, 30, 30, 0), eff("stern", 210, 30, 20, 0)],
    ende=240, hinten=hinten, extra=extra)
