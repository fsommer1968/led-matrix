"""Das Hundegespann wartet ungeduldig im Schnee und zappelt schon. Beim Startsignal springen alle los – und der Fahrer fällt hinten vom Schlitten."""
from szene import P, R, L, eff, fig, gestalt, szene

NAME = "hundegespann"
TITEL = "Das Hundegespann"
MODELL = "Opus 5.5"

START, FALL, AUF = 80, 86, 150
HUNDE = (("husky", 40), ("husky_dunkel", 49), ("husky", 58))


def extra(bild, f, leer):
    if START <= f < START + 60:                         # Zugleine zum Schlitten
        dx = round((f - START) * 1.6)
        bild.linie(36 + dx, 10, 40 + dx, 10, (120, 90, 60))
    if FALL <= f < AUF:
        zeilen, farben = gestalt("wanderer", "steht", liegend=True)
        bild.figur(18, 13 - len(zeilen) + 1, zeilen, farben, False)


def hund(name, x):
    return fig(name, P(0, x, haltung="sitzt", **R), P(40, x, haltung="sitzt", **R), P(41, x, haltung="spielt", bewegung="huepfen", **R), P(START, x, **R), P(START + 60, x + 96, **R))


bilder = szene("schneefeld", [
    fig("schlitten", P(0, 31, **R), P(START, 31, **R), P(START + 60, 127, **R)),
    fig("wanderer", P(0, 26, **R), P(FALL, 30, **R)),
    fig("wanderer", P(AUF, 21, haltung="schaut", **R), P(AUF + 30, 21, haltung="schaut", **R), P(AUF + 35, 21, **R), P(240, 70, **R)),
    *[hund(n, x) for n, x in HUNDE]],
    [eff("ausruf", START - 6, 10, 26, 0), eff("stern", FALL + 2, 14, 22, 6), eff("frage", AUF + 5, 25, 21, 0)],
    ende=240, extra=extra)
