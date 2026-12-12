"""Der Schneemann kommt in die warme Stube und stellt sich an den Kamin. Sofort tropft er, erschrickt und eilt zurück in die Kälte – zurück bleibt eine Pfütze, über die die Katze zum warmen Platz springt."""
from szene import L, P, R, eff, fig, szene

NAME = "schneemann_besuch"
TITEL = "Zu Besuch am Kamin"
MODELL = "Opus 5.5"

WARM, FLUCHT = 60, 120


def extra(bild, f, leer):
    if f >= WARM + 10:                                  # Pfütze wächst, bis er flieht
        w = min(12, 2 + (min(f, FLUCHT) - WARM - 10) // 5)
        bild.rechteck(40 - w // 2, 13, w, 1, (90, 160, 255))
    if WARM + 10 <= f < FLUCHT + 6:
        for k, x in enumerate((36, 39, 42)):
            u = (f + k * 7) % 21
            bild.setze(x, 6 + u // 3, (120, 190, 255))


bilder = szene("stube", [
    fig("schneemann", P(0, -6, **R), P(WARM, 40, **R), P(FLUCHT - 10, 40, **R), P(FLUCHT, 40, bewegung="wackeln", **L), P(FLUCHT + 6, 38, **L), P(FLUCHT + 40, -8, **L)),
    fig("katze", P(FLUCHT + 30, -8, **R), P(FLUCHT + 62, 30, **R), P(FLUCHT + 64, 30, haltung="lauert", **R), P(FLUCHT + 80, 30, haltung="springt", bogen=6, **R), P(FLUCHT + 92, 50, **R), P(FLUCHT + 100, 50, haltung="sitzt", **L), P(240, 50, haltung="sitzt", **L))],
    [eff("frage", WARM + 20, 20, 40, 0), eff("ausruf", FLUCHT - 4, 18, 40, 0), eff("frage", FLUCHT + 64, 16, 30, 0), eff("herz", FLUCHT + 106, 40, 50, 2)],
    ende=240, extra=extra)
