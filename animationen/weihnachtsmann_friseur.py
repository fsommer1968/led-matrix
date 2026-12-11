"""Beim Friseur kommt der lange Bart des Weihnachtsmanns ab. Doch ein kräftiges Niesen, und er ist wieder da."""
import math

from basis import ROT, WEISS
from szene import P, R, eff, fig, szene, zwischen

NAME = "weihnachtsmann_friseur"
TITEL = "Beim Friseur"
MODELL = "Opus 5.5"

HAUT, ROSA = (224, 165, 125), (255, 110, 90)
SCHNITTE = (60, 80, 100, 120)
NIES = 200


def bart_unten(f):
    if f >= NIES:
        return 13
    return 13 - 1 * sum(f >= t for t in SCHNITTE) - (2 if f >= SCHNITTE[-1] else 0)


def extra(bild, f, leer):
    hoch = 1 if NIES - 10 <= f < NIES else 0
    tief = 1 if NIES <= f < NIES + 8 else 0
    dy = tief - hoch
    cx = 34
    bild.rechteck(cx - 10, 11, 21, 3, (0, 150, 190))  # Umhang
    bild.rechteck(cx - 8, 10, 17, 1, (0, 150, 190))
    bild.rechteck(cx - 5, 4 + dy, 11, 5, HAUT)        # Gesicht
    bild.rechteck(cx - 6, 2 + dy, 13, 2, WEISS)       # Mützenrand
    bild.rechteck(cx - 4, 0 + dy, 10, 2, ROT)
    bild.rechteck(cx + 6, 1 + dy, 2, 2, ROT)
    bild.rechteck(cx + 7, 3 + dy, 2, 2, WEISS)
    zu = NIES - 10 <= f < NIES + 6 or f % 60 < 4
    for x in (cx - 3, cx + 3):
        bild.setze(x, 5 + dy, (0, 0, 0) if not zu else (150, 90, 70))
    bild.rechteck(cx - 1, 6 + dy, 3, 1, ROSA)
    unten = bart_unten(f)
    if unten >= 9:                              # Bart
        for y in range(7, unten + 1):
            halb = 6 if y <= unten - 2 else 5 if y == unten - 1 else 3
            for x in range(cx - halb, cx + halb + 1):
                if y + dy < 16 and not (y == 7 and abs(x - cx) < 2):
                    bild.setze(x, y + dy, (200, 205, 220) if (x + y * 2) % 5 == 0 else WEISS)
    else:                                       # nur der Schnauzer bleibt
        bild.rechteck(cx - 3, 7 + dy, 7, 1, WEISS)
    if f < NIES:
        bild.rechteck(cx, 8 + dy if unten > 8 else 8 + dy, 1, 1, (190, 30, 30))
    for n, t in enumerate(SCHNITTE):            # Locken fallen
        u = f - t
        if 0 <= u < 50:
            for k in range(5):
                x = cx - 8 + k * 4 + 1.2 * math.sin(u / 4 + k)
                y = min(13, 10 - n + u * (0.35 + k % 3 * 0.1))
                bild.rechteck(round(x), round(y), 2, 1, WEISS)
    u = f - NIES
    if 0 <= u < 14:
        for k in range(16):
            w = k * math.pi / 8
            bild.setze(cx + math.cos(w) * (7 + u), 8 + math.sin(w) * (4 + u * 0.6), WEISS)
    if 40 <= f < 134:                           # die Schere
        auf = any(0 <= f - t + 8 < 8 for t in SCHNITTE) or f // 4 % 2
        sx, sy = 25, 9
        if auf:
            bild.linie(sx - 4, sy - 2, sx + 1, sy + 1, (190, 200, 230))
            bild.linie(sx - 4, sy + 2, sx + 1, sy - 1, (190, 200, 230))
        else:
            bild.linie(sx - 4, sy, sx + 2, sy, (220, 225, 245))
    if 140 <= f < NIES - 4:                     # der Spiegel
        bild.rechteck(47, 4, 5, 6, (235, 190, 60))
        bild.rechteck(48, 5, 3, 4, (120, 180, 230))
        bild.setze(48, 5, WEISS)
        bild.rechteck(49, 10, 1, 3, (235, 190, 60))


bilder = szene("kammer", [
    fig("wichtel", P(6, -6, **R), P(38, 17, **R), P(134, 17, bewegung="wackeln", **R), P(144, 17, bewegung="huepfen", **R), P(170, 17, **R), P(NIES, 17, **R), P(NIES + 10, 10, bogen=4, **R), P(224, 10, bewegung="huepfen", **R), P(250, 10)),
    fig("wichtelmann", P(136, 72), P(146, 56), P(NIES, 56), P(NIES + 10, 60, bogen=3), P(250, 60))],
    [eff("frage", 150, 24, 43, 0), eff("ausruf", 174, 16, 43, 0), eff("ausruf", NIES + 2, 16, 10, 0), eff("herz", 222, 24, 48, 2)], ende=250, extra=extra)
