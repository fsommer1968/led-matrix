"""Am Silvesterabend steht die Tischbombe auf dem Tisch. Ein Zug an der Schnur – es knallt, Hütchen, Tröten und Konfetti fliegen, und plötzlich trägt auch die Katze einen Hut."""
from szene import P, R, L, eff, fig, szene

NAME = "tischbombe"
TITEL = "Die Tischbombe"
MODELL = "Opus 5.5"

KNALL = 90
# Hutfarbe, Kopf oben (x, y) für die, die zum Schluss einen Hut tragen
HUETE = (((255, 0, 160), (12, 4)), ((0, 200, 255), (46, 3)), ((255, 210, 0), (57, 5)))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(18, 9, 24, 1, (150, 90, 40))         # Tisch
        b.rechteck(20, 10, 1, 4, (110, 60, 25))
        b.rechteck(39, 10, 1, 4, (110, 60, 25))


def hut(bild, x, y, farbe):
    bild.setze(x, y - 2, farbe)
    bild.rechteck(x - 1, y - 1, 3, 1, farbe)
    bild.setze(x, y - 3, (255, 255, 255))


def extra(bild, f, leer):
    if f < KNALL:
        bild.rechteck(28, 5, 4, 4, (220, 20, 30))      # Tischbombe
        bild.rechteck(28, 6, 4, 1, (255, 210, 0))
        bild.rechteck(29, 4, 2, 1, (255, 210, 0))
        bild.linie(31, 5, 34 + (f > KNALL - 20), 7 + (f > KNALL - 20), (230, 230, 230))
        return
    u = f - KNALL
    for k, (farbe, (hx, hy)) in enumerate(HUETE):
        if u < 30:                                      # Hüte fliegen
            p = u / 30
            hut(bild, round(30 + (hx - 30) * p), round(4 + (hy - 4) * p - 8 * p * (1 - p)), farbe)
        else:
            hut(bild, hx, hy, farbe)
    if u < 40:
        bild.linie(25, 4 - u // 8, 22 - u // 6, 2, (80, 255, 120))   # Tröte


bilder = szene("kammer", [
    fig("kind_rot", P(0, 12, **R), P(KNALL - 25, 12, **R), P(KNALL, 12, haltung="jubelt", **R), P(240, 12, haltung="jubelt", **R)),
    fig("mama", P(0, 46, **L), P(240, 46, **L)),
    fig("katze", P(0, 57, haltung="sitzt", **L), P(KNALL + 10, 57, haltung="sitzt", **L), P(240, 57, haltung="sitzt", **L))],
    [eff("stern", KNALL, 8, 30, 5), eff("konfetti", KNALL, 40, 30, 0), eff("ausruf", KNALL + 2, 20, 57, 0), eff("frage", KNALL + 45, 40, 57, 0), eff("herz", 200, 30, 12, 0)],
    ende=240, hinten=hinten, extra=extra)
