"""Um Mitternacht freut sich die Schnecke so sehr über das Feuerwerk, dass sie ganz aus dem Häuschen ist, mit einem Satz springt sie heraus und tanzt durch den Schnee. Als sie müde zurückkommt, brennt im Häuschen Licht, und die Maus schaut heraus, da rückt sie ein Stück, und nun wohnen sie zu zweit darin."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import NACHT, draussen, huepft, scheibe, weich
from _figurinen import bogen
from _form import mal
from _manege import herzen
from _raffen import gerafft
from _stell import bluete
from _truhe import mausvorn

NAME = "aus_dem_haeuschen"
TITEL = "Ganz aus dem Häuschen"
MODELL = "Opus 5.6"

LEIB = ["...........w..w", "...........k..k", "...........f..f", "...........ffff", "..........fffff", "..........ffrff", ".........fffff.", ".ffffffffffff..", "fffffffffffff.."]
LF = {"f": (250, 206, 130), "k": (90, 60, 120), "w": (255, 255, 255), "r": (230, 80, 110)}
HAUS, HAUS_H = (240, 100, 60), (255, 190, 110)
KNALL1, KNALL2, RAUS, DRAUSSEN, MUEDE, STAUNT, REIN, DRIN, ENDE = 14, 34, 52, 66, 146, 170, 194, 208, 254
HX, HY = 17, 8                                          # Mitte des Häuschens


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for t, x, y, c in ((KNALL1, 50, 5, (255, 80, 90)), (KNALL2, 38, 4, (90, 200, 255)), (72, 29, 4, (255, 220, 70)), (94, 29, 5, (120, 240, 120)), (118, 29, 4, (255, 110, 220)), (212, 50, 4, (255, 220, 70)), (226, 60, 5, (255, 90, 110))):
        bluete(bild, f, t, x, y, c, NACHT, 4 if x == 29 else 5)


def leib(b, x, y, f, links=False, froh=False):
    z = list(LEIB)
    if f % 44 < 3:
        z[0] = "...........f..f"
    if froh and (f // 5) % 2:                           # sie streckt sich
        z[8] = ".ffffffffffff.."
    mal(b, x, y, z, LF, links)


def haeuschen(b, f, licht):
    scheibe(b, HX, HY, 5.4, HAUS)
    if licht <= 0:
        scheibe(b, HX, HY, 3.8, HAUS_H)
        scheibe(b, HX + 0.4, HY + 0.4, 2.6, HAUS)
        scheibe(b, HX + 1, HY + 0.6, 1.2, HAUS_H)
    else:                                               # innen brennt Licht
        scheibe(b, HX, HY, 4.2, HAUS_H)
        scheibe(b, HX, HY, 3.4, (255, 226, 90))


def extra(bild, f, leer):
    drin = f < RAUS or f >= DRIN
    if drin:                                            # Leib unter dem Häuschen, der Kopf schaut vorn heraus
        hopst = huepft(f, 1, 5) if KNALL1 + 6 < f < RAUS else 0
        leib(bild, HX + 5, 13, f, froh=hopst > 0)
    licht = f >= MUEDE + 6
    haeuschen(bild, f, 1 if licht else 0)
    if licht:
        mausvorn(bild, HX, HY + 3, f, froh=f >= DRIN)
    # draußen tanzt sie
    if RAUS <= f < DRIN:
        links = False
        if f < DRAUSSEN:
            x, y = bogen((f - RAUS) / (DRAUSSEN - RAUS), HX + 5, 13, 46, 13, 2)
        elif f < MUEDE:
            u = f - DRAUSSEN
            x = 47 + 3 * math.sin(u * 0.13)
            y = 13 - huepft(f, 3, 9)
            links = (u // 14) % 2 == 1
        elif f < REIN:
            x, y = 46 - 8 * weich(f, MUEDE, STAUNT), 13
            links = True
        else:
            x, y = bogen((f - REIN) / (DRIN - REIN), 38, 13, HX + 5, 13, 1)
            links = f < REIN + 10
        leib(bild, x, y, f, links=links, froh=True)
        if f >= DRIN - 5:
            haeuschen(bild, f, 1)
            mausvorn(bild, HX, HY + 3, f)
    if STAUNT <= f < REIN:
        ausruf(bild, 27, 1, (255, 230, 90))
    if f >= DRIN + 6:
        herzen(bild, f, DRIN + 6, ((33, 4),), farbe=(255, 90, 150))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
