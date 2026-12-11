"""Der Weihnachtsschlitten verliert am Himmel ein Paket. Ein Engel fängt es auf und fliegt hinterher."""
from basis import GELB, WEISS
from szene import L, P, R, eff, fig, szene

NAME = "szene_paket_verloren"
TITEL = "Das verlorene Paket"
MODELL = "Opus 5.5"


def extra(bild, f, leer):
    if 94 <= f < 150:                           # Glitzerspur des Engels
        x = 30 + max(0, f - 116) * 1.2
        for k in range(5):
            if (f // 2 + k) % 3:
                bild.setze(x - 5 - k * 2, 10 + (k * 5 + f // 3) % 4, (GELB, WEISS)[k % 2])


bilder = szene("himmel", [
    fig("rentier", P(2, -2, y=10, bewegung="schweben", **R), P(56, 84, y=8)),
    fig("weihnachtsschlitten", P(2, -18, y=10, bewegung="schweben", **R), P(58, 72, y=8)),
    fig("paket", P(34, 30, y=8), P(56, 30, y=13), P(76, 30, y=21), P(92, 30, y=14), P(112, 30, y=7), P(120, 30, y=7), P(156, 72, y=6)),
    fig("engel", P(34, -6, y=9), P(60, 18, y=12), P(78, 30, y=24), P(92, 30, y=20, haltung="singt"), P(112, 30, y=13, haltung="singt"), P(120, 30, y=13, haltung="geht", **R), P(156, 72, y=12)),
    fig("rentier", P(168, 70, y=10, bewegung="schweben", **L), P(234, -22, y=9)),
    fig("weihnachtsschlitten", P(168, 88, y=10, bewegung="schweben", **L), P(234, -6, y=9)),
    fig("engel", P(182, 76, y=9, haltung="singt", bewegung="schweben"), P(252, -6, y=9))],
    [eff("ausruf", 40, 22, 38, 1), eff("herz", 206, 30, 44, 4)], extra=extra)
