"""Im Sessellift fahren ein Kind, ein Pinguin und ein Schneemann den Berg hinauf. Im letzten Sessel ist der Weihnachtsmann eingenickt."""
from basis import WEISS
from szene import L, P, R, eff, fig, gestalt, szene

NAME = "sessellift"
TITEL = "Der Sessellift"
MODELL = "Opus 5.5"

GAESTE = ["kind_gelb", "pinguin", "schneemann", "weihnachtsmann"]
ABSTAND = 27
SEIL = (120, 125, 150)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 1, SEIL)
        b.rechteck(31, 0, 2, 14, (80, 84, 105))  # Stütze
        b.rechteck(28, 0, 8, 1, (150, 155, 180))


def extra(bild, f, leer):
    for k, name in enumerate(GAESTE):
        x = round(-14 - k * ABSTAND + f * 0.66)
        if not -14 <= x <= 72:
            continue
        z, farben = gestalt(name)
        z = z[-11:]
        b = len(z[0])
        y = 12 - len(z) + (0 if len(z) < 10 else 0)
        bild.rechteck(x - 5, 0, 1, 11, SEIL)    # Bügel hinter dem Gast
        bild.rechteck(x - 5, 10, 10, 1, (200, 40, 40))
        bild.rechteck(x - 5, 7, 1, 4, (200, 40, 40))
        fuesse = 1 if len(z) < 10 else 2
        bild.figur(x - b // 2, 10 + fuesse - len(z), z, farben)
        bild.rechteck(x - 4, 10, 9, 1, (200, 40, 40))
        if name == "kind_gelb":                 # Ski an den Füßen
            bild.rechteck(x - 4, 12, 9, 1, (0, 160, 255))
        if name == "weihnachtsmann":            # er schläft
            t = f // 6 % 5
            zx, zy = x + 5 + t // 2, 5 - t
            for dx, dy in ((0, 0), (1, 0), (2, 0), (1, 1), (0, 2), (1, 2), (2, 2)):
                bild.setze(zx + dx, zy + dy, (120, 160, 255))


bilder = szene("schneefeld", [
    fig("hase", P(20, 72, **L), P(60, 50, haltung="maennchen", **L), P(150, 50, haltung="maennchen", **R), P(172, 72, **R))],
    [eff("frage", 96, 20, 50, 1)], ende=248, hinten=hinten, extra=extra)
