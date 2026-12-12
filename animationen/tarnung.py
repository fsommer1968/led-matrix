"""Der Schneehase sitzt weiß im weißen Schnee, nur seine Augen blinzeln. Der Fuchs schnüffelt überall herum, findet nichts und trottet enttäuscht davon."""
from szene import L, P, R, eff, fig, szene
from _winterbild import winterhimmel

NAME = "tarnung"
TITEL = "Perfekt getarnt"
MODELL = "Opus 5.5"

SUCHE, WEG = 50, 170


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=9)
        for x, h in ((6, 2), (16, 3), (40, 2), (52, 3)):  # Schneehügel
            b.rechteck(x, 9 - h, 8, h, (240, 245, 255))


def extra(bild, f, leer):
    if (f // 20) % 4 != 3:                              # der weiße Hase: nur die Augen
        bild.setze(29, 9, (0, 0, 0))
        bild.setze(31, 9, (0, 0, 0))
    bild.rechteck(29, 7, 1, 2, (245, 230, 235))
    bild.rechteck(31, 7, 1, 2, (245, 230, 235))
    if (f // 20) % 4 == 3:
        bild.rechteck(28, 9, 5, 1, (220, 225, 240))


bilder = szene("kammer", [
    fig("fuchs", P(0, -18, haltung="schleicht", **R), P(SUCHE, 4, haltung="schleicht", **R), P(SUCHE + 20, 14, haltung="lauscht", **R), P(SUCHE + 40, 36, haltung="schleicht", **R), P(SUCHE + 60, 36, haltung="lauscht", **L), P(SUCHE + 80, 24, haltung="lauscht", **L), P(SUCHE + 100, 22, haltung="sitzt", **L), P(WEG, 22, haltung="sitzt", **R), P(WEG + 10, 26, haltung="traurig", **R), P(240, 70, haltung="trottet", **R))],
    [eff("frage", SUCHE + 22, 20, 18, 0), eff("frage", SUCHE + 62, 20, 40, 0), eff("frage", SUCHE + 102, 30, 24, 0), eff("herz", WEG + 30, 30, 30, 0)],
    ende=240, hinten=hinten, extra=extra)
