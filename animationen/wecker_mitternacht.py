"""Alle sind auf dem Sofa eingeschlafen. Um Mitternacht klingelt der Wecker, doch niemand wacht auf – nur der Hund springt hoch, wirft sich einen Partyhut über und feiert ganz allein."""
from basis import BUNT, klein_text
from szene import L, P, R, eff, fig, schnarchen, szene
from _silvesterbild import nachtstube, rakete

NAME = "wecker_mitternacht"
TITEL = "Der Hund feiert"
MODELL = "Opus 5.5"

KLINGEL, HUT = 60, 100


def hinten(bild, f, leer):
    for b in (bild, leer):
        nachtstube(b, fenster=(44, 1, 18, 8))
        b.rechteck(2, 9, 26, 3, (40, 70, 130))
        b.rechteck(1, 6, 2, 6, (40, 70, 130))
        b.rechteck(27, 6, 2, 6, (40, 70, 130))
        b.rechteck(32, 10, 6, 1, (120, 72, 36))


def extra(bild, f, leer):
    klein_text(bild, 32, 2, "12", (255, 220, 90) if KLINGEL <= f < KLINGEL + 40 and f % 6 < 3 else (200, 200, 200))
    bild.rechteck(33, 8, 4, 2, (220, 30, 40))
    for x in (6, 14, 22):
        schnarchen(bild, f, x, 2)
    for i, t in enumerate(range(KLINGEL + 10, 230, 14)):
        rakete(bild, f, t, 47 + (i * 5) % 13, BUNT[i % len(BUNT)], fenster=(44, 1, 18, 8))
    if f >= HUT:                                        # Partyhut auf dem Hund
        x = 40 + (2 if (f // 10) % 2 else 0)
        for k in range(3):
            bild.rechteck(x + 1 - k // 2, 5 + k, 1 + k, 1, BUNT[(k + f // 8) % len(BUNT)])


bilder = szene("kammer", [
    fig("mama", P(0, 6, y=11, **R), P(240, 6, y=11, **R)), fig("opa", P(0, 14, y=11, **R), P(240, 14, y=11, **R)), fig("kind_rot", P(0, 20, y=11, **R), P(240, 20, y=11, **R)),
    fig("hund", P(0, 36, haltung="liegt", **L), P(KLINGEL, 36, haltung="liegt", **L), P(KLINGEL + 6, 36, haltung="steht", bogen=4, **L), P(HUT, 38, haltung="sitzt", **L), *[P(t, 38 + (2 if (t // 10) % 2 else 0), haltung="sitzt", bewegung="huepfen", **(R if (t // 20) % 2 else L)) for t in range(HUT + 10, 231, 20)], P(240, 40, haltung="sitzt", **L))],
    [eff("ausruf", KLINGEL + 2, 20, 38, 0), eff("konfetti", HUT + 10, 120, 40, 2), eff("herz", 200, 30, 40, 0)],
    ende=240, hinten=hinten, extra=extra)
