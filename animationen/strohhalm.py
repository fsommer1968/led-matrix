"""Maus und Elefant trinken mit zwei Strohhalmen aus einem großen Glas Punsch, die Maus nippt nur, doch der Elefant zieht so kräftig, dass es das ganze Glas leert und die Maus durch ihren Halm hineinsaugt. Verdutzt sitzt sie unten im leeren Glas, da pustet er alles wieder zurück, und sie schwimmt oben auf der Zitronenscheibe."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import weich
from _fundus import elefant
from _gestalten import maus
from _pfad import pfad
from _raffen import gerafft
from _stell import zimmer
from _truhe import mausvorn

NAME = "strohhalm"
TITEL = "Zwei Strohhalme"
MODELL = "Opus 5.6"

WAND = (40, 48, 128)
GLAS, PUNSCH, PUNSCH_H, HALM = (170, 220, 255), (240, 50, 90), (255, 140, 160), (255, 255, 255)
GELB, GELB_H = (255, 220, 60), (255, 250, 190)
NIPPT, ZIEHT, LEER, SAUGT, PLUMPS, STAUNT, PUSTET, VOLL, ENDE = 12, 44, 84, 88, 112, 122, 146, 186, 254
GL, GR, VOLLSTAND = 22, 38, 5                           # Glas von Spalte bis Spalte, Zeile des Punschs
WEGHALM = [(12, 6), (15, 2), (22, 2), (26, 11)]          # Halm der Maus, vom Maul ins Glas


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (232, 160, 116), (156, 90, 96))


def stand(f):
    """Zeile, auf der der Punsch steht."""
    leer = 13.0
    if f < ZIEHT:
        return VOLLSTAND + 0.8 * weich(f, NIPPT, ZIEHT)
    if f < PUSTET:
        return VOLLSTAND + 0.8 + (leer - VOLLSTAND - 0.8) * weich(f, ZIEHT, LEER)
    return leer - (leer - VOLLSTAND - 2) * weich(f, PUSTET, VOLL)


def zitrone(b, x, y):
    b.rechteck(round(x) - 3, round(y), 7, 1, GELB_H)
    b.rechteck(round(x) - 2, round(y) + 1, 5, 1, GELB)


def halm(b, punkte):
    for (x0, y0), (x1, y1) in zip(punkte, punkte[1:]):
        n = max(abs(x1 - x0), abs(y1 - y0))
        for k in range(round(n) + 1):
            x, y = round(x0 + (x1 - x0) * k / n), round(y0 + (y1 - y0) * k / n)
            b.setze(x, y, HALM if (x + y) % 3 else (120, 230, 200))


def extra(bild, f, leer):
    s = stand(f)
    # der Punsch
    oben = round(s)
    if oben < 13:
        bild.rechteck(GL + 1, oben, GR - GL - 1, 13 - oben, PUNSCH)
        bild.rechteck(GL + 1, oben, GR - GL - 1, 1, PUNSCH_H)
    im_glas = PLUMPS <= f
    # die Zitronenscheibe schwimmt oben, zuletzt mit der Maus darauf
    wippt = round(0.6 * math.sin(f * 0.2)) if f > VOLL else 0
    zy = min(12, oben - 1) + (wippt if f > VOLL else 0)
    zx = 32 if f < PUSTET else 32 - 2 * weich(f, PUSTET, VOLL)
    if im_glas:
        x = zx
        y = zy - 1 if f >= PUSTET + 4 else 12 - max(0, 5 * (1 - (f - PLUMPS) / 6)) if f < PLUMPS + 6 else 12
        zitrone(bild, zx if f >= PUSTET - 6 else 32, zy)
        mausvorn(bild, x if f >= PUSTET - 6 else 29, round(y), f, schreck=f < STAUNT + 16, froh=f > VOLL)
    else:
        zitrone(bild, zx, zy)
    # Blasen beim Pusten
    if PUSTET <= f < VOLL:
        for k in range(4):
            u = (f + 5 * k) % 14
            y = 12 - u * 0.6
            if y > oben:
                bild.setze(33 + k % 3 + (u // 5) % 2, y, (255, 214, 224))
    # das Glas
    bild.rechteck(GL, 3, 1, 10, GLAS)
    bild.rechteck(GR, 3, 1, 10, GLAS)
    bild.rechteck(GL, 13, GR - GL + 1, 1, GLAS)
    # die Halme
    halm(bild, WEGHALM)
    halm(bild, [(35, 11), (39, 2), (45, 7)])
    # die Maus auf ihrem Päckchen
    bild.rechteck(3, 9, 10, 5, (70, 200, 120))
    bild.rechteck(7, 9, 2, 5, GELB)
    if f < SAUGT:
        zerrt = ZIEHT + 20 <= f and (f // 2) % 2
        maus(bild, 8 + zerrt, 8, f, zu_=NIPPT <= f < ZIEHT and (f // 8) % 2 == 0)
    elif f < PLUMPS:                                    # als Beule wandert sie durch den Halm
        u = (f - SAUGT) / (PLUMPS - SAUGT)
        x, y = pfad(u, [(0, *WEGHALM[0]), (0.25, *WEGHALM[1]), (0.55, *WEGHALM[2]), (1, 25, 8)])
        bild.rechteck(round(x) - 1, round(y) - 1, 4, 3, (185, 188, 210))
        bild.setze(round(x) + 1, round(y) - 1, (255, 120, 160))
        bild.setze(round(x) - 2, round(y), (255, 120, 160))
    # der Elefant
    voll = ZIEHT + 14 <= f < VOLL
    zittert = (f // 2) % 2 if PUSTET - 8 <= f < PUSTET else 0
    elefant(bild, 54 + zittert, 13, f, [(0, 0), (1.5, 1), (2, 0)], links=True, zu_=ZIEHT <= f < LEER or PUSTET <= f < VOLL, froh=f > VOLL)
    if voll:                                            # dicke Backe voller Punsch
        dick = 1.4 * (weich(f, ZIEHT + 14, LEER) - weich(f, PUSTET, VOLL)) + 0.4
        bild.kreis(49, 9, dick, (255, 150, 170))
    if STAUNT <= f < STAUNT + 20:
        ausruf(bild, 42, 0)
    if f > VOLL + 8:
        herz(bild, 45, (f // 12) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
