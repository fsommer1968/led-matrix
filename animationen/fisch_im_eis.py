"""Ein Fisch steckt in einem Eisblock fest und schaut verdutzt. Die Sonne kommt, das Eis schmilzt tropfend weg – und der Fisch schwimmt fröhlich davon in den Bach."""
from basis import WEISS
from szene import P, eff, fig, szene, zwischen

NAME = "fisch_im_eis"
TITEL = "Der Fisch im Eis"
MODELL = "Opus 5.5"

SONNE, FREI = 30, 150
ORANGE = (240, 140, 40)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 12, (110, 160, 220))
        b.rechteck(0, 12, 64, 4, (40, 90, 160))
        b.rechteck(0, 11, 64, 1, (200, 215, 240))


def fisch(bild, x, y, blick):
    bild.rechteck(x, y, 5, 3, ORANGE)
    bild.setze(x - 1 if blick > 0 else x + 5, y + 1, ORANGE)
    bild.setze(x - 2 if blick > 0 else x + 6, y, ORANGE)
    bild.setze(x - 2 if blick > 0 else x + 6, y + 2, ORANGE)
    bild.setze(x + 3 if blick > 0 else x + 1, y + 1, (0, 0, 0))


def extra(bild, f, leer):
    if f >= SONNE:
        bild.kreis(56, round(zwischen(f, SONNE, SONNE + 30, 12, 3)), 3, (255, 220, 60))
    h = round(zwischen(f, SONNE + 20, FREI, 9, 0))
    if h:
        bild.rechteck(22, 11 - h, 13, h, (190, 225, 250))
        bild.rechteck(23, 11 - h, 3, 1, WEISS)
        if f % 8 < 4 and f > SONNE + 20:
            bild.setze(24 + (f // 8) % 8, 12, (150, 200, 255))
    if f < FREI:
        fisch(bild, 26, 5 + (9 - max(h, 4)) // 2, 1)
    else:
        u = f - FREI
        x = 26 + u // 3
        y = 12 + (u // 6) % 2 if u > 10 else round(zwischen(u, 0, 10, 7, 12))
        if x < 66:
            fisch(bild, x, y, 1)


bilder = szene("kammer", [
    fig("kind_gelb", P(0, -6), P(40, 8), P(FREI, 8), P(FREI + 4, 8, haltung="jubelt", bewegung="huepfen"), P(240, 8, haltung="jubelt"))],
    [eff("frage", 10, 30, 28, 0), eff("ausruf", FREI + 2, 16, 30, 0), eff("herz", FREI + 30, 30, 10, 0)],
    ende=240, hinten=hinten, extra=extra)
