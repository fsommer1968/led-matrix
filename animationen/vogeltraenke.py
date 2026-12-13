"""Ein Spatz will an der Vogeltränke baden, doch das Wasser ist gefroren. Er hüpft hinein und schlittert quer über das Eis – die anderen Spatzen schauen verdutzt zu."""
from szene import P, R, L, eff, fig, szene
from _winterbild import winterhimmel

NAME = "vogeltraenke"
TITEL = "Die gefrorene Vogeltränke"
MODELL = "Opus 5.5"

HOPS = 70


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)
        b.rechteck(31, 9, 2, 4, (150, 150, 160))        # Säule
        b.rechteck(22, 7, 20, 2, (150, 150, 160))       # Schale
        b.rechteck(23, 6, 18, 1, (190, 225, 250))       # Eis


bilder = szene("kammer", [
    fig("spatz", P(0, -4, **R), P(HOPS - 10, 20, **R), P(HOPS, 24, y=6, bogen=3, **R), P(HOPS + 8, 24, y=6, **R), P(HOPS + 30, 40, y=6, bewegung="wackeln", **R), P(HOPS + 40, 40, y=6, **R), P(HOPS + 60, 30, y=6, bewegung="wackeln", **L), P(HOPS + 75, 30, y=6, **L), P(240, 30, y=6, haltung="kugel", **L)),
    fig("spatz", P(20, 70, **L), P(60, 46, **L), P(240, 46, **L)),
    fig("spatz", P(30, 72, **L), P(70, 59, **L), P(240, 59, **L))],
    [eff("ausruf", HOPS + 8, 15, 24, 2), eff("frage", HOPS + 40, 30, 50, 3), eff("frage", HOPS + 80, 30, 30, 1)],
    ende=240, hinten=hinten)
