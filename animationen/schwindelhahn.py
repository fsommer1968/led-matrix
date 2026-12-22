"""Der Wind pustet den goldenen Wetterhahn auf dem Dach erst nach links, dann nach rechts und dann immer im Kreis, bis dem Hahn schwindelig ist. Da kräht er den Wind so laut an, dass der erschrocken davonweht."""
import math

from szene import eff, szene
from _buehne import weich

NAME = "schwindelhahn"
TITEL = "Der schwindelige Wetterhahn"
MODELL = "Opus 5.6"

HIMMEL, DACH, SCHNEE, STANGE = (60, 120, 205), (160, 50, 30), (240, 245, 255), (90, 60, 40)
WIND, WIND_D, AUGE, MUND, HAUCH = (232, 240, 255), (170, 190, 235), (20, 30, 70), (60, 90, 170), (205, 225, 255)
F = {"g": (255, 180, 0), "h": (255, 225, 90), "d": (200, 110, 0), "r": (235, 25, 45), "k": (20, 10, 0), "w": (255, 255, 255)}
# der Hahn, Blick nach links zum Wind
HAHN = ["..rr.........h.", ".rrrr.......hhg", ".gggg.....hh.gg", "ggkgg....hh.ggg", ".gggggg.ggggggg", ".rgggggggggggg.", ".r.ggghhggggg..", "....gghhhggg...", ".....ggggg....."]
KRAEHT = [".rr..........h.", "rrrr........hhg", "ggkgg.....hh.gg", "g.ggg....hh.ggg", "gg.ggg..ggggggg", ".rrggggggggggg.", "..rgggghhgggg..", "....gghhhggg...", ".....ggggg....."]
WOLKE = ["....wwwww.....", "..wwwwwwwww...", ".wwwwwwwwwwww.", "wwwwwwwwwwwwww", "wwwwwwwwwwwwww", "wwwwwwwwwwwwww", ".wwwwwwwwwwwd.", "...ddddddddd.."]
HX, WX = 45, 2                                          # Mitte des Hahns, linke Kante der Windwolke
P1, P2, KREIS, STOPP, TAUMELT, HOLT, SCHREI, FLIEHT, STOLZ, ENDE = 14, 42, 68, 124, 130, 156, 166, 178, 204, 246


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for k in range(4):                              # der verschneite First
            b.rechteck(HX - 6 - 4 * k, 12 + k, 13 + 8 * k, 1, SCHNEE if k == 0 else DACH)
        b.rechteck(HX, 9, 1, 3, STANGE)
        b.rechteck(HX - 6, 10, 13, 1, STANGE)


def winkel(f):
    """Drehung des Hahns um die Stange in Grad; 0 = er schaut zum Wind."""
    if f < P1 + 6:
        return 0
    if f < P2 + 6:
        return 180 * weich(f, P1 + 6, P1 + 18)
    if f < KREIS:
        return 180 + 180 * weich(f, P2 + 6, P2 + 18)
    if f < STOPP:
        u = f - KREIS
        return 360 + 0.55 * u * u
    ende = 360 + 0.55 * (STOPP - KREIS) ** 2
    ziel = math.ceil(ende / 360) * 360
    return ende + (ziel - ende) * weich(f, STOPP, STOPP + 10)


def hahn(bild, f):
    w = math.radians(winkel(f))
    c = math.cos(w)
    zeilen = KRAEHT if SCHREI <= f < SCHREI + 34 else HAHN
    taumelt = TAUMELT <= f < HOLT
    dx = round(1.6 * math.sin((f - TAUMELT) * 0.35)) if taumelt else 0
    bebt = (f % 2) if SCHREI <= f < SCHREI + 26 else 0
    y0 = 1 if HOLT <= f < SCHREI else 0
    for dy, z in enumerate(zeilen):
        for x in range(-7, 8):                          # beim Drehen wird er schmaler
            if abs(c) < 0.12:
                q = 7 if x == 0 else None
            else:
                q = x / c + 7
                q = round(q) if -0.4 < q < 14.4 else None
            if q is not None and z[q] != ".":
                bild.setze(HX + x + dx * (9 - dy) / 9 + bebt * (dy < 5), y0 + dy, F[z[q]])
    if taumelt:                                         # Kringel im Kopf
        x = HX - 5 + dx
        bild.rechteck(x, 2, 2, 2, F["w"])
        a, b = ((0, 0), (1, 0), (1, 1), (0, 1))[(f // 3) % 4]
        bild.setze(x + a, 2 + b, F["k"])
        for n in range(3):
            v = f * 0.3 + n * 2.1
            bild.setze(HX - 4 + 7 * math.cos(v), max(0, 1 + 1.4 * math.sin(v)), (255, 255, 255))
    if f >= STOLZ and f % 34 < 20:
        bild.setze(HX - 5, 3, F["d"])


def wind(bild, f):
    """Ein pausbäckiges Wolkengesicht, Blick nach rechts."""
    x = WX
    if f >= FLIEHT:
        x -= round(26 * weich(f, FLIEHT, FLIEHT + 24))
    if x < -14:
        return
    pustet = P1 <= f < P1 + 20 or P2 <= f < P2 + 20 or KREIS <= f < STOPP
    luft = P1 - 8 <= f < P1 or P2 - 8 <= f < P2
    schreck = f >= SCHREI + 2
    lacht = TAUMELT <= f < SCHREI
    y = 3 + round(0.8 * math.sin(f * 0.1)) + (1 if lacht and (f // 4) % 2 else 0)
    if schreck:
        x += f % 2
    bild.figur(x, y, WOLKE, {"w": WIND, "d": WIND_D})
    for ax in (x + 5, x + 9):
        if schreck:
            bild.rechteck(ax, y + 1, 2, 3, (255, 255, 255))
            bild.setze(ax + 1, y + 2, AUGE)
            bild.setze(ax, y + 1, WIND_D)
        elif lacht or pustet:
            bild.rechteck(ax, y + 2, 2, 1, AUGE)
        else:
            bild.rechteck(ax, y + 1, 1, 2, AUGE)
    if pustet:
        bild.rechteck(x + 11, y + 4, 2, 2, MUND)
        bild.rechteck(x + 7, y + 4, 2, 2, (255, 170, 180))
    elif luft:
        bild.rechteck(x + 10, y + 4, 1, 1, MUND)
        bild.rechteck(x + 7, y + 4, 2, 2, (255, 170, 180))
    elif schreck:
        bild.rechteck(x + 7, y + 5, 2, 2, MUND)
    else:
        bild.rechteck(x + 6, y + 5, 4, 1, MUND)
    if pustet:                                          # Böen
        for k in range(5):
            v = (f * 2 + 11 * k) % 40
            yy = 3 + 2 * k + round(math.sin(v * 0.25 + k))
            if v < 30 and yy < 11:
                bild.rechteck(x + 14 + v, yy, 4, 1, HAUCH)


def schrei(bild, f):
    """Der Hahnenschrei als große gelbe Zacken."""
    for n in range(4):
        u = f - SCHREI - 6 * n
        if 0 <= u < 20:
            x = HX - 11 - 1.6 * u
            h = min(5, 1 + u // 3)
            for d in range(-h, h + 1):
                if 0 <= 5 + d < 12:
                    bild.setze(x + (abs(d) % 2), 5 + d, (255, 235, 60))


def extra(bild, f, leer):
    wind(bild, f)
    schrei(bild, f)
    hahn(bild, f)


bilder = szene("kammer", [], [eff("ausruf", SCHREI + 6, 14, 20, 0), eff("herz", STOLZ + 6, 26, 24, 5)], ende=ENDE, hinten=hinten, extra=extra)
