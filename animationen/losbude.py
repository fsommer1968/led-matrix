"""An der Losbude zieht ein Kind eine Niete nach der anderen. Dann kommt der Hauptgewinn: ein Teddy, größer als das Kind."""
from basis import GELB, GRUEN, ROT, WEISS
from szene import L, P, R, eff, fig, sternchen, szene, zwischen

NAME = "losbude"
TITEL = "Hauptgewinn!"
MODELL = "Opus 5.5"

LOSE = [(40, "x"), (84, "x"), (128, "s")]


def hinten(bild, f, leer):
    for b in (bild, leer):
        for x in range(42, 64):                 # gestreiftes Dach
            farbe = ROT if (x - 42) // 3 % 2 == 0 else WEISS
            b.rechteck(x, 0, 1, 3, farbe)
            b.setze(x, 3, farbe if (x - 42) % 3 == 1 else (30, 10, 30))
        b.rechteck(42, 4, 22, 10, (50, 14, 60))
        b.rechteck(42, 10, 22, 4, (150, 75, 15))
        b.rechteck(42, 10, 22, 1, (210, 120, 40))
        for x, farbe in ((58, (0, 160, 255)), (62, (255, 60, 160))):
            b.rechteck(x - 1, 6, 2, 2, farbe)
            b.rechteck(x - 1, 8, 2, 2, farbe)


def los(bild, f, t, art):
    u = f - t
    if not 0 <= u < 36:
        return
    hoch = min(9, 1 + u // 2)
    x0, y0 = 14, 1
    bild.rechteck(x0, y0, 13, hoch, WEISS)
    bild.rechteck(x0 - 1, y0 + hoch, 15, 1, (200, 190, 160))
    if u >= 17:
        if art == "x":
            for k in range(7):
                for dx in (0, 1):
                    bild.setze(x0 + 2 + k + dx, y0 + 1 + k, ROT)
                    bild.setze(x0 + 8 - k + dx, y0 + 1 + k, ROT)
        else:
            for dy, z in enumerate(("...ss...", "...ss...", "ssssssss", ".ssssss.", "..ssss..", ".ss..ss.", "ss....ss")):
                for dx, c in enumerate(z):
                    if c == "s":
                        bild.setze(x0 + 2 + dx, y0 + 1 + dy, (255, 170, 0))


def extra(bild, f, leer):
    for t, art in LOSE:
        los(bild, f, t, art)


bilder = szene("schneefeld", [
    fig("wichtel", P(0, 49, y=10, **L), P(174, 49, y=10, haltung="jubelt", **L), P(216, 49, y=10, **L), P(254, 49, y=10)),
    fig("kind_gelb", P(4, -6, **R), P(32, 34, **R), P(164, 34, haltung="jubelt", bewegung="huepfen", **R), P(184, 34, **L), P(186, 34, haltung="geht", **L), P(202, 27, **L), P(244, -8, **L)),
    fig("teddy", P(168, 47, y=10, bogen=2, **L), P(182, 34, y=11, **L), P(188, 32, y=11, bewegung="wackeln", **L), P(202, 27, y=11, **L), P(244, -8, y=11, **L))],
    [eff("konfetti", 146, 40, 34, 0), eff("funken", 146, 24, 20, 5), eff("herz", 204, 26, 33, 0)], ende=248, hinten=hinten, extra=extra)
