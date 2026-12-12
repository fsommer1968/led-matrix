"""Oben in der Wolke stanzen zwei Wichtel Schneeflocken aus. Eine gerät ihnen zum Herz, und das fängt das Kind unten auf."""
from basis import WEISS
from szene import P, eff, fig, szene

NAME = "flockenfabrik"
TITEL = "Die Schneeflockenfabrik"
MODELL = "Opus 5.5"

STANZEN = [16, 40, 64, 88, 112, 136, 160, 184, 208]
HERZ = 136
FLOCKE = ["1.1.1", ".111.", "11111", ".111.", "1.1.1"]
FLOCKE2 = ["..1..", "1.1.1", ".111.", "1.1.1", "..1.."]
HERZFORM = ["11.11", "11111", ".111.", "..1.."]
ARBEITER = ["..r..", ".rrr.", ".hah.", ".ggg.", "g.g.g", ".g.g."]
FA = {"r": (230, 20, 30), "h": (214, 173, 143), "a": (0, 0, 0), "g": (0, 170, 60)}


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, (4, 6, 30))
        b.rechteck(0, 15, 64, 1, (215, 225, 250))
        b.rechteck(6, 6, 40, 1, (225, 230, 245))        # die Wolke
        b.rechteck(4, 7, 44, 1, (195, 200, 225))
        b.rechteck(7, 8, 38, 1, (160, 168, 205))
        for x, y, r in ((12, 5, 3), (40, 5, 3)):
            b.rechteck(x - r, y, 2 * r, 1, (225, 230, 245))
        b.rechteck(28, 0, 1, 6, (150, 150, 170))        # die Presse
        b.rechteck(36, 0, 1, 6, (150, 150, 170))
        b.rechteck(28, 0, 9, 1, (150, 150, 170))


def extra(bild, f, leer):
    unten = any(0 <= f - t < 4 for t in STANZEN)
    bild.rechteck(30, 3 if unten else 1, 5, 2, (110, 110, 130))
    for t in STANZEN:                                   # die Eisplatte wird nachgeschoben
        if -12 <= f - t < 0:
            bild.rechteck(29 - (t - f) // 2, 5, 4, 1, (180, 220, 255))
    hebel = any(-2 <= f - t < 3 for t in STANZEN)
    bild.figur(18, 0, ARBEITER, FA)
    bild.figur(41, 0 + (1 if hebel else 0), ARBEITER, FA)
    bild.linie(37, 2 if hebel else 1, 41, 1 if hebel else 3, (150, 150, 170))
    for i, t in enumerate(STANZEN):                     # die Flocken fallen
        u = f - t - 4
        if 0 <= u < 34:
            herz = t == HERZ
            x = 30 + round(2 * __import__("math").sin(u / 5 + i)) + (round(u * 0.6) if herz else 0)
            y = 9 + u // 5 if not herz else 9 + u // 7
            if herz and u >= 30:
                continue
            form = HERZFORM if herz else FLOCKE if i % 2 else FLOCKE2
            bild.figur(x, y, form, {"1": (255, 120, 180) if herz else WEISS})
    if HERZ + 34 <= f < HERZ + 90:                      # das Kind hält das Herz
        bild.figur(52, 6, HERZFORM, {"1": (255, 120, 180)})


bilder = szene("kammer", [
    fig("kind_gelb", P(0, 54, y=14), P(HERZ + 30, 54, y=14), P(HERZ + 34, 54, y=14, haltung="jubelt"), P(HERZ + 90, 54, y=14, haltung="jubelt"), P(HERZ + 96, 54, y=14), P(250, 54, y=14))],
    [eff("ausruf", HERZ + 4, 16, 44, 0), eff("ausruf", HERZ + 6, 16, 20, 0), eff("herz", HERZ + 40, 30, 56, 0)], ende=250, hinten=hinten, extra=extra)
