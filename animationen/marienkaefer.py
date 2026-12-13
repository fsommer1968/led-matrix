"""In der Silvesternacht schwirrt ein kleiner Glücks-Marienkäfer durch die Stube. Nach ein paar Runden landet er genau auf der Nase des Hundes, der vor Staunen schielt."""
from szene import P, R, L, eff, fig, szene
from _pfad import pfad

NAME = "marienkaefer"
TITEL = "Der Glückskäfer"
MODELL = "Opus 5.5"

LANDET = 150
ROT, SCHWARZ = (230, 20, 30), (20, 20, 20)
FLUG = [(0, -3, 4), (30, 14, 2), (55, 26, 7), (80, 18, 3), (105, 34, 1), (125, 42, 5), (LANDET, 40, 8)]


def extra(bild, f, leer):
    x, y = pfad(min(f, LANDET), FLUG)
    x, y = round(x), round(y)
    bild.rechteck(x, y, 3, 2, ROT)
    bild.setze(x + 1, y, SCHWARZ)
    bild.setze(x - 1, y, SCHWARZ)
    if f < LANDET and f % 4 < 2:
        bild.setze(x, y - 1, (220, 220, 240))
        bild.setze(x + 2, y - 1, (220, 220, 240))


bilder = szene("stube", [
    fig("hund", P(0, 44, haltung="sitzt", **L), P(LANDET, 44, haltung="sitzt", **L), P(LANDET + 2, 44, haltung="sitzt", bewegung="wackeln", **L), P(LANDET + 20, 44, haltung="sitzt", **L), P(240, 44, haltung="sitzt", **L)),
    fig("kind_pink", P(0, 22, **R), P(LANDET + 20, 22, **R), P(LANDET + 25, 22, haltung="jubelt", **R), P(240, 22, haltung="jubelt", **R))],
    [eff("frage", 60, 25, 44, 0), eff("ausruf", LANDET + 2, 15, 44, 0), eff("herz", LANDET + 40, 40, 32, 2)],
    ende=240, extra=extra)
