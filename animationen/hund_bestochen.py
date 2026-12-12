"""Der Hofhund bellt den Weihnachtsmann an und lässt ihn nicht vorbei. Ein Knochen aus dem Sack, und schon wedelt er und begleitet ihn ein Stück."""
from szene import L, P, R, ball, eff, fig, szene

NAME = "hund_bestochen"
TITEL = "Der bestochene Wachhund"
MODELL = "Opus 5.5"

STOPP, WURF = 50, 110


def extra(bild, f, leer):
    u = f - WURF
    if 0 <= u < 16:                                      # Knochen fliegt
        p = u / 15
        x, y = round(18 + 22 * p), round(7 + 5 * p - 8 * p * (1 - p))
        bild.rechteck(x - 1, y, 3, 1, (240, 240, 230))
        bild.setze(x - 2, y - 1, (240, 240, 230))
        bild.setze(x + 2, y + 1, (240, 240, 230))


bilder = szene("strasse", [
    fig("weihnachtsmann", P(0, -6, **R), P(STOPP, 18, **R), P(WURF + 30, 18, **R), P(WURF + 34, 18, haltung="jubelt", **R), P(WURF + 50, 18, **R), P(240, 70, **R)),
    fig("hund", P(0, 42, haltung="sitzt", **L), P(STOPP - 10, 42, haltung="sitzt", **L), P(STOPP - 8, 40, bewegung="wackeln", **L), P(WURF + 14, 40, **L), P(WURF + 18, 40, haltung="liegt", **L),
        P(WURF + 44, 40, haltung="steht", bewegung="wackeln", **R), P(WURF + 54, 40, **R), P(240, 86, **R))],
    [eff("ausruf", STOPP - 8, 12, 40, 0), eff("ausruf", STOPP + 12, 12, 40, 0), eff("ausruf", STOPP + 32, 12, 40, 0),
     eff("frage", STOPP + 20, 30, 18, 0), eff("herz", WURF + 22, 30, 40, 2), eff("herz", WURF + 60, 30, 40, 2)],
    wetter="schnee", ende=240, extra=extra)
