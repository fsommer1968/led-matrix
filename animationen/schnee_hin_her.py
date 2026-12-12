"""Zwei Nachbarn schippen Schnee und schieben den Haufen jeweils auf die Seite des anderen, hin und her. Am Ende baut ein Kind aus dem Haufen einen Schneemann, und beide müssen lachen."""
from basis import WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "schnee_hin_her"
TITEL = "Schnee hin, Schnee her"
MODELL = "Opus 5.5"

SCHUBSER = [(20, 34, 40), (52, 40, 26), (80, 26, 40), (108, 40, 24), (136, 24, 40)]
KIND = 170


def haufen(f):
    x = 30
    for t, a, b in SCHUBSER:
        if f >= t:
            x = round(zwischen(f, t, t + 14, a, b))
    return x


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 4, 12, 9, (130, 100, 90))
        b.rechteck(52, 4, 12, 9, (100, 110, 140))
        b.rechteck(3, 7, 4, 3, (255, 200, 90))
        b.rechteck(57, 7, 4, 3, (255, 200, 90))
        b.linie(32, 13, 32, 13, (90, 90, 100))


def extra(bild, f, leer):
    x = haufen(f)
    if f < KIND + 20:
        bild.rechteck(x - 3, 11, 7, 2, WEISS)
        bild.rechteck(x - 2, 10, 5, 1, WEISS)
    else:                                               # der Schneemann
        bild.kreis(x, 11, 2, WEISS)
        bild.kreis(x, 7, 1, WEISS)
        bild.setze(x + 1, 7, (255, 150, 0))
        bild.rechteck(x - 1, 5, 3, 1, (40, 40, 50))


def nachbar(name, seite, links):
    bahn = [P(0, 16 if links else 48, **(R if links else L))]
    for t, a, b in SCHUBSER:
        if (b > a) == links:
            bahn += [P(t - 6, a + (-6 if links else 6), **(R if links else L)), P(t + 14, b + (-6 if links else 6), **(R if links else L)), P(t + 26, 16 if links else 48, **(R if links else L))]
    bahn += [P(KIND + 24, 16 if links else 48, bewegung="wackeln", **(R if links else L)), P(KIND + 40, 16 if links else 48, haltung="jubelt" if name != "opa" else "steht"), P(240, 16 if links else 48, haltung="jubelt" if name != "opa" else "steht")]
    return fig(name, *bahn)


bilder = szene("strasse", [
    nachbar("wanderer", 0, True), nachbar("opa", 1, False),
    fig("kind_gelb", P(KIND - 20, 72, **L), P(KIND, 46, **L), P(KIND + 4, 46, bewegung="huepfen", **L), P(KIND + 20, 46, haltung="jubelt"), P(240, 46, haltung="jubelt"))],
    [eff("ausruf", 60, 14, 46, 0), eff("frage", 116, 24, 18, 0), eff("stern", KIND + 20, 20, 40, 2), eff("herz", KIND + 44, 30, 32, 0)],
    wetter="schnee", ende=240, hinten=hinten, extra=extra)
