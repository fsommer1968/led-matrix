"""Opa und Kind warten im Schnee auf das Silvesterfeuerwerk, doch eine dicke Wolke schiebt sich davor und verschluckt die Raketen. Da frischt der Wind auf, pustet die Wolke weg, und gerade rechtzeitig blüht das größte Feuerwerk der Nacht."""
from basis import mischen
from szene import P, R, L, blume, eff, fig, szene, zwischen
from _winterbild import winterhimmel

NAME = "wolke_im_weg"
TITEL = "Die Wolke im Weg"
MODELL = "Opus 5.5"

WOLKE, RAND = (70, 75, 95), (110, 115, 135)
KLEIN = ((20, 22, 4, (255, 60, 60)), (34, 40, 3, (80, 255, 80)), (110, 30, 3, (255, 220, 0)), (125, 34, 4, (255, 80, 255)))
GROSS = ((175, 32, 5, (255, 200, 40)), (183, 18, 3, (80, 160, 255)), (189, 46, 3, (255, 60, 60)), (200, 32, 5, (255, 255, 255)), (208, 24, 3, (80, 255, 80)))


def wolke_x(f):
    if f < 70:
        return zwischen(f, 45, 70, -30, 16)
    return zwischen(f, 140, 168, 16, 70)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
    for t, x, y, farbe in KLEIN + GROSS:
        blume(bild, f, t, x, y, farbe)
    wx = round(wolke_x(f))                              # die Wolke liegt vor dem Feuerwerk
    farbe = WOLKE
    for t, _, _, glut in KLEIN[2:]:                     # dahinter leuchtet sie nur bunt auf
        if 0 <= f - t < 12:
            farbe = mischen(WOLKE, glut, 0.45)
    for dx, dy, b, h in ((0, 3, 30, 5), (4, 1, 10, 3), (16, 0, 9, 4), (8, 1, 6, 2)):
        bild.rechteck(wx + dx, dy, b, h, farbe)
    bild.rechteck(wx + 1, 7, 28, 1, RAND)
    if 128 <= f < 172:                                  # Windstriche
        for k in range(4):
            x = (f - 128) * 3 - 10 * k - 6
            bild.rechteck(x, 1 + 2 * k, 7, 1, (170, 200, 240))


bilder = szene("kammer", [
    fig("opa", P(0, 6, **R), P(255, 6, **R)),
    fig("kind_gelb", P(0, 12, **R), P(172, 12, **R), P(176, 12, haltung="jubelt", bewegung="huepfen", **R), P(240, 12, haltung="jubelt", **R)),
    fig("hund", P(0, 56, **L), P(240, 56, **L))],
    [eff("frage", 92, 30, 12, 2), eff("frage", 100, 30, 56, 5), eff("ausruf", 135, 14, 12, 2), eff("herz", 212, 26, 56, 5)],
    ende=240, hinten=hinten)
