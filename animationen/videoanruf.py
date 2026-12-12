"""Die Familie ruft Oma per Video an. Oma sieht erst nur die Zimmerdecke, dann Opas Nasenlöcher, dann den Fußboden – bis das Kind das Tablet richtig hält."""
from basis import WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "videoanruf"
TITEL = "Videoanruf mit Oma"
MODELL = "Opus 5.5"

DECKE, NASE, BODEN, RICHTIG = 24, 84, 138, 170
HAUT = (214, 173, 143)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(38, 0, 26, 13, (60, 60, 70))         # Omas Bildschirm
        b.rechteck(39, 1, 24, 11, (10, 10, 20))


def bildschirm(bild, f):
    if DECKE <= f < NASE:                               # die Zimmerdecke mit Lampe
        bild.rechteck(39, 1, 24, 11, (200, 190, 170))
        bild.rechteck(49, 1, 1, 3, (90, 90, 90))
        bild.rechteck(47, 4, 5, 2, (255, 220, 120))
    elif NASE <= f < BODEN:                             # Opas Nase ganz nah
        bild.rechteck(39, 1, 24, 11, HAUT)
        bild.rechteck(44, 6, 4, 3, (90, 50, 40))
        bild.rechteck(53, 6, 4, 3, (90, 50, 40))
        bild.rechteck(39, 1, 24, 2, (230, 230, 240))
    elif BODEN <= f < RICHTIG:                          # der Fußboden
        bild.rechteck(39, 1, 24, 11, (120, 72, 36))
        for y in (3, 6, 9):
            bild.linie(39, y, 62, y, (90, 52, 24))
    elif f >= RICHTIG:                                  # die ganze Familie
        bild.rechteck(39, 1, 24, 11, (40, 30, 50))
        for x, muetze in ((42, (220, 30, 40)), (49, (230, 230, 240)), (56, (0, 150, 70))):
            bild.rechteck(x, 3, 4, 1, muetze)
            bild.rechteck(x, 4, 4, 4, HAUT)
            bild.setze(x + 1, 5, (0, 0, 0))
            bild.setze(x + 2, 5, (0, 0, 0))
            bild.rechteck(x + 1, 7, 2, 1, (200, 60, 60))
            bild.rechteck(x - 1, 8, 6, 3, muetze)
    if f >= 10:                                         # Oma im kleinen Fenster
        bild.rechteck(57, 7, 6, 5, (60, 50, 80))
        bild.rechteck(58, 7, 4, 1, WEISS)
        bild.rechteck(58, 8, 4, 3, HAUT)
        bild.setze(58, 9, (0, 0, 0))
        bild.setze(61, 9, (0, 0, 0))


def extra(bild, f, leer):
    bildschirm(bild, f)
    if f < NASE:                                        # Tablet flach nach oben
        bild.rechteck(18, 4, 6, 1, (40, 40, 50))
    elif f < BODEN:                                     # Opa ganz nah dran
        bild.rechteck(26, 4, 2, 4, (40, 40, 50))
    elif f < RICHTIG:                                   # Tablet liegt am Boden
        y = round(zwischen(f, BODEN, BODEN + 6, 6, 12))
        bild.rechteck(20, y, 6, 1, (40, 40, 50))
    else:                                               # das Kind hält es richtig
        bild.rechteck(19, 3, 2, 5, (40, 40, 50))
        bild.setze(18, 5, (120, 180, 255))


bilder = szene("kammer", [
    fig("mama", P(0, 9, **R), P(BODEN, 9, **R), P(BODEN + 4, 9, bewegung="wackeln", **R), P(BODEN + 20, 9, **R), P(RICHTIG + 10, 9, haltung="steht", **R), P(240, 9, **R)),
    fig("opa", P(0, 30, **L), P(NASE - 6, 30, **L), P(NASE, 28, **L), P(BODEN, 28, **L), P(BODEN + 10, 30, **L), P(RICHTIG + 10, 30, bewegung="wackeln", **L), P(RICHTIG + 20, 30, **L), P(240, 30, **L)),
    fig("kind_rot", P(RICHTIG - 30, -6, **R), P(RICHTIG - 6, 16, **R), P(RICHTIG + 4, 16, haltung="jubelt", bewegung="huepfen"), P(RICHTIG + 40, 16, haltung="winkt"), P(240, 16, haltung="winkt"))],
    [eff("frage", DECKE + 20, 30, 55, 0), eff("frage", NASE + 18, 30, 55, 0), eff("ausruf", BODEN, 14, 22, 0), eff("frage", BODEN + 14, 20, 55, 0), eff("herz", RICHTIG + 14, 30, 59, 0), eff("herz", RICHTIG + 30, 30, 28, 0)],
    ende=240, hinten=hinten, extra=extra)
