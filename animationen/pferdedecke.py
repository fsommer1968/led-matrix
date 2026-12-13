"""Der Stallbursche legt dem Pferd seine warme Winterdecke auf. Das Pferd schüttelt sich kräftig, und der ganze Schnee aus seiner Mähne fliegt dem Burschen ins Gesicht."""
from szene import P, R, L, eff, fig, szene

NAME = "pferdedecke"
TITEL = "Die Winterdecke"
MODELL = "Opus 5.5"

DECKE, SCHUETTELN = 80, 120


def extra(bild, f, leer):
    if f >= DECKE:
        bild.rechteck(24, 6, 12, 3, (40, 80, 190))      # Decke
        bild.rechteck(24, 8, 12, 1, (220, 30, 30))
    else:
        bild.rechteck(24, 5, 10, 1, (240, 245, 255))    # Schnee auf dem Rücken
    u = f - SCHUETTELN
    if 0 <= u < 16:
        for k in range(8):
            bild.setze(36 + u // 2 + k % 3, 3 + (k * 3 + u) % 6, (240, 245, 255))


bilder = szene("stall", [
    fig("pferd", P(0, 30, **R), P(SCHUETTELN, 30, **R), P(SCHUETTELN + 1, 30, bewegung="wackeln", **R), P(SCHUETTELN + 16, 30, **R), P(240, 30, **R)),
    fig("wanderer", P(20, 70, **L), P(DECKE - 15, 44, **L), P(SCHUETTELN + 4, 44, **L), P(SCHUETTELN + 6, 44, haltung="beugt", **L), P(SCHUETTELN + 40, 44, haltung="beugt", **L), P(SCHUETTELN + 45, 44, **L), P(240, 44, **L))],
    [eff("ausruf", SCHUETTELN + 8, 20, 44, 0), eff("frage", SCHUETTELN + 50, 30, 44, 0), eff("herz", 205, 30, 34, 0)],
    ende=240, extra=extra)
