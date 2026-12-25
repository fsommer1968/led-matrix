"""Der Bär schläft oben auf dem Schneeberg und dreht sich im Traum auf die andere Seite. Da kullert er den Hang hinunter und wird dabei zu einer immer größeren Schneekugel, und Hase und Maus springen erschrocken davon. Unten stößt er an die Tanne, die Kugel zerplatzt, und mittendrin liegt der Bär und schläft einfach weiter."""
import math

from szene import szene
from _form import mal
from _gestalten import huepft, maus
from _krabbelkiste import schneekugel
from _krimskrams import puffchen, wegpunkt
from _raffen import gerafft
from _setzkasten import SCHATTEN, SCHNEE
from _spielkiste import haeschen
from _zettelkasten import schlafz

NAME = "baer_rollt_im_schlaf"
TITEL = "Der Bär rollt im Schlaf"
MODELL = "Opus 5.6"

HIMMEL = (22, 36, 116)
DREHT, ROLLT, UNTEN, KNALL, RUHE, SCHAUT, ENDE = 44, 62, 150, 152, 172, 206, 304
FELL, FELL_D, HELL, K = (190, 114, 54), (140, 78, 40), (245, 208, 155), (40, 22, 40)
#        schlafender Bär: der Kopf von vorn liegt am Boden, dahinter der runde Rücken und eine Fußsohle, 16 breit und 7 hoch
LIEGT = ["..........bbbb..", ".bb....bb.bbbbb.", "bbbbbbbbbbbbbbbb", "bddbbbbddbbbbbbb", "bbbbnnbbbbbbbnnb", ".bbnkknbbbbbbnnb", "..bbnnbbbbbbbbbb"]


def hang(x):
    """Zeile der Schneekante an der Spalte x."""
    return 9 if x <= 16 else 14 if x >= 46 else 9 + 5 * (x - 16) / 30


def schlafbaer(b, x, y, f):
    """Liegender Bär mit geschlossenen Augen; der Rücken hebt sich beim Atmen."""
    z = list(LIEGT)
    if not (f // 16) % 2:
        z[0] = "." * 16
    mal(b, x, y, z, {"b": FELL, "d": (84, 40, 26), "n": HELL, "k": K})


def rollkugel(b, x, y, r, w):
    """Schneekugel, aus der noch das schlafende Gesicht schaut; es dreht sich mit."""
    schneekugel(b, x, y, r)
    c, s = math.cos(w), math.sin(w)
    g = min(3.4, r - 0.8)
    for py in range(math.floor(y - r), math.ceil(y + r) + 1):
        for px in range(math.floor(x - r), math.ceil(x + r) + 1):
            u, v = c * (px - x) + s * (py - y), -s * (px - x) + c * (py - y)
            if math.hypot(u, v) <= g + 0.2:
                farbe = FELL
                if v > 0.4 and abs(u) < 1.6:
                    farbe = HELL
                if 0.4 < v < 1.5 and abs(u) < 0.6:
                    farbe = K
                if -1.4 < v < -0.4 and 1 < abs(u) < 3:
                    farbe = K
                b.setze(px, py, farbe)
            elif v < -g * 0.5 and 1.6 < abs(u) < g + 0.6 and math.hypot(u, v) < g + 1.3:
                b.setze(px, py, FELL)                   # die Ohren


def tanne(b, x, schnee, dx=0):
    """Verschneite Tanne, 11 breit und 13 hoch; schnee = liegt noch Schnee auf den Zweigen?"""
    for k, h in enumerate((0, 1, 2, 1, 2, 3, 2, 3, 4, 3, 4, 5)):
        b.rechteck(x - h + round(dx * (1 - k / 12)), 1 + k, 2 * h + 1, 1, (0, 146, 74))
        if schnee and k in (0, 1, 3, 4, 6, 7, 9):
            b.rechteck(x - h + round(dx * (1 - k / 12)), 1 + k, 2 * h + 1, 1, (244, 248, 255))
    b.rechteck(x - 1, 13, 3, 1, (180, 112, 84))


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 16, HIMMEL)
        for x, y in ((47, 1), (30, 0), (63, 3)):
            e.setze(x, y, (190, 200, 250))
        for x in range(64):
            h = round(hang(x))
            e.rechteck(x, h, 1, 16 - h, SCHNEE)
            e.rechteck(x, min(15, h + 3), 1, 16 - min(15, h + 3), SCHATTEN)
    tanne(leer, 57, True)
    wackelt = round(1.6 * math.sin((f - KNALL) * 0.9) * max(0, 1 - (f - KNALL) / 20)) if KNALL <= f < KNALL + 20 else 0
    tanne(bild, 57, f < KNALL or f >= ENDE - 8, wackelt)
    # der Bär
    if f < ROLLT:
        schlafbaer(bild, 9 + (1 if DREHT <= f < ROLLT and (f // 4) % 2 else 0), 8, f)
        if f < DREHT:
            schlafz(bild, f, 19, 3)
    elif f < KNALL:
        p = min(1, (f - ROLLT) / (UNTEN - ROLLT)) ** 1.5
        x = 9 + 35 * p
        r = (4.3, 5.3, 6.3)[min(2, int(p * 3.4))]
        puffchen(bild, 9, 8, f - ROLLT, weit=9, dauer=12)
        rollkugel(bild, round(x), round(hang(x) - r - 0.4), r, (x - 9) * 0.42)
    else:                                               # die Kugel zerplatzt, er schläft weiter
        schlafbaer(bild, 37, 13, f)
        u = f - KNALL
        if u < 20:
            for k in range(16):                         # lauter Brocken, jeder fliegt anders weit
                w = math.pi * ((k * 7) % 16 + 0.5) / 16
                v = 0.5 + 0.11 * ((k * 5) % 8)
                px, py = 41 + (5 + u * v) * math.cos(w), 9 - (4 + u * v) * 0.8 * math.sin(w) + 0.05 * u * u
                if py < 13:
                    gross = 2 if k % 3 else 1
                    bild.rechteck(round(px), round(py), gross, gross, (252, 253, 255))
        if f >= RUHE + 8:
            schlafz(bild, f, 40, 2)
    # Hase und Maus stehen am Hang, laufen vor der Kugel davon und schauen später nach
    for hase, x0, t in ((False, 40, ROLLT + 18), (True, 32, ROLLT + 24)):
        if f < t:
            x, hop, links = x0, huepft(f, 1, 12) if f < DREHT else 0, True
        elif f < SCHAUT - 10:
            x, links = x0 + 1.5 * (f - t), False
            hop = huepft(f, 2, 6)
        else:
            x, links = wegpunkt(f, ((SCHAUT - 10, 72), (SCHAUT + 16, 50 if hase else 60))), True
            hop = huepft(f, 1, 6) if f < SCHAUT + 16 else 0
        if x < 70:
            y = min(13, round(hang(x)) - 1) - hop
            if hase:
                haeschen(bild, x, y, f)
            else:
                maus(bild, x, y, f, links=links, schal=(255, 214, 60))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
