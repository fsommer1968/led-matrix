"""Der Saugroboter fährt unter den Christbaum und verheddert sich im Lametta. Unbeirrt zieht er den ganzen Baum quer durchs Zimmer bis an seine Ladestation."""
from basis import BUNT, WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "saugroboter"
TITEL = "Der Saugroboter und der Christbaum"
MODELL = "Opus 5.5"

HAKEN, ZIEHT, PARKT = 92, 106, 196
ROBO = [(0, 7), (36, 31), (44, 31), (52, 24), (84, 44), (HAKEN + 10, 44), (ZIEHT, 44), (PARKT, 10), (250, 10)]
KUGELN = [(130, 52, 0), (150, 46, 3), (172, 38, 6)]


def weg(f, punkte):
    for (t0, x0), (t1, x1) in zip(punkte, punkte[1:]):
        if t0 <= f <= t1:
            return x0 + (x1 - x0) * (f - t0) / (t1 - t0)
    return punkte[-1][1]


def baum_x(f):
    return 50 if f < ZIEHT + 4 else max(20, round(weg(f, ROBO)) + 10)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(2, 8, 5, 5, (70, 70, 85))              # die Ladestation
        b.rechteck(3, 9, 3, 1, (60, 200, 255))


def extra(bild, f, leer):
    rx = round(weg(f, ROBO))
    bx = baum_x(f)
    for t, x, k in KUGELN:                              # verlorene Kugeln
        if f >= t:
            bild.setze(x, 13, BUNT[k])
            bild.setze(x + 1, 13, BUNT[k])
    if f >= HAKEN:                                      # die Lametta-Schnur
        bild.linie(rx + 3, 12, bx - 2, 11, (210, 210, 230))
        for x in range(rx + 4, bx - 2, 3):
            bild.setze(x, 12 - (x + f // 2) % 2, (240, 240, 255))
    bild.rechteck(rx - 3, 12, 7, 1, (110, 110, 130))       # der Roboter
    bild.rechteck(rx - 2, 11, 5, 1, (170, 170, 190))
    bild.setze(rx, 11, (60, 255, 60) if f < HAKEN or f >= PARKT or f // 4 % 2 else (255, 60, 60))
    if 52 <= f < 58:                                    # er stößt an
        bild.setze(rx - 4, 11, WEISS)
        bild.setze(rx - 4, 13, WEISS)


bilder = szene("kammer", [
    fig("tannenbaum", P(0, 50), P(ZIEHT + 4, 50), P(PARKT, 20), P(250, 20)),
    fig("katze", P(120, 74, **L), P(146, 58, **L), P(150, 58, haltung="sitzt", **L), P(204, 58, haltung="sitzt", **L), P(210, 58, **L), P(240, 74, **R))],
    [eff("ausruf", HAKEN + 2, 16, 44, 4), eff("frage", 160, 26, 58, 0), eff("stern", PARKT + 2, 18, 9, 4), eff("herz", PARKT + 20, 22, 4, 3)], ende=250, hinten=hinten, extra=extra)
