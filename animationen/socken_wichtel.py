"""Ein Wichtel schleicht an die Wäscheleine und nimmt von jedem Paar genau eine Socke mit. Später trägt er sie als Mütze."""
from basis import WEISS
from szene import L, P, R, eff, fig, szene

NAME = "socken_wichtel"
TITEL = "Der Sockenwichtel"
MODELL = "Opus 5.5"

PAARE = [(10, (220, 20, 40)), (22, (0, 160, 60)), (34, (40, 90, 255)), (46, (255, 200, 0))]
GRIFF = [56, 82, 108, 134]                              # wann er von rechts nach links je eine Socke holt
SOCKE = ["ss.", "ss.", "sw.", "sss"]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.linie(4, 3, 59, 3, (170, 170, 185))
        b.rechteck(3, 2, 1, 12, (110, 70, 34))
        b.rechteck(60, 2, 1, 12, (110, 70, 34))


def extra(bild, f, leer):
    weg = sum(1 for t in GRIFF if f >= t + 6)
    for i, (x, farbe) in enumerate(reversed(PAARE)):    # die Socken an der Leine
        x = PAARE[3 - i][0]
        for k, sx in enumerate((x, x + 5)):
            if k == 1 and i < weg and f < 238:
                continue
            bild.figur(sx, 4, SOCKE, {"s": farbe, "w": WEISS})
            bild.setze(sx, 3, (200, 160, 90))
    for k in range(weg):                                # der Stapel über dem Kopf
        if f < 160:
            wx = WICHTEL_X(f)
            bild.rechteck(wx - 1, 5 - k, 3, 1, PAARE[3 - k][1])
    if f >= 206:                                        # die Socke als Mütze
        bild.figur(4, 3, [".s.", "ss.", "sss", "www"], {"s": PAARE[2][1], "w": WEISS})


BAHN = [P(26, 72, **L), P(50, 51, **L)]
for t, (x, _farbe) in zip(GRIFF, reversed(PAARE)):
    BAHN += [P(t - 8, x + 6, **L), P(t, x + 6, bogen=3, **L), P(t + 8, x + 6, **L)]
BAHN += [P(160, -8, **L)]


def WICHTEL_X(f):
    for a, b in zip(BAHN, BAHN[1:]):
        if a["t"] <= f <= b["t"]:
            return round(a["x"] + (b["x"] - a["x"]) * (f - a["t"]) / (b["t"] - a["t"]))
    return -10


bilder = szene("kammer", [
    fig("wichtel", *BAHN),
    fig("wichtel", P(200, -6, **R), P(206, 5, **R), P(240, 5, haltung="jubelt")),
    fig("mama", P(164, 70, **L), P(190, 40, **L), P(196, 40, bewegung="wackeln", **L), P(230, 40, **L), P(246, 70, **R))],
    [eff("frage", 196, 30, 40, 0), eff("stern", 214, 18, 6, 0), eff("herz", 224, 20, 6, 0)], ende=246, hinten=hinten, extra=extra)
