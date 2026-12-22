"""Auf dem grünen Billardtisch stößt die Maus die weiße Kugel in die bunten, und in jedem Loch, in das eine Kugel rollt, platzt ein Feuerwerk in ihrer Farbe. Zuletzt liegt nur noch die weiße da, sie steigt auf und ist der Mond."""

from basis import mischen
from szene import szene
from _beiwerk import herz
from _buehne import huepft, scheibe, weich
from _form import strich
from _gestalten import maus
from _raffen import gerafft
from _strahlen import strahlen

NAME = "billardfeuerwerk"
TITEL = "Das Billardfeuerwerk"
MODELL = "Opus 5.6"

FILZ, HOLZ, HOLZ_H, LOCH, NACHT = (0, 128, 74), (176, 90, 44), (226, 140, 76), (10, 14, 30), (14, 20, 78)
LOECHER = ((1, 1), (32, 0), (62, 1), (1, 14), (32, 15), (62, 14))
FARBEN = ((255, 60, 80), (255, 215, 50), (90, 180, 255), (255, 130, 220), (255, 150, 40), (190, 130, 255))
START = ((40, 8), (44, 6), (44, 10), (48, 4), (48, 8), (48, 12))        # das Dreieck
# je Stoß: (Bild, Weg der weißen Kugel, {Kugel: Loch})
STOSS1, STOSS2, STOSS3, STEIGT, MOND, ENDE = 34, 92, 142, 178, 206, 254
WEISS = [(STOSS1, 20, 8), (STOSS1 + 6, 37, 8), (STOSS1 + 22, 30, 5), (STOSS1 + 40, 22, 8), (STOSS2, 22, 8), (STOSS2 + 9, 46, 8), (STOSS2 + 24, 38, 11), (STOSS2 + 38, 24, 8), (STOSS3, 24, 8), (STOSS3 + 9, 45, 11), (STOSS3 + 26, 34, 8), (STEIGT, 34, 8)]
# (Kugel, Loch, Bild des Anstoßes, Rollzeit, Zwischenpunkt)
ROLLT = ((1, 1, STOSS1 + 6, 16, None), (5, 5, STOSS1 + 8, 12, None), (3, 2, STOSS1 + 10, 14, None),
         (0, 4, STOSS2 + 5, 14, (40, 8)), (4, 2, STOSS2 + 9, 18, (52, 13)), (2, 5, STOSS3 + 9, 14, None))
NACH1 = {0: (39, 9), 2: (46, 11), 4: (48, 8)}           # was nach dem ersten Stoß liegen bleibt


def tisch(b, p=0.0):
    b.rechteck(0, 0, 64, 16, mischen(FILZ, NACHT, p))
    if p < 1:
        h, d = mischen(HOLZ_H, NACHT, p), mischen(HOLZ, NACHT, p)
        b.rechteck(0, 0, 64, 1, h)
        b.rechteck(0, 15, 64, 1, d)
        b.rechteck(0, 0, 1, 16, d)
        b.rechteck(63, 0, 1, 16, d)
        for x, y in LOECHER:
            b.rechteck(x - 1, max(0, y - 1), 3, 3 if 0 < y < 15 else 2, mischen(LOCH, NACHT, p))


def hinten(bild, f, leer):
    tisch(leer)
    tisch(bild, round(6 * weich(f, STEIGT, MOND)) / 6)


def kugel(bild, x, y, farbe, r=1):
    x, y = round(x), round(y)
    bild.rechteck(x - 1, y - 1, 3, 3, farbe)
    bild.setze(x - 1, y - 1, (255, 255, 255))


def ort(n, f):
    """Ort der Kugel n im Bild f oder None, wenn sie im Loch ist."""
    k, loch, t, dauer, ueber = next(r for r in ROLLT if r[0] == n)
    a = START[n]
    if f >= STOSS1 + 6 and n in NACH1:                  # der erste Stoß schiebt sie ein Stück weg
        b, p = NACH1[n], weich(f, STOSS1 + 6, STOSS1 + 18)
        a = (a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p)
    if f < t:
        return a
    if f >= t + dauer:
        return None
    z, p = LOECHER[loch], (f - t) / dauer
    p = 1 - (1 - p) ** 1.5
    if ueber:
        return (a[0] + (ueber[0] - a[0]) * p * 2, a[1] + (ueber[1] - a[1]) * p * 2) if p < 0.5 else (ueber[0] + (z[0] - ueber[0]) * (p * 2 - 1), ueber[1] + (z[1] - ueber[1]) * (p * 2 - 1))
    return a[0] + (z[0] - a[0]) * p, a[1] + (z[1] - a[1]) * p


def weisse(f):
    if f <= WEISS[0][0]:
        return WEISS[0][1:]
    for (t0, x0, y0), (t1, x1, y1) in zip(WEISS, WEISS[1:]):
        if f <= t1:
            p = (f - t0) / max(1, t1 - t0)
            p = 1 - (1 - p) ** 1.6
            return x0 + (x1 - x0) * p, y0 + (y1 - y0) * p
    return WEISS[-1][1:]


def extra(bild, f, leer):
    p = round(6 * weich(f, STEIGT, MOND)) / 6
    grund = mischen(FILZ, NACHT, p)
    for n in range(6):
        o = ort(n, f)
        if o:
            kugel(bild, o[0], o[1], FARBEN[n])
        k, loch, t, dauer, _ = next(r for r in ROLLT if r[0] == n)
        x, y = LOECHER[loch]
        mx, my = min(56, max(7, x)), 5 if y < 8 else 10
        strahlen(bild, f, t + dauer, mx, my, ((255, 250, 200), FARBEN[n]), 5, grund, 28)
    # die Maus mit dem Queue, stößt genau waagrecht
    wx, wy = weisse(f)
    stoss = next((f - t for t in (STOSS1, STOSS2, STOSS3) if -16 <= f - t < 8), None)
    if f < STEIGT + 10:
        mx = 6 if f > 12 else -6 + 12 * f / 12
        zieht = 0
        if stoss is not None:
            zieht = -4 * weich(stoss, -16, -3) if stoss < -2 else 3 if stoss < 4 else 0
        if f < STEIGT - 6:
            spitze = 17 + zieht if f < STOSS2 - 16 else 18 + zieht if f < STOSS3 - 16 else 20 + zieht
            strich(bild, [(mx - 2 + zieht, 9), (spitze, 8)], (255, 214, 130))
            bild.setze(spitze, 8, (90, 160, 255))
    froh = f >= MOND
    # die weiße Kugel wird zum Mond
    if f < STEIGT:
        kugel(bild, wx, wy, (246, 248, 255))
    else:
        q = weich(f, STEIGT, MOND)
        cx, cy, r = 34 + 14 * q, 8 - 2.5 * q, 1.4 + 3.6 * q
        scheibe(bild, cx, cy, r, mischen((246, 248, 255), (255, 240, 160), q))
        if q == 1:
            k = (120, 90, 60)
            zu_ = f % 40 < 3
            for s in (-2, 2):
                bild.rechteck(round(cx) + s, round(cy) - 1, 1, 1 if zu_ else 2, k)
            bild.rechteck(round(cx) - 1, round(cy) + 3, 3, 1, k)
            for s in (-2, 2):
                bild.setze(round(cx) + s, round(cy) + 2, k)
            for x, y in ((22, 3), (30, 11), (60, 4), (58, 13), (14, 5)):
                bild.setze(x, y, (230, 232, 255) if (f // 9 + x) % 3 else (120, 130, 200))
    maus(bild, 6 if f > 12 else -6 + f, 11 - (huepft(f, 2, 9) if froh or f < 12 else 0), f, schal=(255, 60, 90), zu_=froh and (f // 9) % 2 == 1)
    if f >= MOND + 8:
        herz(bild, 14, 9 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 232)
