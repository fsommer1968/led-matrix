"""Der Weihnachtsmann hat sich verflogen und landet mit der Karte in der Hand bei den Pinguinen. Die freuen sich trotzdem – und bekommen alle ein Paket."""
from basis import ROT, WEISS
from szene import L, P, R, eff, fig, szene

NAME = "verflogen"
TITEL = "Verflogen"
MODELL = "Opus 5.5"


def extra(bild, f, leer):
    if 62 <= f < 126:                           # Landkarte
        dy = (f // 10) % 2
        bild.rechteck(18, 7 + dy, 6, 4, (240, 230, 190))
        bild.linie(19, 8 + dy, 22, 9 + dy, (0, 110, 220))
        bild.setze(22, 8 + dy, ROT)
        bild.setze(20, 10 + dy, ROT)


def paket(t, x):
    return fig("paket", P(t, 24, y=9, bogen=5), P(t + 16, x - 6, y=13), P(254, x - 6, y=13))


bilder = szene("schneefeld", [
    fig("weihnachtsschlitten", P(2, -10, y=5, **R), P(40, 74, y=9)),
    fig("weihnachtsmann", P(40, -6, **R), P(60, 14, **R), P(140, 14, haltung="jubelt", **R), P(156, 14, **R), P(210, 14, haltung="jubelt", **R), P(254, 14)),
    fig("pinguin", P(92, 72, **L), P(122, 42, **L), P(170, 42, haltung="jubelt", bewegung="huepfen", **L), P(254, 42)),
    fig("pinguin_blau", P(98, 82, **L), P(130, 56, **L), P(192, 56, haltung="jubelt", bewegung="huepfen", **L), P(254, 56)),
    paket(152, 42), paket(174, 56)],
    [eff("frage", 66, 24, 20, 0), eff("frage", 96, 20, 20, 0), eff("ausruf", 128, 16, 22, 1), eff("herz", 214, 32, 26, 4)], extra=extra)
