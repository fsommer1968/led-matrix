"""Ein Windstoß weht dem Schneemann den Hut vom Kopf. Das Kind rennt hinterher, doch der Hut landet genau auf dem Kopf des Hundes."""
from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "schneemann_hut"
TITEL = "Der Hut fliegt fort"
MODELL = "Opus 5.5"

WIND, LANDET = 50, 150
WEISS, SCHWARZ = (240, 245, 255), (20, 20, 25)
HUT = [(0, 10, 0), (WIND, 10, 0), (WIND + 25, 24, -1), (WIND + 55, 36, 2), (WIND + 80, 44, 0), (LANDET, 46, 4)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        b.rechteck(9, 9, 6, 4, WEISS)                   # Schneemann
        b.rechteck(10, 8, 4, 1, WEISS)
        b.rechteck(10, 4, 4, 4, WEISS)
        b.setze(11, 5, SCHWARZ)
        b.setze(13, 5, SCHWARZ)
        b.setze(14, 6, (255, 140, 0))


def extra(bild, f, leer):
    x, y = pfad(min(f, LANDET), HUT)
    if f >= LANDET:
        x, y = 46, 4
    x, y = round(x), round(y)
    bild.rechteck(x, y + 2, 6, 1, SCHWARZ)              # Krempe
    bild.rechteck(x + 1, y, 4, 2, SCHWARZ)
    if WIND - 10 <= f < WIND + 60:                      # Windstriche
        for k in range(3):
            xx = (f - WIND + 10) * 2 - 10 + k * 7
            bild.linie(xx, 1 + k * 3, xx + 4, 1 + k * 3, (200, 215, 240))


bilder = szene("kammer", [
    fig("kind_rot", P(0, 22, **R), P(WIND + 10, 22, **R), P(LANDET, 38, **R), P(LANDET + 20, 38, **R), P(LANDET + 22, 38, haltung="jubelt", **R), P(240, 38, haltung="jubelt", **R)),
    fig("hund", P(80, 72, **L), P(130, 49, **L), P(134, 49, haltung="sitzt", **L), P(240, 49, haltung="sitzt", **L))],
    [eff("ausruf", WIND + 5, 15, 12, 0), eff("frage", LANDET + 5, 20, 38, 0), eff("herz", LANDET + 40, 30, 48, 0)],
    ende=240, hinten=hinten, extra=extra)
