"""In der Werkstatt des Weihnachtsmanns ist es spät: Die Wichtel schlafen über dem halbfertigen Spielzeug ein. Dann klingelt der Wecker – alle springen auf und hämmern weiter."""
from szene import L, P, R, eff, fig, schnarchen, szene

NAME = "nachtschicht"
TITEL = "Die Nachtschicht"
MODELL = "Opus 5.5"

WECKER = 120
HOLZ = (120, 72, 36)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(4, 9, 56, 1, HOLZ)                   # Werkbank
        b.rechteck(6, 10, 1, 4, HOLZ)
        b.rechteck(57, 10, 1, 4, HOLZ)
        b.rechteck(60, 0, 4, 6, (4, 6, 30))             # Fenster mit Mond
        b.setze(62, 2, (255, 230, 150))


def extra(bild, f, leer):
    bild.rechteck(30, 6, 5, 3, (220, 30, 40))           # der Wecker
    bild.setze(32, 7, (255, 255, 255))
    if WECKER <= f < WECKER + 30:
        dx = 1 if f % 4 < 2 else -1
        bild.rechteck(30 + dx, 6, 5, 3, (220, 30, 40))
        for x in (28, 37):
            if f % 6 < 3:
                bild.setze(x, 5, (255, 255, 255))
    for i, x in enumerate((12, 22, 44)):                # halbfertiges Spielzeug
        bild.rechteck(x, 7, 4, 2, ((200, 60, 60), (60, 120, 220), (240, 190, 0))[i])
    if f < WECKER:
        for x in (10, 20, 42, 52):
            schnarchen(bild, f, x, 2)
    elif f >= WECKER + 30 and f % 8 < 4:                # Hämmern
        for x in (12, 22, 44):
            bild.setze(x + 2, 5, (255, 230, 120))


SCHLAF = dict(y=11)
bilder = szene("kammer", [
    *[fig("wichtel", P(0, x, **SCHLAF), P(WECKER, x, **SCHLAF), P(WECKER + 4, x, y=13, haltung="jubelt", bewegung="huepfen"), P(WECKER + 30, x, y=13), P(WECKER + 34, x, y=13, bewegung="wackeln", **R), P(240, x, y=13, bewegung="wackeln", **R)) for x in (8, 18, 40, 50)]],
    [eff("ausruf", WECKER + 2, 20, 8, 0), eff("ausruf", WECKER + 4, 20, 40, 0), eff("funken", WECKER + 40, 90, 32, 3), eff("stern", 210, 30, 22, 2)],
    ende=240, hinten=hinten, extra=extra)
