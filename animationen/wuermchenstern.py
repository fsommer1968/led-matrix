"""Eine dicke Wolke schiebt sich vor den Stern, und die drei Könige stehen ratlos im Dunkeln. Da kommen lauter Glühwürmchen geflogen, bilden gemeinsam einen großen Stern und ziehen vor ihnen her bis zum Stall."""
import math

from szene import eff, szene
from _buehne import weich
from _figurinen import stern
from _form import mal
from _raffen import gerafft
from _schwenk import Blick
from _stell import zu

NAME = "wuermchenstern"
TITEL = "Der Glühwürmchenstern"
MODELL = "Opus 5.6"

NACHT, SAND, SAND_D = (14, 20, 84), (196, 150, 84), (120, 84, 60)
WOLKE, WOLKE_D = (84, 96, 172), (62, 72, 146)
WURM, GLUT = (225, 255, 90), (255, 225, 90)
KOENIG = ["g.g.g.", "gggggg", ".hkhk.", ".hhhh.", "rrrrrr", "rrrrrr", "rrwwrr", "rrwwrr"]
FARBEN = ({"r": (235, 45, 65), "w": (255, 240, 200), "h": (246, 204, 170)}, {"r": (70, 150, 255), "w": (255, 215, 80), "h": (190, 120, 74)}, {"r": (60, 200, 110), "w": (255, 255, 255), "h": (246, 204, 170)})
STALL = 96                                              # Mitte des Stalls auf der breiten Bühne
WOLKT, DUNKEL, KOMMEN, STEHT, ZIEHT, DA, ENDE = 30, 56, 78, 118, 128, 188, 254


FERN = ["...x...", "..xxx..", "xxxxxxx", ".xxxxx.", ".xx.xx.", "x.....x"]     # der Stern über dem Stall


def _punkte():
    """Die Ecken und Kanten eines fünfzackigen Sterns: 20 Plätze."""
    ecken = []
    for k in range(10):
        r = 5.4 if k % 2 == 0 else 2.3
        w = -math.pi / 2 + k * math.pi / 5
        ecken.append((r * math.cos(w) * 1.05, r * math.sin(w)))
    punkte = []
    for (a, b), (c, d) in zip(ecken, ecken[1:] + ecken[:1]):
        punkte += [(a, b), ((a + c) / 2, (b + d) / 2)]
    return punkte


PUNKTE = _punkte()


def kamera(f):
    return 58 * weich(f, ZIEHT, DA)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, NACHT)
        b.rechteck(0, 14, 64, 1, SAND)
        b.rechteck(0, 15, 64, 1, SAND_D)


def koenig(b, x, y, f, n, geht, kniet=False):
    z = list(KOENIG)
    if zu(f, 52, 9 + 13 * n):
        z[2] = ".hhhh."
    if kniet:
        z = z[:6] + ["rrwwrrr"]
    elif geht and (f // 4 + n) % 2:
        y -= 1
    mal(b, x, y, z, {**FARBEN[n], "g": (255, 215, 60), "k": (24, 16, 40)})


def wolke(b, x, y):
    b.rechteck(x - 8, y, 17, 4, WOLKE)
    b.rechteck(x - 5, y - 2, 6, 2, WOLKE)
    b.rechteck(x + 1, y - 1, 5, 1, WOLKE)
    b.rechteck(x - 7, y + 4, 15, 1, WOLKE_D)


def extra(bild, f, leer):
    b = Blick(bild, kamera(f))
    # der Stern und die Wolke, die sich davorschiebt
    wx = 74 - 26 * weich(f, WOLKT, DUNKEL)
    if f < DUNKEL:
        s = (f // 6) % 2
        stern(b, 46, 4, gross=True)
        if s:
            for dx, dy in ((-5, 0), (5, 0), (0, 4)):
                b.setze(46 + dx, 4 + dy, (255, 240, 170))
    if f >= WOLKT:
        wolke(b, round(wx), 3)
    # der Stall
    if kamera(f) > 20:
        for k in range(3):
            b.rechteck(STALL - 7 - 2 * k, 6 + k, 15 + 4 * k, 1, (160, 92, 48))
        b.rechteck(STALL - 9, 9, 19, 5, (255, 190, 90) if (f // 9) % 4 else (255, 176, 76))
        b.rechteck(STALL - 10, 9, 2, 5, (120, 66, 38))
        b.rechteck(STALL + 9, 9, 2, 5, (120, 66, 38))
        b.rechteck(STALL - 3, 12, 7, 2, (170, 96, 40))  # Krippe
        b.rechteck(STALL - 3, 11, 7, 1, (255, 235, 120))
        b.rechteck(STALL - 2, 10, 2, 2, (250, 210, 178))
        b.rechteck(STALL, 11, 3, 1, (255, 255, 255))
    # die Könige
    geht = f < 40 or ZIEHT <= f < DA - 4
    for n in range(3):
        x0 = -8 - 8 * n + 34 * weich(f, 0, 40) if f < 44 else 26 - 8 * n
        ziel = STALL - 14 - 7.5 * n
        x = x0 + (ziel - x0) * weich(f, ZIEHT + 4 * n, DA - 4 + 2 * n)
        koenig(b, x, 13, f, n, geht and abs(ziel - x) > 0.5, kniet=f >= DA + 8 + 6 * n)
    # die Glühwürmchen: erst wirr, dann ein Stern, der vorausfliegt
    if f >= KOMMEN:
        zieht = weich(f, ZIEHT, DA - 6)
        sx, sy = 43 + (STALL - 43) * zieht, 7 - 4.2 * zieht
        r = 1 - 0.42 * zieht                            # über dem Stall rücken sie eng zusammen
        if zieht > 0.8:
            for dy, z in enumerate(FERN):
                for dx, c in enumerate(z):
                    if c == "x":
                        hell = (f // 5 + 2 * dx + 3 * dy) % 7 == 0
                        b.setze(round(sx) - 3 + dx, round(sy) - 3 + dy, (255, 255, 210) if hell else WURM if (dx + dy) % 2 else GLUT)
            return
        if f >= STEHT:                                  # zusammen strahlen sie auch in der Mitte
            for dy in range(-3, 4):
                for dx in range(-3, 4):
                    if abs(dx) + abs(dy) <= 3 * r + 0.4:
                        b.setze(sx + dx, sy + dy, GLUT if (f // 8) % 3 else (250, 240, 130))
        for n, (px, py) in enumerate(PUNKTE):
            wirr = 1 - weich(f, KOMMEN + n, STEHT)
            x = sx + px * r + wirr * (40 - 3.5 * n + 7 * math.sin(f * 0.13 + n * 2.1))
            y = sy + py * r + wirr * (4 * math.cos(f * 0.17 + n * 1.7) + (n % 5 - 2))
            if 0 <= y < 14:
                b.setze(x, y, WURM if (f // 5 + n) % 5 else (255, 255, 200))


bilder = gerafft(szene("kammer", [], [eff("frage", DUNKEL + 2, 20, 31, 0), eff("ausruf", STEHT - 6, 14, 31, 0), eff("herz", DA + 34, 22, 14, 2)], ende=ENDE, hinten=hinten, extra=extra), 236)
