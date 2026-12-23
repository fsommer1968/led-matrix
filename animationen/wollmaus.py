"""Beim Fegen vor dem Fest schauen die Maus unter dem Sofa zwei Augen an, und heraus rollt eine Wollmaus, ganz aus grauem Staub. Sie muss niesen, und auf einmal sind es drei, die sich ängstlich aneinanderdrücken, da stellt die Maus den Besen weg und legt sich mitten auf sie drauf, denn weicher hat sie noch nie geschlafen."""
import math

from szene import szene
from _beiwerk import ausruf, frage, zzz
from _buehne import weich
from _form import oval
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer, zu
from _zutaten import puff

NAME = "wollmaus"
TITEL = "Die Wollmaus unter dem Sofa"
MODELL = "Opus 5.6"

WAND = (48, 74, 150)
WOLLE, WOLLE_H, WOLLE_D = (142, 128, 196), (206, 200, 236), (104, 94, 164)
SOFA, SOFA_H, SOFA_D = (230, 60, 90), (255, 120, 140), (160, 34, 76)
AUGEN, ROLLT, DA, NIEST, PLATZT, STELLT, SPRINGT, LIEGT, ENDE = 34, 58, 78, 96, 114, 140, 160, 172, 254
MX = 11


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (196, 124, 70), (120, 70, 50))


def sofa(b):
    b.rechteck(40, 12, 23, 2, (24, 26, 70))
    b.rechteck(41, 3, 21, 6, SOFA)
    b.rechteck(41, 3, 21, 1, SOFA_H)
    b.rechteck(51, 4, 1, 5, SOFA_D)
    b.rechteck(40, 8, 23, 4, SOFA)
    b.rechteck(43, 8, 17, 1, SOFA_H)
    b.rechteck(43, 11, 17, 1, SOFA_D)
    b.rechteck(38, 6, 4, 6, SOFA_H)
    b.rechteck(61, 6, 3, 6, SOFA_H)
    b.rechteck(39, 12, 2, 2, (120, 70, 50))
    b.rechteck(61, 12, 2, 2, (120, 70, 50))


def flausch(b, x, y, r, f, art="ruhig", versatz=0):
    """Wollmaus: runder Staubballen mit Ohren, unten auf Zeile y."""
    x, cy = round(x), round(y) - r
    for k in range(10):                                 # abstehende Fusseln
        w = 2 * math.pi * k / 10 + (0.15 if (f // 6) % 2 else 0)
        px, py = x + (r + 1) * math.cos(w), cy + (r + 1) * math.sin(w)
        if py <= y:
            b.setze(px, py, WOLLE_D)
    if r > 3:
        oval(b, x, y - 3.5, 4, 3.5, WOLLE)
        b.rechteck(x - 3, y, 7, 1, WOLLE)
    else:
        b.rechteck(x - 2, y - 4, 5, 5, WOLLE)
        b.rechteck(x - 3, y - 3, 7, 3, WOLLE)
    o = r - 0.5
    for s in (-1, 1):
        b.rechteck(round(x + s * o) - (1 if s < 0 else 0), round(cy - r), 2, 2, (226, 150, 226))
    a = 2 if r > 3 else 1
    ey = round(cy - 0.5)
    zu_ = art in ("zu", "schlaeft") or zu(f, 46, 8 + versatz)
    for s in (-1, 1):
        if zu_:
            b.rechteck(x + s * a - (0 if a == 1 else 0 if s > 0 else 1), ey + 1, 1 if a == 1 else 2, 1, (40, 30, 80))
        else:
            b.rechteck(x + s * a, ey, 1, 2 + (a == 2), (30, 20, 60))
            if a == 2:
                b.setze(x + s * a, ey, (255, 255, 255))
    b.setze(x, ey + 2 + (a == 2), (255, 150, 200))


def besen(b, x, y, schwung):
    for k in range(7):
        b.setze(x + 3 + (schwung if k > 3 else 0), y - 8 + k, (240, 190, 110))
    b.rechteck(x + 2 + schwung, y - 1, 3, 2, (255, 220, 90))


def extra(bild, f, leer):
    # die Wollmaus rollt hinter dem Sofa hervor
    if ROLLT <= f < PLATZT:
        q = weich(f, ROLLT, DA)
        art = "zu" if NIEST <= f < PLATZT else "ruhig"
        zittert = (f // 2) % 2 if f >= NIEST else 0
        hoch = round(1.5 * weich(f, NIEST, NIEST + 8)) if f >= NIEST else 0
        flausch(bild, 47 - 19 * q + zittert, 13 - hoch, 4, f, art)
    sofa(bild)
    if AUGEN <= f < ROLLT and not zu(f, 14, 4):
        for x in (44, 48):
            bild.rechteck(x, 12, 2, 1, (255, 255, 160))
    # Hatschi! und auf einmal sind es drei
    puff(bild, 27, 8, f - PLATZT, 14, (222, 222, 244), 9)
    if f >= PLATZT + 3:
        q = weich(f, PLATZT + 3, PLATZT + 12)
        zittert = (f // 3) % 2 if PLATZT + 14 < f < STELLT + 8 else 0
        for k, s in enumerate((-1, 1, 0)):
            flausch(bild, 25 + 8 * s * q + zittert, 13 - (round(2 * math.sin(math.pi * q)) if q < 1 else 0), 2.5, f, "schlaeft" if f >= LIEGT + 10 else "ruhig", 7 * k)
    # die Maus fegt
    if f < STELLT:
        fegt = 8 < f < AUGEN + 6
        s = round(1.4 * math.sin(f * 0.5)) if fegt else 0
        zurueck = 2 * weich(f, DA - 6, DA)
        maus(bild, MX - zurueck, 13, f)
        besen(bild, round(MX - zurueck), 13, s)
        if fegt:
            for k in range(3):                          # Staubflöckchen
                u = (f + 5 * k) % 15
                bild.setze(MX + 6 + u * 0.6, 12 - (u * (14 - u)) // 20, WOLLE_H)
        if AUGEN + 6 <= f < ROLLT:
            frage(bild, 11, 1, (255, 230, 100))
        elif DA - 6 <= f < DA + 14:
            ausruf(bild, 9, 1, (255, 90, 100))
    else:
        q = weich(f, STELLT, STELLT + 8)
        besen(bild, round(1 + 6 * (1 - q)), 13, 0)      # der Besen lehnt am Rand
        if f < SPRINGT:
            maus(bild, 9 + 1 * weich(f, STELLT + 6, SPRINGT - 4), 13, f)
        elif f < LIEGT:
            p = (f - SPRINGT) / (LIEGT - SPRINGT)
            maus(bild, 10 + 15 * p, 13 - 5 * p - 5 * math.sin(math.pi * p), f)
        else:
            atmet = (f // 14) % 2
            y = 8
            bild.rechteck(22, y - 1, 8, 2, (185, 188, 210))
            bild.rechteck(24, y - 2 - atmet, 4, 1 + atmet, (185, 188, 210))
            bild.rechteck(29, y - 2, 3, 3, (185, 188, 210))
            bild.rechteck(28, y - 3, 3, 1, (255, 60, 80))         # Schlafmütze
            bild.setze(27, y - 3, (255, 255, 255))
            bild.setze(30, y - 1, (40, 30, 80))
            bild.setze(32, y, (255, 120, 160))
            bild.setze(21, y, (255, 120, 160))
            if f >= LIEGT + 12:
                zzz(bild, f, 34, 3, (220, 228, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 204)
