"""Am Haus in der Straße leuchtet jeden Abend ein Fenster mehr – ein lebendiger Adventskalender. Davor stehen die Nachbarn und singen, und zum Schluss strahlen alle Fenster."""
from szene import P, R, L, eff, fig, sternchen, szene
from _winterbild import winterhimmel

NAME = "lebendiger_advent"
TITEL = "Der lebendige Adventskalender"
MODELL = "Opus 5.5"

TAKT = 20
FENSTER = [(x, y) for y in (3, 8) for x in (22, 28, 34, 40)]
FARBEN = ((255, 200, 80), (255, 120, 60), (255, 230, 140), (240, 90, 90))


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        b.rechteck(20, 1, 25, 12, (110, 55, 40))        # Hausfront
        for x in range(19, 46):
            b.setze(x, 0, (240, 245, 255))
        for x, y in FENSTER:
            b.rechteck(x, y, 3, 3, (30, 30, 45))
    an = min(len(FENSTER), f // TAKT)
    for i, (x, y) in enumerate(FENSTER[:an]):
        bild.rechteck(x, y, 3, 3, FARBEN[i % 4])
        bild.setze(x + 1, y + 1, (255, 255, 230))
    if an == len(FENSTER) and f % 12 < 6:
        sternchen(bild, 32, 0)


bilder = szene("kammer", [
    fig("mama", P(0, 8, **R), P(210, 8, **R)),
    fig("kind_pink", P(0, 15, haltung="jubelt", **R), P(210, 15, haltung="jubelt", **R)),
    fig("kind_rot", P(0, 57, **L), P(TAKT * 8, 57, **L), P(TAKT * 8 + 2, 57, haltung="jubelt", **L), P(210, 57, haltung="jubelt", **L))],
    [eff("note", 10, 40, 10, 0), eff("note", 60, 40, 56, 0), eff("note", 110, 40, 12, 0), eff("note", 150, 30, 56, 0), eff("herz", 180, 30, 15, 1)],
    ende=210, hinten=hinten)
