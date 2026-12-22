"""Sonne und Mond sitzen auf einer großen Wippe, geht die Sonne hoch, ist es Tag, und die Maus steht auf, geht der Mond hoch, ist es Nacht, und sie legt sich wieder hin, so geht es immer schneller, bis ihr ganz schwindelig ist. Da stellt sie sich genau in die Mitte, die Wippe steht waagerecht, und der Himmel leuchtet rosa."""
import math

from basis import mischen
from szene import szene
from _beiwerk import ausruf, herz, zzz
from _buehne import huepft, scheibe, weich
from _form import mal
from _gestalten import MF, maus
from _raffen import gerafft

NAME = "himmelswippe"
TITEL = "Tag und Nacht auf der Wippe"
MODELL = "Opus 5.6"

TAG, NACHT, ROSA = (70, 150, 240), (12, 16, 66), (226, 96, 150)
SCHNEE, SCHATTEN = (226, 234, 250), (120, 136, 192)
SX, MX, MITTE, NABE = 9, 54, 32, 10                     # Sonne, Mond, Mitte und Höhe der Wippe
STEHT, EINGREIFT, RUHE, FROH, ENDE = 156, 164, 184, 196, 254


def _phasen():
    """Winkel je Bild: erst gemächlich, dann immer schneller, am Ende waagerecht."""
    w, liste = 0.0, []
    for f in range(ENDE + 1):
        liste.append(w)
        takt = 74 - 54 * min(1, f / STEHT) ** 0.8
        w += 2 * math.pi / takt
    return liste


PHASE = _phasen()


def neigung(f):
    """-1 (Sonne oben) bis 1 (Mond oben)."""
    w = math.cos(PHASE[min(f, STEHT)] + (max(0, f - STEHT) * 0.12 if f > STEHT else 0))
    w = max(-1, min(1, 1.35 * w))                       # oben und unten kurz stehen bleiben
    return -w * (1 - weich(f, EINGREIFT, RUHE))


def himmel(f):
    n = round((neigung(f) + 1) * 3) / 6
    c = mischen(TAG, NACHT, n)
    r = round(weich(f, EINGREIFT + 6, RUHE + 8) * 5) / 5
    return mischen(c, ROSA, r)


def hinten(bild, f, leer):
    for b, g in ((bild, f), (leer, 0)):
        b.rechteck(0, 0, 64, 14, himmel(g))
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    n = neigung(f)
    if n > 0.4 or f > RUHE + 6:
        for k, (x, y) in enumerate(((22, 2), (41, 3), (31, 1), (17, 6), (46, 1))):
            bild.setze(x, y, (255, 250, 210) if (f // 9 + k) % 4 else (200, 200, 230))


def gesicht(b, x, y, f, froh, schlaeft, mond):
    if mond:                                            # gelber Vollmond mit blauer Schlafmütze
        dunkel = (170, 110, 40)
        scheibe(b, x, y, 3, (255, 240, 165))
        b.rechteck(x - 3, y - 2, 7, 1, (255, 255, 255))
        b.rechteck(x - 2, y - 3, 5, 1, (90, 120, 255))
        b.rechteck(x, y - 4, 4, 1, (90, 120, 255))
        b.setze(x + 4, y - 3, (90, 120, 255))
        b.rechteck(x + 4, y - 2, 2, 1, (255, 255, 255))
    else:
        dunkel = (170, 60, 10)
        for k in range(8):                              # Sonnenstrahlen
            w = k * math.pi / 4 + (f // 8 % 2) * 0.4
            b.setze(x + 4.4 * math.cos(w), y + 4.4 * math.sin(w), (255, 140, 20))
        scheibe(b, x, y, 3, (255, 200, 30))
    if schlaeft or froh and (f // 9) % 2:
        b.rechteck(x - 2, y, 2, 1, dunkel)
        b.rechteck(x + 1, y, 2, 1, dunkel)
    else:
        b.rechteck(x - 1, y - 1, 1, 2, dunkel)
        b.rechteck(x + 1, y - 1, 1, 2, dunkel)
    if froh:
        b.setze(x - 2, y + 1, (255, 120, 90))
        b.setze(x + 2, y + 1, (255, 120, 90))
        b.rechteck(x - 1, y + 2, 3, 1, (220, 50, 60))
    else:
        b.setze(x, y + 2, dunkel)


def extra(bild, f, leer):
    n = neigung(f)
    # die Wippe
    for k in range(3):
        bild.rechteck(MITTE - 1 - k, 11 + k, 3 + 2 * k, 1, (220, 70, 80))
    for x in range(5, 60):
        y = round(NABE + n * 3.5 * (MITTE - x) / 24)
        bild.setze(x, y, (250, 190, 100))
        bild.setze(x, y + 1, (170, 100, 60))
    sy = round(NABE + n * 3.5 * (MITTE - SX) / 24) - 4
    my = round(NABE + n * 3.5 * (MITTE - MX) / 24) - 4
    froh = f > FROH
    gesicht(bild, SX, sy, f, froh or n < -0.8, n > 0.8 and not froh, False)
    gesicht(bild, MX, my, f + 5, froh or n > 0.8, n < -0.8 and not froh, True)
    # die Maus auf der Wippe
    mx = 24 + 8 * weich(f, STEHT, EINGREIFT + 4)
    y = round(NABE + n * 3.5 * (MITTE - mx) / 24) - 1
    if f < STEHT:
        if n > 0.35:                                    # Nacht: sie liegt unter der Decke
            mal(bild, mx, y, ["bb......", "abddddd.", "bbdddddd"], {**MF, "d": (255, 110, 90)})
            bild.setze(mx - 3, y - 1, (120, 120, 150))
            if f < 90:
                zzz(bild, f, mx - 1, y - 6)
        else:                                           # Tag: sie steht auf und streckt sich
            wach = n < -0.35
            maus(bild, mx, y - (huepft(f, 1, 8) if wach else 0), f, zu_=not wach)
        if f > 104:                                     # ihr wird schwindelig
            for k in range(2):
                w = f * 0.5 + k * math.pi
                bild.setze(mx + 4 * math.cos(w), y - 6 + 1.2 * math.sin(w), (255, 240, 120))
    else:
        s = huepft(f, 1, 9) if froh else 0
        maus(bild, mx + 0.5, y - s, f)
        if f < RUHE + 4:
            ausruf(bild, 38, 0)
            bild.setze(mx + 3, y - 3, (255, 150, 180))
            bild.setze(mx - 3, y - 3, (255, 150, 180))
        if froh:
            herz(bild, MITTE, 1 + (f // 10) % 2, (255, 240, 120))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
