"""Der Hausmeister streut sorgfältig Salz auf den vereisten Gehweg, Schritt für Schritt. Auf dem Rückweg rutscht er genau auf der einzigen Stelle aus, die er vergessen hat."""
from basis import WEISS
from szene import P, R, L, eff, fig, gestalt, szene, zwischen

NAME = "streusalz"
TITEL = "Das Streusalz"
MODELL = "Opus 5.5"

WENDE, RUTSCH = 140, 176
OPA, FO = gestalt("opa", liegend=True)
LUECKE = (28, 33)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 13, 64, 1, (150, 210, 255))       # das Eis


def gestreut(f):
    return round(zwischen(f, 20, WENDE, 0, 64))


def extra(bild, f, leer):
    g = gestreut(f)
    for x in range(0, g, 2):                            # die Salzkörner
        if not LUECKE[0] <= x <= LUECKE[1]:
            bild.setze(x + (x // 2) % 2, 13, (240, 240, 240))
    if 20 <= f < WENDE and (f // 4) % 2:                # Salz fliegt aus dem Eimer
        x = g
        for k in range(3):
            bild.setze(x + 2 + k, 10 + k, WEISS)
    if f < RUTSCH and f >= 10:                          # der Eimer
        ex = round(zwischen(f, 20, WENDE, 2, 60)) + 2 if f < WENDE else round(zwischen(f, WENDE, RUTSCH, 62, 32)) - 3
        bild.rechteck(ex, 9, 2, 2, (150, 150, 165))
    if RUTSCH <= f:                                     # er liegt auf dem Eis
        bild.figur(25, 11 if f >= RUTSCH + 4 else 9, OPA, FO)
        if f >= RUTSCH + 4:
            bild.rechteck(18, 10, 2, 2, (150, 150, 165))


bilder = szene("strasse", [
    fig("opa", P(0, -2, **R), P(20, 0, **R), P(WENDE, 58, **R), P(WENDE + 4, 60, **L), P(RUTSCH - 4, 31, **L), P(RUTSCH - 1, 31, bewegung="wackeln", **L)),
    fig("kind_gelb", P(RUTSCH + 20, 72, y=13, **L), P(RUTSCH + 44, 44, y=13, **L), P(RUTSCH + 48, 44, haltung="winkt"), P(244, 44, haltung="winkt"))],
    [eff("ausruf", RUTSCH - 4, 14, 31, 0), eff("stern", RUTSCH + 4, 30, 30, 4), eff("frage", RUTSCH + 36, 30, 28, 4), eff("herz", RUTSCH + 54, 30, 44, 0)],
    wetter="schnee", ende=244, hinten=hinten, extra=extra)
