"""Das Pferd kommt auf die frisch verschneite Weide, legt sich hin und wälzt sich mit allen vieren in der Luft. Dann steht es auf, schüttelt sich und wiehert vor Glück."""
from szene import L, P, R, eff, fig, gestalt, szene
from _winterbild import winterhimmel

NAME = "pferd_waelzt"
TITEL = "Schneebad"
MODELL = "Opus 5.5"

RUNTER, HOCH = 60, 150
ZEILEN, FARBEN = gestalt("pferd")


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        for x in (4, 16, 28, 40, 52):                  # Zaun
            b.rechteck(x, 9, 1, 4, (150, 110, 70))
        b.rechteck(0, 10, 64, 1, (150, 110, 70))


def extra(bild, f, leer):
    if RUNTER <= f < HOCH:                             # auf dem Rücken, Beine strampeln
        oben = list(reversed(ZEILEN))
        if f // 4 % 2:
            oben = [z.replace("e", ".") if i < 2 else z for i, z in enumerate(oben)]
        rueber = (f - RUNTER) // 18 % 2
        bild.figur(25 + rueber, 8, oben, FARBEN, spiegeln=bool(rueber))
        if f // 3 % 3 == 0:
            for k in range(4):
                bild.setze(22 + k * 7 + f % 3, 11 - (f + k) % 3, (240, 245, 255))


bilder = szene("kammer", [
    fig("pferd", P(0, -10, **R), P(RUNTER - 20, 32, **R), P(RUNTER - 1, 32, **R)),
    fig("pferd", P(HOCH, 32, **R), P(HOCH + 4, 32, bewegung="wackeln", **R), P(HOCH + 30, 32, **R), P(HOCH + 50, 32, **R), P(240, 70, **R))],
    [eff("herz", RUNTER + 30, 30, 32, 2), eff("funken", HOCH + 4, 24, 32, 8), eff("note", HOCH + 32, 30, 42, 1), eff("note", HOCH + 44, 30, 44, 1)],
    wetter="schnee", ende=240, hinten=hinten, extra=extra)
