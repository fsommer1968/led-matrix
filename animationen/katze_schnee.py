"""Der Kater setzt die Pfote in den ersten Schnee. Viel zu kalt – mit hohen Sätzen springt er zurück ins Haus, und die Maus hat freie Bahn."""
from basis import GELB
from szene import L, P, R, eff, fig, szene

NAME = "katze_schnee"
TITEL = "Viel zu kalt"
MODELL = "Opus 5.5"


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 12, 14, (80, 30, 14))
        b.rechteck(0, 0, 14, 2, (220, 230, 255))
        b.rechteck(2, 5, 8, 9, (255, 185, 70) if f < 252 else (255, 185, 70))
        b.rechteck(1, 4, 10, 1, (140, 70, 20))
    if 60 <= f < 172:                           # Pfotenabdrücke
        for k in range(3):
            if f >= 60 + 12 * k:
                bild.rechteck(20 + k * 4, 14, 2, 1, (60, 75, 130))


def extra(bild, f, leer):
    if 120 <= f < 138:                          # Schneeklumpen von oben
        y = min(5, (f - 120) // 2)
        if f < 132:
            bild.rechteck(32, y, 4, 2, (255, 255, 255))
        else:
            for k in range(6):
                bild.setze(28 + k * 2, 5 - (f - 132) // 2 + k % 2 * 2, (255, 255, 255))


bilder = szene("schneefeld", [
    fig("kater", P(6, 5, **R), P(44, 19, **R), P(52, 19, haltung="tatze", **R), P(60, 19, haltung="sitzt", bewegung="wackeln", **R), P(82, 19, **R), P(102, 30, **R), P(110, 30, haltung="sitzt", **R), P(131, 30, haltung="buckel", bewegung="wackeln", **R), P(146, 30, haltung="springt", bogen=7, **L), P(155, 18, haltung="springt", bogen=6, **L), P(164, 5, haltung="sitzt", **R), P(250, 5)),
    fig("maeuschen", P(176, 72, **L), P(206, 46, **L), P(218, 46, bewegung="huepfen", **L), P(226, 46, bewegung="huepfen", **L), P(250, 24))],
    [eff("ausruf", 53, 14, 27, 2), eff("frage", 84, 14, 20, 0), eff("ausruf", 132, 14, 40, 2), eff("ausruf", 208, 18, 16, 5), eff("note", 216, 24, 46, 4)],
    ende=250, hinten=hinten, extra=extra)
