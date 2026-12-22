"""Der große Fliegenpilz schaut dem Feuerwerk zu, da fängt ein weißer Punkt auf seinem Hut an zu zittern, saust hinauf und platzt als Blume. Einer nach dem anderen fliegt los, bis der Hut ganz kahl ist, und die Funken setzen sich als neue bunte Punkte darauf."""
import math

from szene import eff, szene
from _buehne import draussen, huepft
from _figurinen import bogen, zittern
from _form import glanz, oval
from _stell import bluete, zu

NAME = "pilzpunkte"
TITEL = "Die fliegenden Punkte"
MODELL = "Opus 5.6"

HIMMEL = (18, 26, 96)
ROT, ROT_H, ROT_D, STIEL, STIEL_D = (230, 36, 50), (255, 100, 90), (150, 16, 44), (250, 236, 208), (205, 180, 160)
PX = 32                                                 # Mitte des Pilzes
PUNKTE = ((-7, 7), (6, 7), (-2, 5), (2, 8), (-4, 9), (9, 9))     # Lage auf dem Hut
ZIELE = ((9, 4), (55, 4), (18, 6), (47, 6), (6, 7), (58, 6))
FARBEN = ((255, 210, 60), (90, 220, 255), (130, 250, 120), (255, 150, 220), (190, 150, 255), (255, 160, 60))
ERSTER, KAHL, REGEN, NEU, ENDE = 34, 164, 176, 206, 252
ABFLUG = (34, 66, 88, 104, 118, 130)


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    # am Anfang steigt eine kleine Rakete, die er bewundert
    for t, x, c in ((4, 55, (255, 120, 160)),):
        u = f - t
        if 0 <= u < 10:
            bild.setze(x, 13 - u, (255, 230, 150))
        bluete(bild, f, t + 10, x, 4, c, HIMMEL, 4)
    for n, t in enumerate(ABFLUG):
        bluete(bild, f, t + 16, *ZIELE[n], FARBEN[n], HIMMEL, 5)


def pilz(bild, f):
    """Hut mit Rand, Stiel mit Gesicht; liefert die Verschiebung des Huts."""
    dreht = 0
    for n, t in enumerate(ABFLUG):                      # beim Abflug duckt sich der Hut
        if t <= f < t + 4:
            dreht = 1
    hoch = huepft(f, 1, 12) if f > NEU + 8 else 0
    y = dreht - hoch
    bild.rechteck(PX - 4, 10 - hoch, 9, 4 + hoch, STIEL)
    bild.rechteck(PX - 4, 10 - hoch, 9, 1, STIEL_D)
    bild.rechteck(PX - 5, 13, 11, 1, STIEL)
    vorher = [list(z) for z in bild.px]
    oval(bild, PX, 9 + y, 12, 5.4, ROT)
    for yy in range(10 + y, 16):
        bild.px[yy] = vorher[yy]
    bild.rechteck(PX - 12, 9 + y, 25, 1, ROT_D)
    bild.rechteck(PX - 5, 4 + y, 5, 1, ROT_H)
    # Gesicht: er schaut den Punkten nach
    blick = 0
    for n, t in enumerate(ABFLUG):
        if t - 4 <= f < t + 24:
            blick = 1 if ZIELE[n][0] > PX else -1
    if f < 30:
        blick = 1
    schreck = any(t - 8 <= f < t + 6 for t in ABFLUG[:2])
    for s in (-1, 1):
        ax = PX + s * 2
        if zu(f, 50, 26) or f > NEU + 8 and (f // 11) % 2:
            bild.setze(ax, 11 - hoch, (120, 80, 80))
        else:
            bild.setze(ax + (blick if abs(blick) and s == blick else 0), 11 - hoch, (30, 16, 40))
    if KAHL <= f < REGEN + 8:
        bild.rechteck(PX - 1, 13 - hoch, 3, 1, (190, 90, 90))
    else:
        bild.rechteck(PX - (0 if schreck else 1), 12 - hoch, 1 if schreck else 3, 1, (220, 50, 80))
    return y


def punkt(bild, x, y, farbe):
    bild.rechteck(round(x) - 1, round(y) - 1, 2, 2, farbe)


def extra(bild, f, leer):
    y = pilz(bild, f)
    for n, (dx, py) in enumerate(PUNKTE):
        t = ABFLUG[n]
        if f < t:                                       # noch auf dem Hut, kurz vorher zittert er
            z = zittern(f) if t - 12 <= f else 0
            punkt(bild, PX + dx + z, py + y, (255, 255, 255))
        elif f < t + 16:                                # saust hinauf
            p = (f - t) / 16
            zx, zy = ZIELE[n]
            x, yy = bogen(p, PX + dx, py, zx, zy, 1.5)
            punkt(bild, x, max(1, yy), (255, 255, 255))
            for k in (1, 2):
                q = max(0, p - 0.12 * k)
                x, yy = bogen(q, PX + dx, py, zx, zy, 1.5)
                bild.setze(x, max(1, yy), (255, 200, 80) if k == 1 else (200, 100, 40))
        elif f >= REGEN + 4 * n:                        # als bunter Funke kommt er zurück
            t2 = REGEN + 4 * n
            p = min(1, (f - t2) / 16)
            zx, zy = ZIELE[n]
            x, yy = zx + (PX + dx - zx) * p, zy - 1 + (py + 1 - zy) * p - 2 * math.sin(math.pi * p)
            punkt(bild, x, max(1, yy) + (y if p >= 1 else 0), FARBEN[n])
    if f > NEU:
        for n in range(3):
            glanz(bild, f + 7 * n, PX + (-7, 5, 0)[n], (6, 6, 4)[n])


bilder = szene("kammer", [], [eff("ausruf", ERSTER - 10, 12, 13, 5), eff("frage", KAHL + 2, 16, 49, 2), eff("herz", NEU + 8, 22, 50, 5), eff("herz", NEU + 18, 22, 13, 5)], ende=ENDE, hinten=hinten, extra=extra)
