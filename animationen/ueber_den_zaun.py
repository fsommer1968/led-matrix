"""Um Mitternacht kommen zwei Nachbarn an den verschneiten Gartenzaun und stoßen darüber an. Die Gläser klingen – und der ganze Schnee rutscht vom Zaun."""
from szene import P, R, L, eff, fig, szene

NAME = "ueber_den_zaun"
TITEL = "Prost über den Zaun"
MODELL = "Opus 5.5"

PROST = 110


def hinten(bild, f, leer):
    for b in (bild, leer):
        for x in range(20, 45, 3):
            b.rechteck(x, 8, 1, 6, (150, 110, 70))
        b.rechteck(20, 9, 25, 1, (150, 110, 70))
    if f < PROST + 4:
        bild.rechteck(20, 7, 25, 1, (240, 245, 255))
        for x in range(20, 45, 3):
            bild.setze(x, 7, (240, 245, 255))


def extra(bild, f, leer):
    u = f - PROST
    for x, d in ((29, 1), (36, -1)):                    # Gläser
        gx = x + (min(2, u // 2) * d if 0 <= u < 20 else 0)
        bild.rechteck(gx, 5, 1, 2, (255, 230, 150))
    if 0 <= u < 6:
        bild.setze(32, 3, (255, 255, 255))
    if 4 <= u < 24:
        for x in range(20, 45, 2):
            bild.setze(x, 7 + (u - 4) // 3, (240, 245, 255))


bilder = szene("dorf", [
    fig("opa", P(0, -4, **R), P(60, 26, **R), P(240, 26, **R)),
    fig("wanderer", P(20, 70, **L), P(80, 40, **L), P(240, 40, **L))],
    [eff("stern", PROST, 8, 32, 2), eff("ausruf", PROST + 10, 20, 32, 0), eff("herz", 180, 30, 33, 1)],
    wetter="feuerwerk", ende=240, hinten=hinten, extra=extra)
