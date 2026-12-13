"""Um Mitternacht läuft ein Paar Schlittschuh auf dem zugefrorenen See. Über ihnen blüht das Feuerwerk auf, und jede Blume spiegelt sich im Eis."""
from szene import P, R, L, eff, fig, szene, blume
from basis import mischen

NAME = "feuerwerk_eis"
TITEL = "Feuerwerk über dem See"
MODELL = "Opus 5.5"

RAKETEN = ((40, 14, 4, (255, 60, 60)), (70, 46, 3, (80, 200, 255)), (95, 26, 4, (255, 210, 0)), (125, 52, 4, (200, 90, 255)),
           (150, 12, 3, (80, 255, 120)), (175, 36, 4, (255, 120, 40)), (200, 22, 4, (255, 255, 255)), (205, 50, 3, (255, 60, 60)))


def extra(bild, f, leer):
    for t, x, y, farbe in RAKETEN:
        blume(bild, f, t, x, y, farbe)
        u = f - t
        if 0 <= u < 24:                                 # Spiegelung im Eis
            hell = 0.5 if u < 12 else 0.25
            for d in range(-min(4, 1 + u // 2), min(4, 1 + u // 2) + 1, 2):
                bild.setze(x + d, 14 + (u // 3 + d) % 2, mischen(leer.hole(x + d, 14), farbe, hell))


G = dict(bewegung="schweben")
bilder = szene("eis", [
    fig("laeufer", P(0, -6, **R, **G), P(60, 30, **R, **G), P(90, 50, **R, **G), P(120, 30, **L, **G), P(150, 20, **L, **G), P(180, 30, **R, **G), P(205, 30, haltung="jubelt", **R), P(240, 30, haltung="jubelt", **R)),
    fig("laeuferin", P(0, -12, **R, **G), P(60, 24, **R, **G), P(90, 44, **R, **G), P(120, 24, **L, **G), P(150, 14, **L, **G), P(180, 36, **L, **G), P(205, 36, haltung="jubelt", **L), P(240, 36, haltung="jubelt", **L))],
    [eff("herz", 210, 25, 33, 2)],
    ende=240, extra=extra)
