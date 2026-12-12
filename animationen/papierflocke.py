"""Ein Blatt Papier wird gefaltet, noch einmal gefaltet und mit der Schere eingeschnitten. Dann wird es aufgeklappt – und eine große Schneeflocke hängt im Fenster."""
from basis import WEISS
from szene import P, R, eff, fig, szene, zwischen

NAME = "papierflocke"
TITEL = "Die Papierschneeflocke"
MODELL = "Opus 5.5"

FALT1, FALT2, SCHNEID, AUF = 30, 60, 90, 140
FLOCKE = set()
for d in range(6):
    for dx, dy in ((1, 0), (0, 1), (1, 1), (1, -1)):
        for s in (1, -1):
            FLOCKE.add((s * dx * d, s * dy * d))
for a, b in ((2, 1), (1, 2), (4, 1), (1, 4), (3, 4), (4, 3)):
    for sx in (1, -1):
        for sy in (1, -1):
            FLOCKE.add((sx * a, sy * b))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(30, 0, 28, 13, (110, 72, 40))
        b.rechteck(31, 1, 26, 11, (4, 6, 30))
        b.rechteck(4, 10, 22, 1, (120, 72, 36))
        b.rechteck(5, 11, 1, 3, (120, 72, 36))
        b.rechteck(24, 11, 1, 3, (120, 72, 36))


def extra(bild, f, leer):
    if f < AUF:
        if f < FALT1:
            bild.rechteck(10, 2, 8, 8, WEISS)
        elif f < FALT2:
            for k in range(8):
                bild.rechteck(10, 2 + k, 8 - k, 1, WEISS)
        else:
            for k in range(5):
                bild.rechteck(12, 4 + k, 5 - k, 1, WEISS)
            if f >= SCHNEID:
                for x, y in ((14, 5), (13, 7), (15, 4)):
                    bild.setze(x, y, (4, 6, 30))
        if SCHNEID - 10 <= f < SCHNEID + 30:           # die Schere
            x = 18 - (f // 4) % 2
            bild.setze(x, 5, (170, 170, 185))
            bild.setze(x + 1, 6, (170, 170, 185))
            bild.setze(x, 7, (170, 170, 185))
            bild.rechteck(x + 2, 5, 1, 3, (220, 30, 40))
    else:
        p = zwischen(f, AUF, AUF + 16, 0, 1)
        for dx, dy in FLOCKE:
            bild.setze(round(14 + (44 - 14) * p + dx * (0.4 + 0.6 * p)), round(6 + dy * (0.4 + 0.6 * p)), WEISS)


bilder = szene("kammer", [
    fig("kind_gelb", P(0, -6, **R), P(20, 22, **R), P(AUF, 22, **R), P(AUF + 20, 24, haltung="jubelt", bewegung="huepfen"), P(240, 24, haltung="jubelt"))],
    [eff("frage", SCHNEID + 30, 20, 22, 0), eff("stern", AUF + 16, 24, 50, 0), eff("herz", AUF + 30, 30, 24, 0)],
    ende=240, hinten=hinten, extra=extra)
