"""Die vierte Kerze am Adventskranz wird angezündet, der Rauch steigt zur Decke – und der Rauchmelder schlägt Alarm. Opa wedelt mit dem Handtuch, bis Ruhe ist."""
from basis import WEISS
from szene import L, P, R, eff, fig, flamme, szene

NAME = "rauchmelder"
TITEL = "Der Rauchmelder"
MODELL = "Opus 5.5"

ZUENDEN, ALARM, RUHE = 30, 92, 186
KERZEN = [26, 31, 36, 41]
MELDER = 12


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(20, 11, 28, 1, (120, 72, 36))
        b.rechteck(22, 12, 1, 2, (120, 72, 36))
        b.rechteck(45, 12, 1, 2, (120, 72, 36))
        b.rechteck(23, 9, 22, 2, (0, 110, 40))
        for x in (24, 29, 34, 39, 44):
            b.setze(x, 9, (220, 20, 40))
        for x in KERZEN:
            b.rechteck(x, 6, 2, 3, (200, 20, 30))
        b.rechteck(MELDER - 2, 0, 6, 1, (225, 225, 230))


def extra(bild, f, leer):
    for i, x in enumerate(KERZEN):
        if i < 3 or f >= ZUENDEN + 4:
            flamme(bild, f, x, 6)
    if ZUENDEN - 6 <= f < ZUENDEN + 6:                  # das Streichholz
        bild.linie(46, 5, 43, 6, (200, 170, 120))
        bild.setze(43, 5, (255, 140, 0))
    alarm = ALARM <= f < RUHE
    bild.setze(MELDER + 1, 1, (255, 0, 0) if alarm and f % 6 < 3 else (60, 0, 0))
    if alarm and f % 8 < 5:                             # das Piepen
        for d in (3, 5):
            bild.setze(MELDER - d, 1, WEISS)
            bild.setze(MELDER + 1 + d, 1, WEISS)
            bild.setze(MELDER - d + 1, 2, WEISS)
            bild.setze(MELDER + d, 2, WEISS)
    if ALARM + 20 <= f < RUHE:                          # Opa wedelt
        w = (f // 3) % 4
        bild.rechteck(MELDER - 2 + [0, 2, 4, 2][w], 2, 3, 2, WEISS)
        bild.linie(MELDER + 1, 3, MELDER + 1, 5, (214, 173, 143))


bilder = szene("kammer", [
    fig("opa", P(0, -4, **R), P(ALARM + 6, -4, **R), P(ALARM + 20, MELDER, **R), P(RUHE, MELDER, bewegung="wackeln"), P(RUHE + 6, MELDER, **R), P(240, MELDER, **R)),
    fig("kind_pink", P(0, 54, **L), P(ZUENDEN - 8, 50, **L), P(ZUENDEN + 8, 50, haltung="jubelt", bewegung="huepfen"), P(ALARM, 50, **L), P(ALARM + 4, 50, haltung="steht", bewegung="wackeln", **L), P(RUHE, 50, **L), P(RUHE + 10, 50, haltung="jubelt"), P(240, 50, haltung="jubelt"))],
    [eff("rauch", 40, 60, 34, 4), eff("rauch", 60, 40, 24, 3), eff("rauch", 70, 30, 16, 2), eff("ausruf", ALARM + 2, 16, 50, 0), eff("ausruf", ALARM + 10, 14, 4, 0), eff("herz", RUHE + 10, 30, 12, 0), eff("stern", RUHE + 14, 22, 50, 0)],
    ende=240, hinten=hinten, extra=extra)
