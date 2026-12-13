"""Ein Geschenk hüpft vom Schlitten und macht sich auf und davon. Der Wichtel wirft ein Lasso aus Geschenkband, fängt es ein und zieht es zurück."""
from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "geschenk_lasso"
TITEL = "Das Geschenk-Lasso"
MODELL = "Opus 5.5"

WURF, FANG, ZURUECK = 110, 130, 200
BAND = (255, 210, 0)
GESCHENK = [(WURF, 50, 0), (FANG, 50, 0), (ZURUECK, 30, 0)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def extra(bild, f, leer):
    if WURF <= f < ZURUECK + 5:
        gx = round(pfad(min(f, ZURUECK), GESCHENK)[0]) if f >= FANG else 50
        ende = gx if f >= FANG else round(22 + (50 - 22) * (f - WURF) / (FANG - WURF))
        bild.linie(21, 7, ende, 4, BAND)
        if f >= FANG:
            bild.rechteck(gx - 5, 4, 11, 1, BAND)


bilder = szene("kammer", [
    fig("geschenk", P(0, 24, **R), P(40, 24, **R), P(41, 26, bewegung="huepfen", **R), P(WURF, 50, bewegung="huepfen", **R), P(FANG, 50, bewegung="wackeln", **R), P(ZURUECK, 30, **R), P(240, 30, **R)),
    fig("wichtel", P(30, -4, **R), P(70, 14, **R), P(WURF, 18, haltung="jubelt", **R), P(ZURUECK, 18, haltung="jubelt", **R), P(ZURUECK + 5, 18, **R), P(240, 18, haltung="jubelt", **R))],
    [eff("ausruf", 42, 15, 26, 0), eff("frage", 80, 20, 14, 0), eff("herz", ZURUECK + 5, 35, 26, 0)],
    ende=240, hinten=hinten, extra=extra)
