"""Die Maus saust mit dem Schlitten einen steilen weißen Berg hinunter, und es geht so weich wie noch nie. Da geht der Blick zurück, und der Berg ist der lange weiße Bart des Weihnachtsmanns, der im Sitzen eingeschlafen ist, er macht die Augen auf und lacht, und sie rodelt gleich noch einmal."""
import math

from szene import szene
from _buehne import weich
from _gestalten import maus
from _naehkaestchen import Welt
from _raffen import gerafft
from _setzkasten import herzchen, lupe
from _stell import mischen
from _zutaten import zett

NAME = "bartpiste"
TITEL = "Der weichste Berg"
MODELL = "Opus 5.6"

WAND, WEISS, SCHATTEN, ROT, HAUT = (52, 74, 170), (250, 250, 255), (190, 204, 244), (232, 36, 54), (250, 204, 168)
CX = 26                                                 # Mitte des Gesichts
TOP = 7                                                 # Zeile, in der der Bart beginnt
ZOOM, FERN, WACH, NOCH, UNTEN, ENDE = 92, 126, 152, 184, 224, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, WAND)


def rand(x):
    """Zeile der Bartkante an der Spalte x: rechts vom Gesicht fällt sie erst steil, dann flacher ab."""
    d = x - CX - 7
    return TOP + 8.2 * (1 - math.exp(-max(0, d) / 9.0)) if d >= 0 else TOP


def baue(f, wach, lacht, da):
    """Das ganze Zimmer; da = 0: nur der weiße Hang, bis 1 kommt alles andere aus der Wandfarbe hervor."""
    w = Welt(-20, -14, 110, 34, WAND)
    da = round(da * 5) / 5

    def c(farbe):
        return mischen(WAND, farbe, da)
    # Boden und Sessel
    w.rechteck(-20, 15, 110, 6, c((190, 116, 76)))
    w.rechteck(CX - 17, 4, 34, 11, c((120, 70, 190)))
    w.rechteck(CX - 15, 3, 30, 1, c((120, 70, 190)))
    # Mantel
    for y in range(8, 15):
        h = 11 + (y - 8) // 2
        w.rechteck(CX - h, y, 2 * h + 1, 1, c(ROT))
    # Bart als breiter Berg, der rechts bis auf den Boden läuft
    for x in range(CX - 9, 51):
        y = rand(x) if x > CX else TOP + max(0, (CX - 6 - x)) * 1.2
        y = round(y)
        y = min(y, 14)
        w.rechteck(x, y, 1, 15 - y, WEISS)
        if x > CX + 7 and (x + 2) % 7 < 2 and y < 13:
            w.rechteck(x, y + 2, 1, 1, SCHATTEN)
    # Gesicht und Mütze
    w.rechteck(CX - 5, 3, 11, 4, HAUT)
    w.rechteck(CX - 6, 5, 13, 3, WEISS)
    w.rechteck(CX - 4, 4, 9, 2, HAUT)
    k = (30, 18, 50)
    for s in (-1, 1):
        if lacht:
            w.setze(CX + 3 * s - 1, 5, k)
            w.setze(CX + 3 * s, 4, k)
            w.setze(CX + 3 * s + 1, 5, k)
        elif wach:
            w.rechteck(CX + 3 * s, 4, 1, 2, k)
        else:
            w.rechteck(CX + 3 * s - 1, 5, 3, 1, (110, 50, 70))
    w.rechteck(CX - 1, 5, 3, 2, (255, 120, 110))
    if lacht:
        w.rechteck(CX - 2, 8, 5, 2, (170, 30, 60))
    w.rechteck(CX - 6, 2, 13, 2, WEISS)
    w.rechteck(CX - 5, 1, 11, 1, ROT)
    w.rechteck(CX - 4, 0, 9, 1, ROT)
    w.rechteck(CX - 8, 1, 4, 1, ROT)
    w.rechteck(CX - 9, 2, 3, 3, WEISS)
    # Christbaum rechts im Zimmer
    for n, h in enumerate((0, 1, 2, 1, 2, 3, 2, 3, 4, 5)):
        w.rechteck(56 - h, 3 + n, 2 * h + 1, 1, c((0, 150, 74)))
    w.rechteck(55, 13, 3, 2, c((150, 84, 60)))
    for n, (dx, y, licht) in enumerate(((1, 5, (255, 80, 90)), (-2, 8, (255, 220, 70)), (2, 8, (255, 130, 220)), (-3, 11, (90, 200, 255)), (1, 11, (255, 150, 60)), (4, 12, (255, 80, 90)))):
        w.setze(56 + dx, y, c(licht if (f // 9 + n) % 3 else (255, 255, 255)))
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, -1)):
        w.setze(56 + dx, 3 + dy, c((255, 226, 90)))
    return w


def schlitten(b, x, y, neigung):
    """Roter Schlitten, schräg wie der Hang; (x, y) = Mitte der Kufe."""
    for k in range(-5, 7):
        yy = y + k * neigung
        b.setze(x + k, yy, (255, 200, 70))
        b.setze(x + k, yy - 1, (240, 50, 66))
    b.setze(x + 7, y + 6 * neigung - 1, (255, 200, 70))
    b.setze(x + 7, y + 6 * neigung - 2, (255, 200, 70))


def extra(bild, f, leer):
    q = weich(f, ZOOM, FERN)
    s = 4 - 3 * q                                       # vierfach nah, einfach fern
    lacht = f >= WACH + 6 and (f // 8) % 2 == 0 or f >= NOCH
    da = min(1, max(0, (q - 0.4) * 2.5))
    welt = baue(f, f >= WACH, lacht and f >= WACH + 6, da)
    # die Fahrt: nah am Bart hinunter, fern noch einmal
    t = min(1, max(0, (f - 4) / (ZOOM - 14)))
    wx = CX + 9 + 13 * (0.35 * t + 0.65 * t * t)
    if f >= WACH + 4:                                   # sie läuft den Bart hinauf und rodelt noch einmal
        wx = CX + 22 - 13 * weich(f, WACH + 4, NOCH - 4) + 13 * weich(f, NOCH, UNTEN)
    wy = rand(wx)
    mx = wx + 1.5 + (31.5 - wx - 1.5) * q
    my = wy - 0.6 + (7.5 - wy + 0.6) * q
    mx, my = round(mx * 4) / 4, round(my * 4) / 4
    lupe(bild, welt, mx, my, s, WAND)
    if s > 1.3:                                         # aus der Nähe ist der Hang ganz glatt
        for py in range(16):
            for px in range(64):
                ox, oy = mx + (px - 31.5) / s, my + (py - 7.5) / s
                if da < 1 and ox > CX + 6 and (ox >= 50.4 or oy >= 14.6) and oy >= rand(ox) - 0.4:
                    bild.px[py][px] = mischen(WEISS, bild.px[py][px], round(da * 5) / 5)
                elif CX + 6 < ox < 50.4 and oy < 14.6:
                    tief = oy - rand(ox) + 0.4
                    dahinter = welt.hole(math.floor(ox + 0.5), min(math.floor(oy + 0.5), round(rand(math.floor(ox + 0.5))) - 1))
                    bild.px[py][px] = WEISS if tief >= 0 else dahinter
                    if tief >= 0.8 and round(ox * 2) % 7 < 2 and tief < 1.2:
                        bild.px[py][px] = SCHATTEN
    sx, sy = 31.5 + (wx - mx) * s, 7.5 + (wy - my) * s
    neig = (rand(wx + 1.5) - rand(wx - 1.5)) / 3
    if s > 2.2:
        n = round(neig * 4) / 4
        for k in range(3):                              # Fahrtwind
            u = (f * 3 + 9 * k) % 24
            if f < ZOOM - 14:
                bild.rechteck(round(sx) - 12 - u, 1 + 3 * k, 5, 1, (130, 150, 226))
        schlitten(bild, round(sx), round(sy) - 1, n)
        maus(bild, round(sx), round(sy) - 3, f, schal=(255, 220, 80))
    else:                                               # von weitem winzig
        x, y = round(sx), round(sy) - 1
        bild.rechteck(x - 2, y, 5, 1, (240, 50, 66))
        bild.rechteck(x - 1, y - 2, 3, 2, (214, 218, 242))
        bild.setze(x - 1, y - 3, (255, 120, 160))
        bild.setze(x + 1, y - 3, (255, 120, 160))
        bild.setze(x + 1, y - 2, (18, 12, 34))
    if FERN <= f < WACH:
        zett(bild, f, 36, 3, (220, 210, 255))
    if f >= WACH + 10:
        herzchen(bild, 43, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 170)
