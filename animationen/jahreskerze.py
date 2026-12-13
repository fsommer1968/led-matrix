"""Kurz vor Mitternacht pustet die Familie die Kerze des alten Jahres aus. Mit dem letzten Glockenschlag zündet das Kind eine neue Kerze an – für das neue Jahr."""
from szene import P, R, L, eff, fig, flamme, szene

NAME = "jahreskerze"
TITEL = "Die Kerze fürs neue Jahr"
MODELL = "Opus 5.5"

AUS, AN = 80, 140


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(20, 10, 24, 1, (150, 90, 40))
        b.rechteck(22, 11, 1, 3, (110, 60, 25))
        b.rechteck(41, 11, 1, 3, (110, 60, 25))
        b.rechteck(27, 6, 2, 4, (200, 200, 220))        # alte Kerze, heruntergebrannt
        b.rechteck(35, 4, 2, 6, (230, 60, 60))          # neue Kerze


def extra(bild, f, leer):
    if f < AUS:
        flamme(bild, f, 27, 4)
    elif f < AUS + 20:
        u = f - AUS
        bild.setze(27 + u // 5, 4 - u // 4, (150, 150, 160))
    if f >= AN:
        flamme(bild, f, 35, 2)
    if AN - 20 <= f < AN:
        bild.rechteck(37, 5, 3, 1, (220, 200, 160))     # Streichholz
        if f % 4 < 2:
            bild.setze(37, 4, (255, 200, 60))


bilder = szene("stube", [
    fig("mama", P(0, 14, **R), P(AUS - 10, 22, **R), P(240, 22, **R)),
    fig("kind_gelb", P(0, 70, **L), P(AN - 25, 41, **L), P(AN + 10, 41, haltung="jubelt", **L), P(240, 41, haltung="jubelt", **L))],
    [eff("note", AUS - 30, 25, 32, 0), eff("stern", AN, 10, 35, 2), eff("herz", AN + 30, 30, 30, 2)],
    ende=240, hinten=hinten, extra=extra)
