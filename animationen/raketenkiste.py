"""Opa trägt die Raketenkiste stolz hinaus in den Schnee – und stolpert. Alle Raketen liegen verstreut, und der Hund bringt sie ihm eine nach der anderen zurück."""
from szene import P, R, L, eff, fig, szene
from _pfad import pfad

NAME = "raketenkiste"
TITEL = "Die Raketenkiste"
MODELL = "Opus 5.5"

STOLPERN = 80
OPA = [(0, -4, 0), (STOLPERN, 24, 0)]
LIEGEN = ((30, 13), (36, 12), (41, 13), (47, 12))
HOLEN = (120, 150, 180, 210)
STAB, KOPF = (200, 170, 110), (220, 30, 30)


def rakete(bild, x, y, quer=True):
    if quer:
        bild.rechteck(x, y, 4, 1, STAB)
        bild.setze(x + 4, y, KOPF)
    else:
        bild.rechteck(x, y - 3, 1, 4, STAB)
        bild.setze(x, y - 4, KOPF)


def extra(bild, f, leer):
    if f < STOLPERN:
        x, _ = pfad(f, OPA)
        bild.rechteck(round(x) + 2, 6, 5, 4, (150, 90, 40))     # Kiste
        for d in range(3):
            bild.setze(round(x) + 3 + d, 5, KOPF)
        return
    bild.rechteck(26, 12, 5, 2, (150, 90, 40))
    for (x, y), t in zip(LIEGEN, HOLEN):
        if f < t:
            rakete(bild, x, y)
        elif f < t + 20:
            p = (f - t) / 20
            rakete(bild, round(x - (x - 24) * p), 9)
        else:
            rakete(bild, 20 + HOLEN.index(t) * 2, 13, quer=False)


bahn = [P(0, 70, **L), P(STOLPERN + 20, 52, **L)]
for (x, y), t in zip(LIEGEN, HOLEN):
    bahn += [P(t - 6, x + 6, **L), P(t, x + 5, **L), P(t + 20, 30, **R), P(t + 24, 32, **R)]
bilder = szene("strasse", [
    fig("opa", P(0, -4, **R), P(STOLPERN, 24, **R), P(STOLPERN + 1, 24, bewegung="wackeln", **R), P(STOLPERN + 12, 24, **R), P(240, 24, **R)),
    fig("hund", P(0, 70, **L), P(STOLPERN + 10, 70, **L), *bahn, P(240, 34, haltung="sitzt", **L))],
    [eff("ausruf", STOLPERN, 20, 24, 0), eff("herz", 232, 8, 28, 0)],
    ende=240, extra=extra)
