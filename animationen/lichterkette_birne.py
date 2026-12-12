"""Die Lichterkette bleibt dunkel, weil eine Birne kaputt ist. Opa tauscht Birne für Birne – erst bei der allerletzten geht alles an, und die Katze hätte es fast wieder verdorben."""
from basis import BUNT, HAUT
from szene import P, R, eff, fig, szene

NAME = "lichterkette_birne"
TITEL = "Die eine kaputte Birne"
MODELL = "Opus 5.5"

BIRNEN = [5 + 5 * i for i in range(12)]
T0, SCHRITT = 30, 12
AN = T0 + 11 * SCHRITT + 4
ZUPF = AN + 34


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.linie(0, 1, 63, 1, (70, 70, 80))


def extra(bild, f, leer):
    aus = f < AN or ZUPF <= f < ZUPF + 14
    for i, x in enumerate(BIRNEN):
        tausch = T0 + i * SCHRITT <= f < T0 + i * SCHRITT + 7
        if aus:
            farbe = (150, 150, 165) if tausch else (55, 55, 68)
        else:
            farbe = BUNT[(i + f // 8) % len(BUNT)]
        bild.rechteck(x, 2, 2, 2, farbe)
        if tausch and f < AN:
            bild.linie(x, 4, x, 6, HAUT)                # Opas Arm


BAHN = [P(0, -4, **R)]
for i, x in enumerate(BIRNEN):
    BAHN += [P(T0 + i * SCHRITT - 4, x - 1, **R), P(T0 + i * SCHRITT + 7, x - 1, **R)]
BAHN += [P(AN + 6, BIRNEN[-1] - 1, bewegung="huepfen"), P(AN + 20, BIRNEN[-1] - 1), P(ZUPF + 2, BIRNEN[-1] - 1, bewegung="wackeln"), P(ZUPF + 16, BIRNEN[-1] - 1), P(236, BIRNEN[-1] - 1)]

bilder = szene("kammer", [
    fig("opa", *BAHN),
    fig("katze", P(0, 30, haltung="sitzt", **R), P(ZUPF - 4, 30, haltung="sitzt", **R), P(ZUPF, 32, haltung="springt", bogen=6, **R), P(ZUPF + 8, 34, haltung="steht", **R), P(ZUPF + 20, 34, haltung="sitzt", **R), P(236, 34, haltung="sitzt", **R))],
    [eff("frage", T0 + 5 * SCHRITT, 20, 32, 0), eff("frage", T0 + 9 * SCHRITT, 20, 52, 0), eff("stern", AN, 20, 30, 0), eff("ausruf", ZUPF + 2, 14, 58, 0), eff("herz", ZUPF + 30, 30, 34, 2)],
    ende=236, hinten=hinten, extra=extra)
