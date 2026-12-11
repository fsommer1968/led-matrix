"""Ein verlorener Handschuh liegt im Schnee. Eine Maus zieht ein, dann eine zweite – jetzt schauen beide heraus."""
from basis import ROT, WEISS
from szene import L, P, R, eff, fig, gestalt, schnarchen, szene

NAME = "handschuh"
TITEL = "Haus aus Wolle"
MODELL = "Opus 5.5"

DUNKEL = (150, 0, 20)


def extra(bild, f, leer):
    kopf, farben = gestalt("maeuschen", "schreck")
    if f >= 78:                                 # schaut aus dem Daumen
        hoch = min(4, (f - 78) // 4 + 1) - (1 if 118 <= f < 124 else 0)
        bild.figur(33, 4 - hoch, kopf[:hoch], farben)
    for b in (bild, leer):
        for y, rechts in ((7, 40), (8, 42), (9, 43), (10, 44), (11, 44), (12, 43), (13, 41)):
            b.rechteck(26, y, rechts - 25, 1, ROT)  # Hand
        for y, x, breit in ((6, 28, 8), (5, 30, 7), (4, 32, 6), (3, 34, 4)):
            b.rechteck(x, y, breit, 1, ROT)     # Daumen
        b.rechteck(22, 7, 4, 7, (225, 230, 245))  # Bund
        for y in (8, 10, 12):
            b.rechteck(22, y, 4, 1, (160, 170, 205))
        for x in range(27, 43):                 # Strickmuster
            b.setze(x, 9 + abs(x % 4 - 2), WEISS)
        b.rechteck(26, 13, 16, 1, DUNKEL)
    if f >= 172:                                # die zweite schaut aus dem Bund
        breit = min(5, (f - 172) // 3 + 1)
        z = [r[:breit] for r in kopf]
        bild.figur(22 - breit, 8, z, farben)
    if 212 <= f < 250:
        schnarchen(bild, f, 38, 2)


bilder = szene("schneefeld", [
    fig("maeuschen", P(4, -6, **R), P(34, 12, **R), P(48, 12, bewegung="huepfen", **R), P(58, 12, **R), P(72, 30, **R)),
    fig("maeuschen", P(96, 70, **L), P(122, 50, **L), P(140, 50, bewegung="huepfen", **L), P(148, 50, y=13, **L), P(150, 50, bogen=9, **L), P(168, 14, **R), P(172, 26, **R))],
    [eff("frage", 36, 16, 14, 1), eff("ausruf", 50, 10, 14, 1), eff("frage", 124, 14, 50, 1), eff("ausruf", 136, 12, 50, 1), eff("herz", 186, 26, 24, 2)], wetter="schnee", extra=extra)
