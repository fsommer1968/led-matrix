"""Beim Backen wird die Eieruhr vergessen: Rauch steigt aus dem Ofen, das erste Blech ist schwarz. Beim zweiten Blech wird aufgepasst – goldbraun."""
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "plaetzchen_verbrannt"
TITEL = "Das schwarze Blech"
MODELL = "Opus 5.5"

RAUCH, RAUS, ZWEITES = 70, 100, 190
SCHWARZ, GOLD = (30, 25, 25), (220, 150, 60)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(40, 3, 20, 11, (170, 170, 180))      # der Ofen
        b.rechteck(42, 6, 16, 6, (30, 20, 20))
        b.rechteck(42, 4, 16, 1, (90, 90, 100))
        b.rechteck(50, 1, 3, 2, (230, 230, 230))        # die Eieruhr
        b.setze(51, 0, (220, 30, 40))


def extra(bild, f, leer):
    drin = f < RAUS or RAUS + 50 <= f < ZWEITES
    glut = (255, 120, 30) if f % 10 < 6 else (200, 80, 20)
    if drin:
        bild.rechteck(43, 7, 14, 4, glut)
        for k in range(5):
            farbe = SCHWARZ if (RAUCH - 20 <= f < RAUS) else GOLD if f >= RAUS else (200, 170, 120)
            bild.rechteck(44 + 3 * k, 9, 2, 1, farbe)
    if RAUCH - 6 <= f < RAUCH + 4 and f % 4 < 2:        # die Uhr klingelt zu spät
        bild.setze(49, 0, (255, 255, 255))
        bild.setze(53, 0, (255, 255, 255))
    if RAUS <= f < RAUS + 50:                           # schwarzes Blech
        bild.rechteck(30, 8, 9, 1, (140, 140, 150))
        for k in range(4):
            bild.rechteck(31 + 2 * k, 7, 1, 1, SCHWARZ)
    if f >= ZWEITES:                                    # goldenes Blech
        bild.rechteck(30, 8, 9, 1, (140, 140, 150))
        for k in range(4):
            bild.rechteck(31 + 2 * k, 7, 1, 1, GOLD)


bilder = szene("kammer", [
    fig("mama", P(0, 12, **R), P(RAUCH, 12, **R), P(RAUCH + 4, 12, haltung="steht", bewegung="wackeln", **R), P(RAUS - 4, 36, **R), P(RAUS + 40, 36, **R), P(ZWEITES - 6, 36, **R), P(240, 36, **R)),
    fig("kind_gelb", P(0, -6, **R), P(ZWEITES + 4, 20, **R), P(ZWEITES + 8, 20, haltung="jubelt", bewegung="huepfen"), P(240, 20, haltung="jubelt"))],
    [eff("rauch", RAUCH - 20, 60, 50, 3), eff("ausruf", RAUCH + 2, 14, 12, 0), eff("frage", RAUS + 6, 30, 36, 0), eff("stern", ZWEITES + 2, 20, 34, 3), eff("herz", ZWEITES + 16, 30, 36, 0)],
    ende=240, hinten=hinten, extra=extra)
