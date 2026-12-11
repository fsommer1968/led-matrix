"""Eine Spielzeugeisenbahn fährt durchs Wohnzimmer und zieht ein Geschenk, einen Teddy und einen Pinguin."""
from basis import GELB, ROT, dimmen
from szene import P, R, fig, szene

NAME = "szene_eisenbahn"
TITEL = "Die Geschenke-Eisenbahn"
MODELL = "Opus 5.5"


def zugx(f):
    return -8 + 0.57 * f


def extra(bild, f, leer):
    a = zugx(f)
    for w in range(3):
        m = round(a - 17 - 14 * w)
        bild.rechteck(m - 6, 12, 12, 1, ((0, 90, 255), ROT, (0, 170, 60))[w])
        bild.rechteck(m - 6, 11, 1, 1, ((0, 90, 255), ROT, (0, 170, 60))[w])
        bild.rechteck(m + 5, 11, 1, 1, ((0, 90, 255), ROT, (0, 170, 60))[w])
        bild.rechteck(m - 4, 13, 2, 1, GELB)
        bild.rechteck(m + 2, 13, 2, 1, GELB)
        bild.rechteck(m + 6, 12, 2, 1, (110, 110, 110))
    for k in range(2):
        u = (f // 2 * 2 + k * 12) % 24
        bild.rechteck(round(a + 4 - u * 0.6), 4 - u // 5, 1 + u // 10, 1 + u // 12, dimmen((190, 190, 200), 1 - u / 30))

bilder = szene("stube", [
    fig("lok", P(0, -8, haltung="geht", **R), P(254, zugx(254))),
    fig("geschenk", P(0, -25, y=11), P(254, zugx(254) - 17, y=11)),
    fig("teddy", P(0, -39, y=11), P(254, zugx(254) - 31, y=11)),
    fig("pinguin", P(0, -53, y=11, haltung="steht", **R), P(254, zugx(254) - 45, y=11))], extra=extra, ende=234)
