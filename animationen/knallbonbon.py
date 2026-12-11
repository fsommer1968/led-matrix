"""Zwei Kinder ziehen mit aller Kraft am Knallbonbon. Es knallt, beide purzeln um – und der Hund hat die Krone auf."""
import math

from basis import GELB, ROT, WEISS
from szene import L, P, R, eff, fig, gestalt, szene, zwischen

NAME = "knallbonbon"
TITEL = "Das Knallbonbon"
MODELL = "Opus 5.5"

KNALL = 112
KRONE = ["y...y...y", "yy.yyy.yy", "yyryybyyy", "yyyyyyyyy"]
KF = {"y": GELB, "r": ROT, "b": (0, 120, 255)}


def extra(bild, f, leer):
    if f < KNALL:                               # das Bonbon wird hin und her gezerrt
        zieht = f >= 50
        x = 32 + (round(2 * math.sin(f / 4)) if zieht else 0)
        lang = round(zwischen(f, 50, KNALL, 0, 2))
        bild.rechteck(x - 4 - lang // 2, 8, 9 + lang, 3, ROT)
        for k in range(-3, 5, 3):
            bild.rechteck(x + k, 8, 1, 3, GELB)
        for s in (-1, 1):
            for k, h in ((5, 1), (6, 2), (7, 3)):
                for dy in range(-h + 1, h):
                    bild.setze(x + s * (k + lang // 2), 9 + dy * (1 if abs(dy) < 2 else 1), (255, 190, 0) if k % 2 else ROT)
    u = f - KNALL
    if 0 <= u < 6:
        r = 4 + u * 2
        for k in range(24):
            w = k * math.pi / 12
            for s in range(0, r if k % 2 else r + 4):
                bild.setze(32 + s * math.cos(w), 8 + s * math.sin(w) * 0.8, WEISS if s < r // 2 else GELB)
    if 0 <= u < 60:
        for name, x, links in (("kind_rot", 8, False), ("kind_pink", 48, True)):
            if u < 46:
                z, farben = gestalt(name, liegend=True)
                flug = round(5 * max(0, 1 - u / 8))
                bild.figur(x, 14 - len(z) - flug, z, farben, spiegeln=links)
    if u >= 6:                                  # die Krone fliegt hoch und landet auf dem Hund
        y = 6 - 10 * math.sin(math.pi * min(1, (u - 6) / 26)) if u < 32 else 6
        bild.figur(28, round(y) - 3 - (0 if u >= 32 else 0), KRONE, KF)


bilder = szene("kammer", [
    fig("welpe", P(KNALL + 4, 72, bewegung="huepfen", **L), P(KNALL + 28, 32, haltung="sitzt", **R), P(KNALL + 84, 32, haltung="hechelt", **R), P(254, 32)),
    fig("kind_rot", P(4, -6, **R), P(40, 21, **R), P(50, 20, bewegung="wackeln", **R), P(KNALL, 20)),
    fig("kind_pink", P(4, 70, **L), P(40, 44, **L), P(50, 45, bewegung="wackeln", **L), P(KNALL, 45)),
    fig("kind_rot", P(KNALL + 46, 12, **R), P(KNALL + 78, 14, haltung="jubelt", bewegung="huepfen", **R), P(254, 14)),
    fig("kind_pink", P(KNALL + 46, 52, **L), P(KNALL + 78, 50, haltung="jubelt", bewegung="huepfen", **L), P(254, 50))],
    [eff("konfetti", KNALL + 4, 90, 12, 0), eff("konfetti", KNALL + 4, 90, 52, 0), eff("frage", KNALL + 52, 22, 12, 1), eff("ausruf", KNALL + 60, 16, 52, 1)], extra=extra)
