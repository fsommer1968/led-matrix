"""Mitten in der Nacht schleicht Opa ins Wohnzimmer und lässt die neue Eisenbahn des Enkels fahren. Da geht das Licht an – der Enkel steht in der Tür, und dann spielen sie zu zweit."""
from szene import P, R, L, eff, fig, szene
from _pfad import pfad

NAME = "opa_eisenbahn"
TITEL = "Opa und die Eisenbahn"
MODELL = "Opus 5.5"

START, LICHT = 50, 150
ZUG = [(START, 14, 0), (START + 40, 50, 0), (START + 80, 14, 0), (LICHT, 40, 0), (LICHT + 10, 40, 0), (LICHT + 45, 14, 0), (240, 50, 0)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(8, 13, 50, 1, (120, 120, 140))       # Schienen
        for x in range(8, 58, 3):
            b.setze(x, 14, (90, 60, 30))
    an = f >= LICHT
    bild.rechteck(30, 0, 5, 1, (90, 90, 100))
    bild.rechteck(31, 1, 3, 1, (255, 230, 120) if an else (70, 70, 80))
    if an and f < LICHT + 12:
        for d in range(1, 4):
            bild.setze(30 - d, 1 + d, (255, 230, 120))
            bild.setze(34 + d, 1 + d, (255, 230, 120))


def extra(bild, f, leer):
    if f < START:
        x = 14
    else:
        x = round(pfad(f, ZUG)[0])
    bild.rechteck(x - 3, 10, 4, 3, (230, 20, 30))      # Lok
    bild.rechteck(x + 1, 11, 3, 2, (0, 150, 60))
    bild.rechteck(x - 2, 8, 1, 2, (60, 60, 70))
    bild.setze(x + 4, 12, (255, 230, 120))
    bild.rechteck(x - 9, 11, 5, 2, (0, 90, 220))        # Wagen
    if START <= f and not LICHT <= f < LICHT + 10:
        u = f % 12
        bild.setze(x - 2 + u // 4, 7 - u // 3, (180, 180, 190))


bilder = szene("kammer", [
    fig("opa", P(0, -4, **R), P(START - 10, 30, **R), P(LICHT, 30, **R), P(LICHT + 2, 30, haltung="geht", **R), P(240, 30, **R)),
    fig("kind_gelb", P(LICHT - 2, 62, **L), P(LICHT + 30, 42, **L), P(240, 42, haltung="jubelt", **L))],
    [eff("ausruf", LICHT + 2, 20, 30, 0), eff("frage", LICHT + 8, 25, 58, 0), eff("herz", 210, 25, 36, 0)],
    ende=240, hinten=hinten, extra=extra)
