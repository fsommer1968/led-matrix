"""Am Silvesterhimmel stehen lauter kleine Sterne durcheinander, und Bär und Maus schauen hinauf. Da fliegen die Sterne zusammen und sind eine große 3, und dann eine 2 und dann eine 1. Bei der Null sausen sie nach allen Seiten auseinander wie ein Feuerwerk, und zuletzt bilden sie über den beiden ein Herz."""
import math

from szene import szene
from _gestalten import huepft, maus
from _raffen import gerafft
from _setzkasten import nacht
from _wunderkammer import schaubaer

NAME = "sterne_zaehlen_mit"
TITEL = "Die Sterne zählen mit"
MODELL = "Opus 5.6"

DREI, ZWEI, EINS, NULL, KNALL, HERZ, ENDE = 48, 84, 120, 154, 174, 206, 268
MUSTER = {
    3: ["xxxxxx.", "xxxxxxx", ".....xx", "..xxxxx", "..xxxxx", ".....xx", ".....xx", "xxxxxxx", "xxxxxx."],
    2: [".xxxxx.", "xxxxxxx", "xx...xx", "....xxx", "...xxx.", "..xxx..", ".xxx...", "xxxxxxx", "xxxxxxx"],
    1: ["...xx..", "..xxx..", ".xxxx..", "...xx..", "...xx..", "...xx..", "...xx..", ".xxxxxx", ".xxxxxx"],
    0: [".xxxxx.", "xxxxxxx", "xx...xx", "xx...xx", "xx...xx", "xx...xx", "xx...xx", "xxxxxxx", ".xxxxx."],
    "herz": [".xx...xx.", "xxxx.xxxx", "xxxxxxxxx", "xxxxxxxxx", ".xxxxxxx.", "..xxxxx..", "...xxx...", "....x...."],
}
N = 52
FARBEN = ((255, 236, 150), (255, 255, 255), (255, 210, 80))
BUNT = ((255, 90, 150), (110, 220, 255), (255, 214, 60), (130, 235, 130), (230, 130, 255), (255, 150, 60))


def orte(art):
    """N Punkte des Musters, zeilenweise; sind es weniger, sitzen manche doppelt."""
    z = MUSTER[art]
    o = [(32 - len(z[0]) // 2 + k, 1 + r) for r, s in enumerate(z) for k, c in enumerate(s) if c == "x"]
    return [o[k * len(o) // N] for k in range(N)] if len(o) <= N else o[:: 1]


def verstreut():
    """Die Sterne stehen locker über den ganzen Himmel verteilt."""
    import random
    z, o = random.Random(12), []
    while len(o) < N:
        x, y = z.randrange(1, 63), z.randrange(0, 11)
        if all(abs(x - a) + abs(y - b) > 2 for a, b in o) and not (y > 6 and (x < 13 or x > 52)):
            o.append((x, y))
    return sorted(o, key=lambda p: p[1])


STREU = verstreut()


def lage(k, f):
    """Ort des Sterns k: er fliegt von Muster zu Muster, jeder ein wenig versetzt."""
    s = (k * 7) % 9
    folge = ((DREI - 18, STREU), (DREI, orte(3)), (ZWEI, orte(2)), (EINS, orte(1)), (NULL, orte(0)))
    vorher = STREU
    for t, o in folge:
        if f < t - 12 + s * 0.6:
            return vorher[k % len(vorher)]
        if f < t + s * 0.4:
            p = min(1, (f - (t - 12 + s * 0.6)) / 9)
            p = p * p * (3 - 2 * p)
            (x0, y0), (x1, y1) = vorher[k % len(vorher)], o[k % len(o)]
            return x0 + (x1 - x0) * p, y0 + (y1 - y0) * p
        vorher = o
    if f < KNALL:
        return vorher[k % len(vorher)]
    # bei der Null sausen alle auseinander
    x0, y0 = vorher[k % len(vorher)]
    w = k * 2.399
    weit = 8 + (k * 5) % 22
    p = min(1, (f - KNALL) / 16)
    q = 1 - (1 - p) ** 2
    x1, y1 = 32 + weit * 1.15 * math.cos(w), max(0, min(11, 5 + weit * 0.42 * math.sin(w) + 0))
    if f < HERZ:
        return x0 + (x1 - x0) * q, y0 + (y1 - y0) * q
    h = orte("herz")
    p = min(1, max(0, (f - HERZ - s * 0.5) / 12))
    p = p * p * (3 - 2 * p)
    x2, y2 = h[k % len(h)]
    return x1 + (x2 - x1) * p, y1 + (y2 - y1) * p


def hinten(bild, f, leer):
    nacht(bild, leer, ())


def extra(bild, f, leer):
    for k in range(N):
        x, y = lage(k, f)
        if f < DREI - 12:
            c = FARBEN[k % 3] if (f // 9 + k) % 4 else (150, 160, 210)
        elif f < KNALL:
            c = FARBEN[0] if (f // 6 + k) % 5 else (255, 255, 255)
        elif f < HERZ + 6:
            c = BUNT[k % 6]
        else:
            c = (255, 70, 120) if (f // 5 + k) % 7 else (255, 190, 210)
        bild.setze(x, y, c)
        if KNALL + 2 <= f < HERZ - 6:                   # Schweif nach innen
            bild.setze(x + (32 - x) * 0.09, y + (5 - y) * 0.09, tuple(v // 2 for v in c))
    # Bär und Maus unten links und rechts
    zahl = any(t <= f < t + 12 for t in (DREI, ZWEI, EINS, NULL))
    froh = f >= KNALL
    hop = huepft(f, 2, 12) if zahl else huepft(f, 2, 9) if froh else 0
    schaubaer(bild, 8, 13 - hop, f, blick=1, froh=froh and (f // 24) % 2)
    maus(bild, 55, 13 - (huepft(f + 5, 2, 9) if froh else hop), f, links=True, schal=(90, 210, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 212)
