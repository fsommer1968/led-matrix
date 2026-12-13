"""Ein neugieriges Schaf schleicht sich von der Krippe davon, und der Hirte macht sich besorgt auf die Suche. Währenddessen kehrt das Schaf auf einem Umweg zurück und schläft friedlich unter dem Stern, wo der Hirte es schließlich findet."""
from szene import P, R, L, eff, fig, schnarchen, sternchen, szene
from basis import GELB
from _winterbild import winterhimmel

NAME = "krippe_schaf"
TITEL = "Das verlorene Schaf"
MODELL = "Opus 5.5"

KX, WEG, SUCHT, ZURUECK, SCHLAEFT, FINDET = 26, 30, 90, 130, 168, 196
HOLZ, STROH, SCHEIN = (70, 26, 0), (200, 150, 0), (90, 60, 0)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        b.rechteck(KX - 4, 10, 9, 1, STROH)             # die Krippe mit Stroh
        b.rechteck(KX - 4, 11, 9, 1, HOLZ)
        b.rechteck(KX - 3, 12, 1, 1, HOLZ)
        b.rechteck(KX + 3, 12, 1, 1, HOLZ)
    sternchen(bild, KX, 2)
    if f % 24 < 16:                                     # der Stern strahlt
        for dx, dy in ((-2, -2), (2, -2), (-2, 2), (2, 2)):
            bild.setze(KX + dx, 2 + dy, SCHEIN)
    if SCHLAEFT <= f < FINDET + 10:
        schnarchen(bild, f, KX + 4, 4)


bilder = szene("kammer", [
    fig("hirte", P(0, 16, **R), P(SUCHT - 20, 16, **R), P(SUCHT - 10, 16, haltung="zeigt", **R), P(SUCHT, 16, **R),
        P(ZURUECK - 6, 72, **R), P(ZURUECK + 30, 72, **L), P(FINDET - 6, 44, **L), P(FINDET, 42, haltung="zeigt", **L),
        P(240, 42, haltung="zeigt", **L)),
    fig("schaf", P(0, 34, haltung="frisst", **R), P(WEG, 34, haltung="frisst", **R), P(WEG + 6, 34, **R),
        P(WEG + 40, 70, **R), P(ZURUECK, -6, **R), P(SCHLAEFT - 4, KX + 6, **R), P(SCHLAEFT, KX + 6, haltung="frisst", **R),
        P(240, KX + 6, haltung="frisst", **R))],
    [eff("frage", SUCHT - 16, 20, 16, 0), eff("ausruf", FINDET, 16, 42, 0), eff("herz", FINDET + 18, 34, 38, 1),
     eff("stern", SCHLAEFT, 20, KX, 2)],
    ende=240, hinten=hinten)
