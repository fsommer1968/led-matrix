"""In der Silvesternacht stehen die Nachbarn um den Feuerkorb, und Funken steigen in den Sternenhimmel. Ein frierender Hund legt sich vor die Glut und wärmt die Pfoten, bis ihn ein Funke an der Nase kitzelt und er sich andersherum hinlegt."""
from basis import mischen
from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel

NAME = "feuerkorb"
TITEL = "Am Feuerkorb"
MODELL = "Opus 5.5"

EISEN, GLUT = (80, 80, 95), (200, 40, 0)
FLAMME = ((255, 90, 0), (255, 170, 0), (255, 230, 80))
MX, KITZEL = 32, 150


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        b.rechteck(MX - 3, 5, 7, 4, EISEN)              # Korb aus Eisen auf drei Beinen
        for x in (MX - 2, MX, MX + 2):
            b.rechteck(x, 6, 1, 2, GLUT)
        b.rechteck(MX - 2, 9, 1, 4, EISEN)
        b.rechteck(MX + 2, 9, 1, 4, EISEN)
    for k in range(5):                                  # Flammen
        h = 2 + (f // 3 + k * 7) % 3
        bild.rechteck(MX - 2 + k, 5 - h, 1, h, FLAMME[(k + f // 4) % 2])
        bild.setze(MX - 2 + k, 5 - h, FLAMME[2])
    for k in range(6):                                  # Funken steigen auf
        u = (f + k * 11) % 36
        x = MX - 2 + (k * 3) % 5 + round(u / 9 * ((k % 3) - 1))
        bild.setze(x, 2 - u // 3, mischen((0, 0, 0), FLAMME[2 - k % 2], 1 - u / 40))
    if KITZEL - 12 <= f < KITZEL:                       # ein Funke sinkt auf die Hundenase
        p = (f - KITZEL + 12) / 12
        bild.setze(MX - 1 - 5 * p, 1 + 9 * p, FLAMME[2])


bilder = szene("kammer", [
    fig("opa", P(0, 14, **R), P(240, 14, **R)),
    fig("mama", P(0, 49, **L), P(240, 49, **L)),
    fig("hund", P(0, -8, bewegung="wackeln", **R), P(50, 30, bewegung="wackeln", **R), P(56, 30, haltung="liegt", bewegung="wackeln", **L),
        P(80, 30, haltung="liegt", **L), P(KITZEL, 30, haltung="steht", bewegung="huepfen", **L), P(KITZEL + 14, 30, **R),
        P(KITZEL + 22, 30, haltung="liegt", **R), P(240, 30, haltung="liegt", **R))],
    [eff("frage", 30, 20, 14, 1), eff("herz", 96, 30, 22, 5), eff("ausruf", KITZEL, 14, 25, 4),
     eff("rauch", KITZEL + 2, 20, 26, 8), eff("herz", KITZEL + 40, 30, 14, 1), eff("herz", KITZEL + 46, 30, 49, 1)],
    ende=240, hinten=hinten)
