"""Zwei junge Rehe springen im Schnee übermütig umeinander herum. Erst als die Mutter ruft, trotten sie brav zu ihr zurück."""
from szene import P, R, L, eff, fig, szene

NAME = "rehkitz_spiel"
TITEL = "Die spielenden Kitze"
MODELL = "Opus 5.5"

RUF = 170


def kitz(versatz):
    b, rechts = [], versatz == 0
    for i, t in enumerate(range(versatz, RUF - 10, 30)):
        x = 14 + 22 * ((i + (versatz > 0)) % 2)
        b.append(P(t, x, haltung="springt", bogen=4, **(R if rechts else L)))
        rechts = not rechts
    return b + [P(RUF + 10, b[-1].x if hasattr(b[-1], "x") else 30, haltung="geht", **R), P(RUF + 45, 46, **R), P(240, 46, haltung="frisst", **R)]


bilder = szene("schneefeld", [
    fig("reh", P(0, 58, **L), P(RUF, 58, **L), P(RUF + 2, 58, **L), P(240, 58, **L)),
    fig("reh", *kitz(0)),
    fig("reh", *kitz(15))],
    [eff("note", RUF, 20, 54, 0), eff("herz", 215, 25, 52, 0)], ende=240)
