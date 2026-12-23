"""Der Mond scheint so hell, dass man vom Feuerwerk kaum etwas sieht. Da entdeckt die Maus, dass eine Schnur von ihm herunterhängt wie von einer Lampe, sie springt daran, klick, und der Mond ist aus. Nun strahlen die Raketen, und danach zieht sie noch einmal, klick, und er lacht wieder."""
import math

from basis import mischen
from szene import szene
from _beiwerk import ausruf, herz
from _buehne import scheibe, weich
from _gestalten import huepft, maus
from _raffen import gerafft
from _sammelsurium import mond
from _strahlen import strahlen

NAME = "mondschnur"
TITEL = "Der Mond hat eine Schnur"
MODELL = "Opus 5.6"

HELL, DUNKEL = (112, 132, 206), (10, 14, 58)
SCHNEE_H, SCHNEE_D = (240, 244, 255), (90, 104, 164)
MX, MY, MR = 13, 4, 4.3                                   # der Mond
SX = 17                                                 # die Schnur
AUS, AN, ENDE = 92, 214, 254
FEUER = ((34, 4, (255, 90, 110)), (54, 5, (90, 200, 255)), (44, 4, (255, 215, 70)), (35, 5, (120, 240, 140)), (56, 4, (240, 120, 255)))


def hell(f):
    return not AUS <= f < AN


def hinten(bild, f, leer):
    for b, h in ((bild, hell(f)), (leer, True)):
        b.rechteck(0, 0, 64, 14, HELL if h else DUNKEL)
        b.rechteck(0, 14, 64, 1, SCHNEE_H if h else SCHNEE_D)
        b.rechteck(0, 15, 64, 1, (176, 190, 232) if h else (54, 64, 120))


def extra(bild, f, leer):
    grund = HELL if hell(f) else DUNKEL
    # das Feuerwerk: im Hellen nur blasse Schemen, im Dunkeln leuchtend
    zeiten = [(12, 0), (34, 1), (58, 2)] + [(AUS + 8 + 17 * k, k % 5) for k in range(6)]
    for t, k in zeiten:
        x, y, c = FEUER[k]
        if hell(f):
            if t < AUS:
                blass = mischen(HELL, c, 0.3)
                strahlen(bild, f, t, x, y, (blass, blass), r=5, grund=HELL, dauer=30)
                if 0 <= f - t < 12:
                    bild.rechteck(x - 1, y - 1, 3, 3, blass)
        elif t >= AUS:
            strahlen(bild, f, t, x, y, ((255, 250, 220), c), r=5, grund=DUNKEL, dauer=34)
    # der Mond mit der Lampenschnur
    zug = 0
    for t in (AUS, AN):
        if t - 8 <= f < t + 6:
            zug = 2 if f < t + 2 else 1
    if hell(f):
        mond(bild, MX, MY, MR, f, blick=1, mund="froh")
    else:                                               # ausgeschaltet: grau, die Augen zu
        scheibe(bild, MX, MY, MR, (74, 84, 142))
        bild.rechteck(MX - 2, MY - 1, 2, 1, (24, 28, 80))
        bild.rechteck(MX + 2, MY - 1, 2, 1, (24, 28, 80))
        bild.rechteck(MX, MY + 2, 3, 1, (24, 28, 80))
        bild.setze(MX - 1, MY + 1, (24, 28, 80))
        bild.setze(MX + 3, MY + 1, (24, 28, 80))
    unten = 11 + min(1, zug)
    schwingt = round(0.8 * math.sin(f / 9)) if zug == 0 else 0
    for y in range(7, unten + 1):
        bild.setze(SX + (schwingt if y > 8 else 0), y, (255, 255, 255) if hell(f) else (170, 184, 232))
    bild.rechteck(SX + schwingt, unten, 2, 2, (255, 214, 80))
    # die Maus schaut, entdeckt die Schnur, springt, schaut wieder
    if f < 74:
        x, hoch, links = 26, 0, 52 <= f
    elif f < AUS + 6:
        x, links = 26 - 4 * weich(f, 74, AUS - 10), True
        hoch = 1.6 * math.sin(min(1, max(0, (f - AUS + 14) / 20)) * math.pi)
    elif f < AN - 22:
        x, links = 22 + 3 * weich(f, AUS + 6, AUS + 20), False
        hoch = huepft(f, 1, 10) if f > AUS + 24 else 0
    else:
        x, links = 25 - 3 * weich(f, AN - 22, AN - 12) + 4 * weich(f, AN + 6, AN + 20), f < AN + 20
        hoch = 1.6 * math.sin(min(1, max(0, (f - AN + 14) / 20)) * math.pi)
    maus(bild, x, 13 - round(hoch), f, links=links, zu_=AUS + 24 < f < AN - 24 and (f // 10) % 2 == 0)
    if 54 <= f < 74:
        ausruf(bild, 26, 2)
    if f >= AN + 12:
        herz(bild, 34, 5 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
