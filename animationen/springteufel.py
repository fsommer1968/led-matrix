"""Das Kind öffnet eine bunte Schachtel – boing, ein Springteufel schnellt heraus. Die Katze macht einen Satz und flüchtet, das Kind lacht."""
import math
from szene import L, P, R, eff, fig, szene

NAME = "springteufel"
TITEL = "Der Springteufel"
MODELL = "Opus 5.5"

AUF = 70


def extra(bild, f, leer):
    x = 28
    bild.rechteck(x, 9, 8, 5, (0, 110, 255))          # Schachtel
    bild.rechteck(x + 3, 9, 2, 5, (255, 210, 0))
    if f < AUF:
        bild.rechteck(x - 1, 8, 10, 1, (230, 30, 30))   # Deckel zu
        return
    bild.rechteck(x - 4, 5, 2, 4, (230, 30, 30))        # Deckel offen
    h = 5 + round(2 * math.sin((f - AUF) / 2.5) * max(0, 1 - (f - AUF) / 60))
    for k in range(h):                                  # Feder
        bild.setze(x + 3 + (k % 2), 8 - k, (200, 200, 210))
    top = 8 - h
    bild.rechteck(x + 2, top - 3, 4, 3, (255, 220, 190))   # Kopf
    bild.setze(x + 3, top - 2, (0, 0, 0))
    bild.setze(x + 4, top - 2, (0, 0, 0))
    bild.setze(x + 4, top - 1, (255, 0, 0))
    bild.rechteck(x + 2, top - 4, 4, 1, (170, 0, 255))
    bild.setze(x + 3, top - 5, (255, 210, 0))


bilder = szene("kammer", [
    fig("kind_pink", P(0, -6, **R), P(40, 20, **R), P(AUF - 2, 20, **R), P(AUF, 18, haltung="jubelt", **R), P(AUF + 12, 16, **R), P(AUF + 40, 18, haltung="jubelt", bewegung="wackeln", **R), P(240, 18, haltung="jubelt", **R)),
    fig("katze", P(0, 46, haltung="sitzt", **L), P(AUF + 2, 46, haltung="sitzt", **L), P(AUF + 4, 50, y=9, bogen=4, haltung="springt", **L), P(AUF + 14, 56, haltung="springt", **R), P(AUF + 34, 72, **R), P(170, 72, **L), P(186, 60, haltung="lauert", **L), P(240, 60, haltung="lauert", **L))],
    [eff("ausruf", AUF + 2, 16, 46, 0), eff("frage", 190, 30, 60, 0), eff("stern", AUF, 14, 34, 0)],
    ende=240, extra=extra)
