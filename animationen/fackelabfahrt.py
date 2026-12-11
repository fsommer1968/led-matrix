"""In langer Schlange fahren die Fackeln im Dunkeln den Hang hinab. Unten stellen sie sich zu einem leuchtenden Stern auf."""
import math

from basis import GELB, ORANGE
from szene import eff, szene, zwischen

NAME = "fackelabfahrt"
TITEL = "Die Fackelabfahrt"
MODELL = "Opus 5.5"

N = 14
START, TAKT, DAUER = 14, 5, 100


def weg(p):
    """Punkt auf der Schlangenlinie, p von 0 (Gipfel) bis 1 (Tal)."""
    y = 2 + 12 * p
    return 33 + (3 + 17 * p) * math.sin(p * 4.2 * math.pi), y


def stern():
    """Dreißig Plätze auf dem Rand eines Sterns."""
    ecken = []
    for k in range(10):
        w = -math.pi / 2 + k * math.pi / 5
        r = 1 if k % 2 == 0 else 0.45
        ecken.append((32 + 11 * r * math.cos(w), 8 + 7.4 * r * math.sin(w)))
    rand = []
    for k in range(10):
        a, b = ecken[k], ecken[(k + 1) % 10]
        for s in range(3):
            rand.append((a[0] + (b[0] - a[0]) * s / 3, a[1] + (b[1] - a[1]) * s / 3))
    return rand


STERN = stern()


def hinten(bild, f, leer):
    for b in (bild, leer):                      # der Berg
        for x in range(64):
            oben = 1 + abs(x - 33) * 0.42
            for y in range(16):
                if y >= oben:
                    b.px[y][x] = (60, 72, 120) if y < oben + 1 else (12, 17, 42)


def extra(bild, f, leer):
    for k in range(N):
        t = START + TAKT * k
        if f < t:
            continue
        p = min(1, (f - t) / DAUER)
        if f < 200:
            if p >= 1:                          # unten warten sie in einer Reihe
                i = k
                q = min(1, (f - t - DAUER) / 10)
                wx, wy = weg(1)
                x, y = wx + (6 + i * 4 - wx) * q, 14
            else:
                x, y = weg(p)
            x, y = round(x), round(y)
            bild.setze(x, y - 1, GELB)
            bild.setze(x, y, ORANGE)
    if f >= 200:
        q = min(1, (f - 200) / 22)
        if q == 1:                              # der Stern leuchtet von innen
            for y in range(16):
                for x in range(20, 45):
                    w = math.atan2(y - 8, (x - 32) * 0.68) + math.pi / 2
                    ab = abs((w / (2 * math.pi / 5) + 0.5) % 1 - 0.5) * 2
                    if math.hypot((x - 32) * 0.68, y - 8) < 7 - 4 * ab:
                        bild.px[y][x] = (255, 140, 0) if f // 8 % 2 else (255, 165, 0)
        for n, (zx, zy) in enumerate(STERN):
            ax, ay = 6 + (n * N // len(STERN)) * 4, 14
            bild.setze(ax + (zx - ax) * q, ay + (zy - ay) * q, (255, 220, 60))


bilder = szene("himmel", [], [eff("funken", 226, 24, 14, 4), eff("funken", 230, 22, 50, 4)], hinten=hinten, extra=extra)
