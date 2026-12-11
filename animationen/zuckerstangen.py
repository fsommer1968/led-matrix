"""Die Maschine dreht rote und weiße Stränge zu Zuckerstangen. Zwei davon stellt der Wichtel zu einem Herz zusammen."""
from basis import GELB, ROT, WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "zuckerstangen"
TITEL = "Die Zuckerstangen"
MODELL = "Opus 5.5"

STANGEN = [26, 84]
HERZ = 184


def stange(bild, x, y, hoch, haken, f=0):
    """Eine stehende Zuckerstange, der Haken nach links (−1) oder rechts (1)."""
    for k in range(hoch):
        farbe = ROT if (k + f) // 2 % 2 else WEISS
        bild.rechteck(x, y - k, 2, 1, farbe)
    if haken:
        oben = y - hoch
        for n, (dx, dy) in enumerate(((0, 0), (1, -1), (2, -1), (3, -1), (4, 0), (4, 1), (4, 2))):
            farbe = ROT if n // 2 % 2 == 0 else WEISS
            bx = x + dx if haken > 0 else x + 1 - dx
            bild.rechteck(bx, oben + dy, 2 if 0 < dx < 4 else 1, 1, farbe)
            if dx == 0:
                bild.rechteck(x, oben, 2, 1, farbe)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 12, 64, 1, (90, 92, 115))  # Band
        b.rechteck(0, 13, 64, 1, (50, 52, 70))
    if f < HERZ:
        for x in range(-4, 64, 6):
            bild.setze(x + f // 3 % 6, 12, (150, 155, 180))


def extra(bild, f, leer):
    for n, t in enumerate(STANGEN):
        u = f - t
        if u < 0:
            continue
        x = 2 + u * 0.5
        if f >= HERZ:
            continue
        ziel = 56 - n * 10
        x = min(x, ziel)
        if x < 22:                              # zwei Stränge auf dem Band
            bild.rechteck(round(x) - 6, 10, 10, 1, ROT)
            bild.rechteck(round(x) - 6, 11, 10, 1, WEISS)
        elif x >= 30:
            stange(bild, round(x), 11, 7, 1)
    for b in (bild, leer):                      # die Maschine
        b.rechteck(16, 3, 14, 9, (0, 110, 120))
        b.rechteck(16, 3, 14, 1, (0, 175, 185))
        b.rechteck(20, 0, 3, 3, (80, 84, 105))
    an = any(0 <= f - t < 60 for t in STANGEN)
    bild.rechteck(19, 6, 8, 4, (10, 20, 40))
    for k in range(8):
        for y in range(4):
            if (k + y + (f // 3 if an else 0)) % 4 < 2:
                bild.setze(19 + k, 6 + y, ROT)
            else:
                bild.setze(19 + k, 6 + y, WEISS)
    bild.setze(28, 4, GELB if f // 6 % 2 and an else (110, 80, 0))
    if f >= HERZ:                               # das Herz aus zwei Stangen
        p = min(1, (f - HERZ) / 14)
        hopp = f // 8 % 2 if f > HERZ + 24 else 0
        for s in (-1, 1):
            for n, (dx, y) in enumerate(((0, 11), (1, 10), (2, 9), (3, 8), (4, 7), (5, 6), (5, 5), (5, 4), (4, 3), (3, 2), (2, 2), (1, 3), (0, 4))):
                if n / 13 <= p:
                    farbe = ROT if n // 2 % 2 == 0 else WEISS
                    bild.rechteck(50 + s * dx, y - hopp, 2, 1, farbe)


bilder = szene("kammer", [
    fig("wichtel", P(150, 70, y=13, **L), P(176, 37, y=13, **L), P(HERZ, 37, bewegung="wackeln", **R), P(HERZ + 20, 37, bewegung="huepfen", **R), P(250, 37))],
    [eff("rauch", 34, 90, 21, 0), eff("funken", HERZ, 16, 50, 4), eff("herz", HERZ + 20, 22, 36, 2), eff("herz", HERZ + 34, 24, 60, 1)], ende=250, hinten=hinten, extra=extra)
