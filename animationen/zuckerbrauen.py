"""Der riesige Lebkuchen hat noch keine Augenbrauen, da wirft ihm die Maus zwei weiße Striche aus Zuckerguss ins Gesicht. Sie sitzen schräg, und er schaut so böse, dass sie erschrickt, sie dreht sie um, und nun schaut er ganz traurig. Da schiebt sie ihm die beiden Striche unter die Nase, und er hat einen Schnurrbart und lacht."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _form import oval, strich
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _schatulle import DUNKEL
from _setzkasten import herzchen
from _stell import zimmer, zu

NAME = "zuckerbrauen"
TITEL = "Zwei Striche Zuckerguss"
MODELL = "Opus 5.6"

WAND = (38, 44, 126)
TEIG, RAND, WEISS = (206, 124, 60), (255, 246, 232), (255, 255, 255)
KX, KY = 22, 7                                          # Mitte des Lebkuchens
WURF, BOESE, DREHT, TRAURIG, RUNTER, BART, ENDE = 30, 48, 98, 110, 148, 164, 244
# die Striche in jeder Stellung: je drei Punkte, bezogen auf die Mitte des Gesichts (links; rechts gespiegelt)
HAND = [(20, 6), (22, 6), (24, 6)]
STELL = {"boese": [(-9, -5), (-7, -4), (-4, -3)], "traurig": [(-9, -3), (-7, -4), (-4, -5)], "bart": [(-7, 2), (-4, 3), (-2, 2)]}


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (150, 90, 60), (100, 56, 50))


def striche(f):
    """Die Punkte beider Striche zum Zeitpunkt f."""
    beide = []
    for s in (-1, 1):
        def p(name):
            return [(KX - s * x if s > 0 else KX + x, KY + y) for x, y in STELL[name]]
        start = [(KX + x + (7 if s > 0 else 0), KY + y - 1) for x, y in HAND]
        t = 3 if s > 0 else 0
        for a, b, t0, t1 in ((start, p("boese"), WURF + t, BOESE), (p("boese"), p("traurig"), DREHT, TRAURIG), (p("traurig"), p("bart"), RUNTER, BART)):
            if f < t1 or t1 == BART:
                q = weich(f, t0, t1)
                hoch = 4 * math.sin(math.pi * q) if t1 == BOESE else 0
                weit = 9 * math.sin(math.pi * q) * s if t1 == BART else 0  # außen an den Augen vorbei
                beide.append([(x + (u - x) * q + weit, y + (v - y) * q - hoch) for (x, y), (u, v) in zip(a, b)])
                break
    return beide


def extra(bild, f, leer):
    boese, traurig, lacht = BOESE <= f < DREHT + 6, DREHT + 6 <= f < RUNTER + 8, f >= BART
    wackelt = (f // 2) % 2 if BOESE <= f < BOESE + 8 else 0
    kx = KX + wackelt
    oval(bild, kx, KY, 15.4, 7, TEIG)
    for k in range(120):                                # ein Strich Zuckerguss ringsum
        w = 2 * math.pi * k / 120
        bild.setze(kx + 13.4 * math.cos(w), KY + 6 * math.sin(w), RAND)
    for s in (-1, 1):
        ex = kx + s * 6
        if zu(f, 56, 16) or lacht and (f // 10) % 3 == 0:
            bild.rechteck(ex - 1, KY, 3, 1, DUNKEL)
        else:
            bild.rechteck(ex - 1, KY - 1, 3, 3, DUNKEL)
            bild.setze(ex + (0 if not lacht else 0), KY - 1, WEISS)
        oval(bild, kx + s * 9, KY + 2, 1, 0.6, (255, 110, 120))
    bild.rechteck(kx - 1, KY + 1, 2, 2, (255, 90, 90))  # Nase
    if boese:
        bild.rechteck(kx - 3, KY + 4, 6, 1, DUNKEL)
    elif traurig:
        bild.rechteck(kx - 2, KY + 3, 5, 1, DUNKEL)
        bild.setze(kx - 3, KY + 4, DUNKEL)
        bild.setze(kx + 3, KY + 4, DUNKEL)
        u = (f - DREHT) % 24                            # eine Träne
        if f >= TRAURIG and u < 12:
            bild.rechteck(kx - 6, KY + 2 + u // 4, 1, 2, (130, 210, 255))
    elif lacht:
        bild.rechteck(kx - 2, KY + 4, 5, 1, (150, 20, 60))
        bild.rechteck(kx - 1, KY + 5, 3, 1, (255, 130, 160))
    else:
        bild.rechteck(kx - 2, KY + 4, 4, 1, DUNKEL)
    if True:
        for p in striche(f):
            strich(bild, [(x + (wackelt if f >= BOESE else 0), y) for x, y in p], WEISS, 2)
    # die Maus wirft, erschrickt, hüpft und lacht
    x = wegpunkt(f, ((WURF, 58), (BOESE, 58), (BOESE + 8, 60), (DREHT - 24, 60), (DREHT - 6, 52)))
    hop = 3 if WURF <= f < WURF + 6 else huepft(f, 3, 10) if BOESE <= f < BOESE + 10 else 2 if DREHT <= f < DREHT + 8 or RUNTER <= f < RUNTER + 8 else huepft(f, 2, 9) if lacht else 0
    maus(bild, x, 13 - hop, f, links=True, schal=(255, 110, 170))
    if BOESE + 4 <= f < BOESE + 34:
        ausruf(bild, 58, 1)
    if f >= BART + 10:
        herzchen(bild, 48, 1 + (f // 10) % 2)
        herzchen(bild, 57, 2 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
