"""Maus und Bär spielen mit bunten Stäben Mikado, die Maus zieht ganz vorsichtig einen heraus, und nichts wackelt, der Bär hält die Luft an und streckt die Pfote aus, da muss er niesen. Alle Stäbe wirbeln in die Höhe, und wie durch ein Wunder bleiben sie dort oben als großer bunter Stern hängen."""
import math

from szene import szene
from _beiwerk import tropfen
from _buehne import huepft, weich
from _gestalten import maus
from _kabinett import baerseit
from _manege import herzen
from _raffen import gerafft
from _stell import zimmer

NAME = "mikadostern"
TITEL = "Der Mikadostern"
MODELL = "Opus 5.6"

WAND = (34, 44, 130)
FARBEN = ((255, 60, 70), (255, 210, 50), (80, 220, 100), (90, 180, 255), (255, 120, 200), (255, 140, 30), (180, 110, 255), (90, 240, 230))
# Haufen: (x0, y0, x1, y1) je Stab, gleich lang wie die Strahlen des Sterns mal zwei
HAUFEN = ((16, 13, 29, 11), (45, 13, 27, 6), (20, 13, 35, 5), (41, 13, 28, 4), (24, 13, 34, 3), (31, 13, 31, 3), (37, 13, 29, 3), (28, 13, 33, 3))
CX, CY = 31, 6
GREIFT, ZOG, BAERKOMMT, NIEST, OBEN, ENDE = 22, 62, 78, 130, 164, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)


def ende_im_stern(k):
    w = k * math.pi / 4
    r = 6.2 if k % 2 == 0 else 5.6
    return CX + 1.6 * math.cos(w), CY + 1.6 * math.sin(w), CX + 1.25 * r * math.cos(w), CY + r * math.sin(w)


def extra(bild, f, leer):
    # die Stäbe
    p = weich(f, NIEST, OBEN)
    for k in range(8):
        x0, y0, x1, y1 = HAUFEN[k]
        if k == 0:                                      # der erste wird herausgezogen
            q = weich(f, GREIFT + 8, ZOG)
            x0, x1, y0, y1 = x0 - 5 * q, x1 - 6 * q, 13, round(11 + 2 * q)
        wackelt = 1 if BAERKOMMT + 28 < f < NIEST and k in (6, 4) and (f // 2) % 2 else 0
        mx, my, w0, l0 = (x0 + x1) / 2, (y0 + y1) / 2 - wackelt, math.atan2(y1 - y0, x1 - x0), math.hypot(x1 - x0, y1 - y0) / 2
        sx0, sy0, sx1, sy1 = ende_im_stern(k)
        zx, zy, w1, l1 = (sx0 + sx1) / 2, (sy0 + sy1) / 2, math.atan2(sy1 - sy0, sx1 - sx0), math.hypot(sx1 - sx0, sy1 - sy0) / 2
        dreh = w0 + (w1 + 2 * math.pi * (1 if k % 2 else -1) - w0) * p
        hx = mx + (zx - mx) * p
        hy = my + (zy - my) * p - 2.5 * math.sin(math.pi * p) * (k % 3 == 0)
        hl = l0 + (l1 - l0) * p
        dx, dy = hl * math.cos(dreh), hl * math.sin(dreh)
        a, e = (hx - dx, hy - dy), (hx + dx, hy + dy)
        bild.linie(round(a[0]), min(13, round(a[1])), round(e[0]), min(13, round(e[1])), FARBEN[k])
    if f >= OBEN:
        bild.rechteck(CX - 1, CY - 1, 3, 3, (255, 255, 230))
        for k in range(8):                              # die Spitzen funkeln
            if (f // 4 + k) % 4 == 0:
                _, _, ex, ey = ende_im_stern(k)
                bild.setze(round(ex), round(ey), (255, 255, 255))
    # die Maus
    mx = 11 - 6 * weich(f, GREIFT + 8, ZOG)
    froh = f >= OBEN
    maus(bild, mx, 13 - (huepft(f, 1, 7) if froh or ZOG + 4 <= f < ZOG + 18 else 0), f)
    # der Bär
    bx = 58 - 5 * weich(f, BAERKOMMT, BAERKOMMT + 22) + 5 * weich(f, NIEST - 14, NIEST - 5) - 5 * weich(f, NIEST - 3, NIEST)
    baerseit(bild, bx, 13 - (huepft(f, 1, 8) if froh else 0), f, links=True, zu_=NIEST - 14 <= f < NIEST + 8, froh=froh)
    if BAERKOMMT + 16 <= f < NIEST - 14:                # die Pfote zittert
        bild.rechteck(round(bx) - 9 + (f // 3) % 2, 8, 5, 2, (190, 114, 54))
        tropfen(bild, f, 51, 1, weit=-1)
    if NIEST <= f < NIEST + 12:                         # hatschi
        u = f - NIEST
        for k in range(7):
            bild.setze(47 - u * (1 + 0.2 * k), 7 + (k - 3) * (1 + u * 0.12), (235, 245, 255))
            bild.setze(46 - u * (1 + 0.2 * k), 7 + (k - 3) * (1 + u * 0.12), (235, 245, 255))
    if f >= OBEN + 10:
        herzen(bild, f, OBEN + 10, ((5, 4), (43, 4)), farbe=(255, 90, 140))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
