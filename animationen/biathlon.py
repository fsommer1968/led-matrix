"""Vier Schüsse, vier Treffer. Beim fünften kommt dem Skijäger ein Vogel zuvor."""
from basis import GELB, WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "biathlon"
TITEL = "Biathlon"
MODELL = "Opus 5.5"

SCHUSS = [64, 84, 104, 124]
FEHL = [146, 162]
PICK = 198
X0, TAKT = 39, 5


def liegt(bild, x, y):
    """Der Schütze liegt im Schnee und zielt nach rechts."""
    bild.rechteck(x, y, 5, 2, (0, 200, 60))
    bild.rechteck(x - 4, y, 4, 2, (50, 60, 90))
    bild.rechteck(x + 5, y - 1, 2, 3, (235, 180, 140))
    bild.rechteck(x + 4, y - 2, 3, 2, GELB)
    bild.rechteck(x + 7, y, 8, 1, (190, 195, 215))
    bild.rechteck(x + 6, y + 1, 2, 1, (120, 70, 30))


def extra(bild, f, leer):
    for b in (bild, leer):                      # die Scheiben
        b.rechteck(37, 5, 26, 5, (40, 45, 65))
        b.rechteck(39, 10, 1, 4, (90, 95, 115))
        b.rechteck(60, 10, 1, 4, (90, 95, 115))
    for n in range(5):
        t = SCHUSS[n] if n < 4 else PICK
        x = X0 + n * TAKT
        getroffen = f >= t
        bild.rechteck(x, 6, 3, 3, WEISS if getroffen else (5, 5, 10))
        bild.setze(x + 1, 7, WEISS if getroffen else (90, 90, 110))
    if 44 <= f < 220:
        liegt(bild, 9, 12)
    for n, t in enumerate(SCHUSS + FEHL):       # das Geschoss
        u = f - t + 5
        if 0 <= u < 5:
            zx, zy = (X0 + n * TAKT + 1, 7) if n < 4 else (62, 2 + (n - 4) * 9)
            p = u / 5
            bild.rechteck(round(24 + (zx - 24) * p), round(12 + (zy - 12) * p), 3, 1, GELB)
        if 0 <= u < 3:
            bild.rechteck(24, 11, 2, 3, (255, 160, 0))


bilder = szene("schneefeld", [
    fig("skifahrer", P(4, -8, **R), P(43, 8, haltung="tief", **R)),
    fig("skifahrer", P(220, 10, haltung="steht", bewegung="huepfen", **R), P(250, 10, **R)),
    fig("rotkehlchen", P(168, 70, y=5, haltung="fliegt", **L), P(188, 60, y=4, haltung="steht", **L), P(PICK, 60, y=5, bewegung="wackeln", **L), P(PICK + 8, 60, y=4, **L), P(226, 60, y=4, haltung="fliegt", **R), P(250, 72, y=1))],
    [eff("stern", SCHUSS[0], 10, 40, 2), eff("stern", SCHUSS[1], 10, 45, 2), eff("stern", SCHUSS[2], 10, 50, 2), eff("stern", SCHUSS[3], 10, 55, 2), eff("frage", FEHL[1] + 6, 22, 10, 2), eff("ausruf", PICK, 18, 12, 2), eff("konfetti", PICK + 4, 40, 20, 0), eff("herz", 226, 22, 18, 1)], ende=250, extra=extra)
