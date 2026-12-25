"""Die Maus gibt einer kleinen Schneekugel einen Schubs, und die rollt los und wird immer größer. Unterwegs bleibt alles an ihr kleben, zwei schwarze Steine, eine Möhre und ein Hut. Als sie endlich stehen bleibt, sitzt alles genau am richtigen Platz, und die Kugel macht die Augen auf und lacht."""
import math

from szene import szene
from _beiwerk import ausruf
from _gestalten import huepft, maus
from _krabbelkiste import schneekugel
from _krimskrams import dreh, schneestaub, wegpunkt
from _kramkiste import winternacht
from _raffen import gerafft
from _setzkasten import HUT, HUTF, herzchen

NAME = "kugel_nimmt_alles_mit"
TITEL = "Die Kugel nimmt alles mit"
MODELL = "Opus 5.6"

KOMMT, SCHUBS, HALT, AUGEN, LACHT, ENDE = 28, 42, 176, 190, 204, 264
X0, X1, R0, R1 = 13, 92, 1.6, 4.7
FAHRT = 46                                              # so weit fährt der Blick mit
MOEHRE = ["oo...", "ooooo", "oo..."]
LIEGT = ["g.ooo...", ".goooooo", "g.ooo..."]              # im Schnee sieht man noch das Grün
MF = {"o": (255, 130, 30), "g": (90, 226, 100)}


def lauf(f):
    """Ort in der Landschaft und Halbmesser der Kugel bei Bild f."""
    p = min(1, max(0, (f - SCHUBS) / (HALT - SCHUBS)))
    p = 1 - (1 - p) ** 1.6
    return X0 + (X1 - X0) * p, R0 + (R1 - R0) * p


# sie rollt, ohne zu rutschen: der Winkel, der am Ende genau null ist
WINKEL, w_ = {HALT: 0.0}, 0.0
for k_ in range(HALT - 1, SCHUBS - 1, -1):
    (xa_, ra_), (xb_, _) = lauf(k_), lauf(k_ + 1)
    w_ -= (xb_ - xa_) / ra_
    WINKEL[k_] = w_


def winkel(f):
    return WINKEL[min(HALT, max(SCHUBS, f))]


#        Platz auf der fertigen Kugel (Spalte, Zeile) und was es ist
DINGE = ((-2, -1.3, "stein"), (2, -1.3, "stein"), (1.4, 0.7, "moehre"), (0, -5.2, "hut"))


def gedreht(dx, dy, w):
    return dx * math.cos(w) - dy * math.sin(w), dx * math.sin(w) + dy * math.cos(w)


def klebt_ab(dx, dy, ab):
    """Das erste Bild ab ab, bei dem dieser Platz der Kugel unten am Boden vorbeikommt."""
    best = max(range(ab, HALT - 14), key=lambda f: gedreht(dx, dy, winkel(f))[1] - 0.0005 * f)
    for f in range(ab, HALT - 14):
        if gedreht(dx, dy, winkel(f))[1] > 0.97 * math.hypot(dx, dy):
            return f
    return best


AB = (62, 84, 110, 126)                                # frühestens dann klebt es fest
ZEITEN = [klebt_ab(dx, dy, ab) for (dx, dy, _), ab in zip(DINGE, AB)]


def ding(b, art, x, y, w):
    if art == "stein":
        for dx, dy in ((0, 0), (0, -1)):
            ex, ey = gedreht(dx, dy, w)
            b.setze(x + ex, y + ey, (30, 24, 60))
    elif art == "moehre":
        dreh(b, x, y, MOEHRE, MF, w)
    else:
        dreh(b, x, y, HUT, HUTF, w)


def hinten(bild, f, leer):
    winternacht(bild, leer, ((4, 2), (27, 1), (58, 3)))


def extra(bild, f, leer):
    froh = f >= LACHT
    x, r = lauf(f)
    cam = FAHRT * (x - X0) / (X1 - X0)                  # der Blick fährt mit der Kugel mit
    x -= cam
    for hx, breit in ((22, 5), (52, 6), (74, 5), (104, 6)):     # Schneebuckel ziehen vorbei
        bild.rechteck(round(hx - cam), 13, breit, 1, (150, 168, 226))
    y = 13.4 - r
    hop = huepft(f, 1, 9) if froh else 0
    y -= hop
    w = winkel(f)
    # was noch im Schnee liegt
    for (dx, dy, art), t in zip(DINGE, ZEITEN):
        if f < t:
            gx = lauf(t)[0] + gedreht(dx, dy, winkel(t))[0] - cam
            if art == "stein":
                bild.rechteck(round(gx), 12, 2, 2, (170, 164, 196))
                bild.rechteck(round(gx) - 1, 13, 4, 1, (120, 114, 150))
            elif art == "moehre":
                dreh(bild, round(gx) + 0.5, 12, LIEGT, MF, 0)
            else:
                dreh(bild, round(gx) + 1, 12, HUT, HUTF, 0)
    hut = DINGE[3]
    if f >= ZEITEN[3]:                                  # der Hut sitzt außen auf der Kugel
        p = min(1, (f - ZEITEN[3]) / 5)
        ex, ey = gedreht(0, -(r + 0.9), w)
        ding(bild, "hut", x + ex, min(12.0, y + ey) if f < HALT else y + ey, w)
    schneekugel(bild, x, y, r)
    for (dx, dy, art), t in list(zip(DINGE, ZEITEN))[:3]:
        if f >= t and not (art == "stein" and f >= AUGEN):
            p = min(1, (f - t) / 6)
            q = r / R1
            ex, ey = gedreht(dx * q, dy * q, w)
            ey = ey + (r - 1.2 - ey) * (1 - p)          # vom Boden rutscht es an seinen Platz
            ding(bild, art, x + ex, y + ey, w)
    if f >= AUGEN:                                      # die Steine sind Augen
        zu = f < AUGEN + 4 or f % 40 in (4, 5, 6) or froh and (f // 9) % 2
        for s in (-1, 1):
            bild.rechteck(round(x) + 2 * s, round(y) - (1 if zu else 2), 1, 1 if zu else 2, (30, 24, 60))
        if froh:
            bild.rechteck(round(x) - 1, round(y) + 3, 3, 1, (236, 70, 110))
            bild.setze(round(x) - 2, round(y) + 2, (236, 70, 110))
            bild.setze(round(x) + 2, round(y) + 2, (236, 70, 110))
    schneestaub(bild, X1 - FAHRT, 13, f - HALT, 5)
    # die Maus gibt den Schubs und läuft staunend hinterher
    mx = wegpunkt(f, ((4, -6), (KOMMT, 5), (SCHUBS - 6, 5), (SCHUBS, 8), (SCHUBS + 24, 7), (HALT + 8, 32)))
    geht = 4 < f < KOMMT or SCHUBS + 14 <= f < HALT + 8
    mh = huepft(f + 4, 1, 9) if froh else (f // 3) % 2 if geht else 0
    maus(bild, mx, 13 - mh, f, schal=(255, 90, 110))
    if AUGEN <= f < LACHT + 4:
        ausruf(bild, 32, 2)
    if f >= LACHT + 8:
        herzchen(bild, 33, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
