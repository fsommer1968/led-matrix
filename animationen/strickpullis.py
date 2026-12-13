"""Oma hat gestrickt: Jeder bekommt denselben gelben Pulli mit rotem Muster. Kind, Mama und Opa ziehen ihn brav an – und zum Schluss auch der Hund, der gar nicht begeistert ist."""
from szene import P, R, L, eff, fig, szene
from _pfad import pfad

NAME = "strickpullis"
TITEL = "Omas Strickpullis"
MODELL = "Opus 5.5"

GRUEN, WEISS = (255, 200, 0), (230, 0, 30)
# Name, Zeitpunkt, Endplatz, Pulli-Rechteck relativ zur Mitte (dx, y, Breite, Höhe)
LEUTE = (("kind_rot", 40, 27, (-1, 10, 3, 2)), ("mama", 80, 34, (-1, 8, 3, 3)), ("opa", 120, 41, (-1, 7, 3, 3)), ("hund", 160, 52, (-4, 10, 8, 2)))


def extra(bild, f, leer):
    for name, t, ziel, (dx, y, w, h) in LEUTE:
        if f >= t + 15:
            x = round(pfad(f, [(t + 25, 19, 0), (t + 40, ziel, 0)])[0])
            bild.rechteck(x + dx, y, w, h, GRUEN)
            bild.setze(x + dx + w // 2, y + h // 2, WEISS)


figs = [fig("oma", P(0, 8, **R), P(240, 8, **R))]
for name, t, ziel, _ in LEUTE:
    figs.append(fig(name, P(t - 25, 70, **L), P(t, 19, **L), P(t + 25, 19, **L), P(t + 40, ziel, **R), P(240, ziel, **L)))
bilder = szene("kammer", figs,
    [eff("herz", t + 8, 15, 12, 1) for _, t, _, _ in LEUTE] + [eff("frage", 205, 30, 52, 4)],
    ende=240, extra=extra)
