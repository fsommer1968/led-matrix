"""Vier Pinguine rutschen nacheinander ins eisige Wasser, platsch, platsch, platsch. Der letzte traut sich nicht – bis die anderen ihn aus dem Wasser anfeuern."""
from basis import WEISS
from szene import L, P, R, eff, fig, szene

NAME = "pinguin_kette"
TITEL = "Wer traut sich?"
MODELL = "Opus 5.5"

KANTE = 40
REIN = (40, 64, 88)
LETZTER = 196


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 12, (110, 160, 220))
        b.rechteck(0, 11, KANTE + 1, 5, (225, 235, 250))
        b.rechteck(0, 11, KANTE + 1, 1, WEISS)


def extra(bild, f, leer):
    for y in range(12, 16):                             # Wasser vor den Schwimmern
        for x in range(KANTE + 1, 64):
            bild.setze(x, y, (20, 70, 160) if (x + y + f // 6) % 5 else (60, 120, 210))


def springer(t, warte, auf_x):
    return fig("pinguin", P(0, warte, y=11, **R), P(t - 14, warte, y=11, **R), P(t - 2, KANTE - 4, y=11, haltung="rutscht", **R),
               P(t, KANTE, y=11, haltung="rutscht", bogen=4, **R), P(t + 8, KANTE + 8, y=22, **R), P(130, auf_x, y=22, **L),
               P(146, auf_x, y=15, haltung="jubelt", bewegung="huepfen", **L), P(LETZTER + 8, auf_x, y=15, haltung="jubelt", **L), P(240, auf_x, y=15, haltung="jubelt", bewegung="huepfen", **L))


bilder = szene("kammer", [
    springer(REIN[0], 28, 48), springer(REIN[1], 18, 55), springer(REIN[2], 8, 62),
    fig("pinguin_blau", P(0, -2, y=11, **R), P(110, 30, y=11, **R), P(118, 30, y=11, bewegung="wackeln", **R), P(136, 20, y=11, **L), P(150, 30, y=11, **R),
        P(LETZTER - 12, 30, y=11, **R), P(LETZTER - 2, KANTE - 2, y=11, **R), P(LETZTER, KANTE, y=11, bogen=5, **R), P(LETZTER + 10, KANTE + 6, y=15, haltung="jubelt", **R), P(240, KANTE + 6, y=15, haltung="jubelt", bewegung="huepfen", **R))],
    [eff("funken", REIN[0] + 8, 10, KANTE + 8, 12), eff("funken", REIN[1] + 8, 10, KANTE + 8, 12), eff("funken", REIN[2] + 8, 10, KANTE + 8, 12),
     eff("frage", 120, 24, 30, 0), eff("ausruf", 150, 30, 55, 0), eff("funken", LETZTER + 10, 12, KANTE + 6, 12), eff("herz", LETZTER + 18, 30, 52, 1)],
    ende=240, hinten=hinten, extra=extra)
