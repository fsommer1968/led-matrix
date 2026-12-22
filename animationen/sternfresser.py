"""Am Silvesterhimmel stehen die Sterne in einer Reihe, da klappt der hungrige Mond den Mund auf und frisst einen nach dem anderen, zwei kleine Wolkengespenster jagen ihn, doch als er den großen Stern verschluckt, fliehen sie vor ihm. Um Mitternacht bekommt er Schluckauf, und alle Sterne kommen als Feuerwerk wieder heraus."""
import math

from szene import szene
from _buehne import scheibe, weich
from _figurinen import stern
from _form import mal
from _raffen import gerafft
from _schwenk import flaeche
from _stell import zu
from _strahlen import strahlen

NAME = "sternfresser"
TITEL = "Der Mond frisst Sterne"
MODELL = "Opus 5.6"

NACHT, MOND, MOND_D = (18, 20, 84), (255, 226, 80), (226, 170, 50)
KLEIN = (17, 25, 33, 41)                                # Orte der kleinen Sterne
GROSS, REIHE = 53, 8
GEIST = ["..www..", ".wwwww.", "wwwwwww", "wWkwWkw", "wWWwWWw", "wwwwwww", "wwwwwww", "w.ww.ww"]
FARBEN = ((255, 150, 200), (120, 225, 235))
ANGST = (90, 120, 255)
GROSSER, JAGT, WEG, MITTE, HICKS, ENDE = 112, 122, 160, 178, 186, 254
RAUS = ((HICKS, 9, 5, 0), (HICKS + 12, 54, 5, 1), (HICKS + 24, 19, 9, 2), (HICKS + 36, 46, 9, 3), (HICKS + 48, 32, 4, 4))
BUNT = (((255, 240, 150), (255, 90, 120)), ((200, 250, 255), (90, 170, 255)), ((230, 255, 170), (90, 230, 130)), ((255, 210, 250), (220, 110, 255)), ((255, 250, 200), (255, 190, 50)))


def hinten(bild, f, leer):
    flaeche(leer, NACHT)
    flaeche(bild, NACHT)


def mond_x(f):
    if f < GROSSER:
        return -7 + (GROSS - 4 + 7) * f / GROSSER
    if f < JAGT:
        return GROSS - 4
    if f < WEG:
        return GROSS - 4 - 34 * weich(f, JAGT, WEG)
    return 15 + 17 * weich(f, WEG, MITTE)


def der_mond(b, f, x, y, auf, links):
    """Runder Mond von der Seite; auf = wie weit der Mund offen steht (0 bis 1)."""
    x = round(x)
    for py in range(-6, 7):
        for px in range(-6, 7):
            r = math.hypot(px, py)
            if r > 5.6:
                continue
            w = abs(math.atan2(py, -px if links else px))
            if w < auf * 0.85 and r > 0.8:
                continue
            b.setze(x + px, y + py, MOND_D if r > 4.7 and py > 1 else MOND)
    s = -1 if links else 1
    b.rechteck(round(x) + s, y - 4, 1, 2, (60, 40, 30))


def geist(b, f, x, y, farbe, links, angst):
    z = list(GEIST)
    if (f // 5) % 2:
        z[-1] = "ww.ww.w"
    c = ANGST if angst else farbe
    if angst:
        z[3], z[4], z[5] = "wwkwkww", "wwwwwww", "wkwkwkw"
    if angst and f > WEG - 14 and (f // 3) % 2:
        c = (235, 240, 255)
    mal(b, x, y, z, {"w": c, "W": (255, 255, 255), "k": (20, 20, 70)}, links=links)


def extra(bild, f, leer):
    x = mond_x(f)
    links = JAGT <= f < WEG
    # die Sterne in ihrer Reihe
    for k in KLEIN:
        if f < GROSSER * (k + 5) / (GROSS + 3):         # bis der Mund ihn erreicht
            stern(bild, k, REIHE, farbe=(255, 250, 200), gross=False)
    if x + 4 < GROSS and f < GROSSER:
        stern(bild, GROSS, REIHE, farbe=(255, 200, 60) if (f // 5) % 2 else (255, 240, 150))
    # die beiden Wolkengespenster
    for n in range(2):
        if f < GROSSER:
            gx = x - 13 - 10 * n - 12 * (1 - weich(f, 40, 96))
        elif f < JAGT:
            gx = x - 13 - 10 * n - 3 * weich(f, GROSSER + 3, JAGT)
        else:
            gx = GROSS - 20 - 10 * n - 62 * ((f - JAGT) / (WEG - JAGT))
        gy = 12 - round(1.2 * math.sin(f * 0.2 + 2 * n))
        if gx > -6 and f < WEG:
            geist(bild, f, gx, gy, FARBEN[n], f >= GROSSER, f >= GROSSER)
    # der Mond
    if f < MITTE:
        auf = abs(math.sin(f * math.pi / 11)) if f < GROSSER or f >= JAGT else 0.15
        if GROSSER <= f < JAGT and (f // 2) % 2:        # er leuchtet auf
            for k in range(8):
                w = k * math.pi / 4
                bild.setze(x + 7.5 * math.cos(w), REIHE + 7.5 * math.sin(w), (255, 250, 200))
        der_mond(bild, f, x, REIHE, auf, links)
    else:
        hickst = next((f - t for t, _x, _y, _n in RAUS if 0 <= f - t < 6), None)
        y = REIHE + 1 - (1 if hickst is not None and hickst < 3 else 0)
        scheibe(bild, 32, y, 5.4, MOND_D)
        scheibe(bild, 32, y - 0.5, 5, MOND)
        k = (60, 40, 30)
        for s in (-2, 2):
            if hickst is not None:
                bild.rechteck(32 + s - (1 if s < 0 else 0), y - 2, 2, 1, k)
            elif not zu(f, 30, 6):
                bild.rechteck(32 + s, y - 3, 1, 2, k)
        if hickst is not None:
            bild.rechteck(31, y + 1, 3, 3, (150, 50, 60))
        else:
            bild.rechteck(30, y + 1, 1, 1, k)
            bild.rechteck(31, y + 2, 3, 1, k)
            bild.rechteck(34, y + 1, 1, 1, k)
        for s in (-4, 3):                               # rote Backen
            bild.rechteck(32 + s, y, 2, 1, (255, 170, 90))
    for t, zx, zy, n in RAUS:                           # hicks – ein Stern nach dem anderen
        u = f - t
        if 0 <= u < 8:
            p = u / 8
            stern(bild, 32 + (zx - 32) * p, REIHE + 2 + (zy - REIHE - 2) * p, farbe=BUNT[n][1], gross=False)
        if n == 4 and u >= 8:
            strahlen(bild, f, t + 8, 32 - 23, 9, BUNT[4], 5, NACHT, 26)
            strahlen(bild, f, t + 8, 32 + 23, 9, BUNT[4], 5, NACHT, 26)
        elif n < 4:
            strahlen(bild, f, t + 8, zx, zy, BUNT[n], 5, NACHT, 28)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 226)
