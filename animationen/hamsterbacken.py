"""Der Hamster sammelt Nüsse für den Winter und stopft sich eine nach der anderen in die Backen, bis sein Kopf doppelt so breit ist. Da passt er nicht mehr durch die Tür in seinen Hügel, er stößt links und rechts an, zwei Mäuse drücken ihm auf die Backen, und plopp, regnet es Nüsse, und jeder bekommt welche."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, huepft, weich
from _figurinen import bogen
from _fundgrube import hamster, nuss
from _gestalten import maus
from _kramladen import benommen
from _raffen import gerafft

NAME = "hamsterbacken"
TITEL = "Die Backen voller Nüsse"
MODELL = "Opus 5.6"

HIMMEL = (56, 84, 184)
WEISS, KANTE = (246, 250, 255), (178, 196, 244)
FRISST = tuple(16 + 12 * k for k in range(6))           # hier nimmt er eine Nuss
GEHT, STOESST, TRAURIG, HILFE, DRUECKT, PLOPP, FALLEN, HEIM, DRIN, ENDE = 90, 112, 140, 146, 168, 176, 200, 212, 230, 254
HX, TUER, PLATZ = 20, 50, 30
# wo die Nüsse landen: vier links, zwei rechts neben der Tür
LANDEN = ((2, 12), (62, 12), (6, 12), (10, 12), (62, 8), (4, 8))


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for x, y in ((14, 2), (33, 1)):
        bild.setze(x, y, (170, 186, 246))


def huegel(b, licht):
    """Schneehügel mit Tür; das Loch wird extra gezeichnet."""
    for x in range(38, 64):
        h = round(12 * math.sqrt(max(0, 1 - ((x - 51) / 14) ** 2)))
        b.rechteck(x, 14 - h, 1, h, WEISS)
        if h:
            b.setze(x, 14 - h, (255, 255, 255))
    b.rechteck(TUER - 4, 5, 9, 9, KANTE)
    loch(b, licht)


def loch(b, licht):
    b.rechteck(TUER - 3, 6, 7, 8, (255, 214, 110) if licht else (84, 60, 130))


def extra(bild, f, leer):
    voll = 3 * weich(f, FRISST[0], FRISST[-1] + 8) if f < PLOPP else 0
    if f < GEHT:
        x = HX
    elif f < STOESST:
        x = HX + (TUER - 11 - HX) * weich(f, GEHT, STOESST)
    elif f < TRAURIG:                                   # dreimal stößt er mit den Backen an
        u = (f - STOESST) % 9
        x = TUER - 11 + (0 if u < 5 else -2 * math.sin(math.pi * (u - 5) / 4))
    elif f < HEIM:
        x = TUER - 11 + (PLATZ - TUER + 11) * weich(f, TRAURIG, HILFE)
    else:
        x = PLATZ + (TUER - PLATZ) * weich(f, HEIM, DRIN)
    huegel(bild, f >= HEIM)
    # der Haufen Nüsse links
    rest = sum(f < t + 5 for t in FRISST)
    for k, (nx, ny) in enumerate(((3, 12), (7, 12), (11, 12), (5, 9), (9, 9), (7, 6))):
        if k < rest:
            nuss(bild, nx, ny)
    # der Hamster
    geht = GEHT <= f < STOESST or HEIM <= f < DRIN
    y = 13 - ((f // 3) % 2 if geht else 0)
    if f > DRIN + 4:
        y = 13 - huepft(f, 1, 7)
    hamster(bild, x, y, f, voll, zu_=DRUECKT <= f < PLOPP + 8 or f > DRIN + 4 and (f // 10) % 2 == 0, kaut=any(t + 5 <= f < t + 11 for t in FRISST))
    for k, t in enumerate(FRISST):                      # die Nuss wandert ins Maul
        if t <= f < t + 5:
            nx, ny = ((7, 6), (9, 9), (5, 9), (11, 12), (7, 12), (3, 12))[k]
            nuss(bild, *bogen((f - t) / 5, nx, ny, HX - 5 - voll, 10, 0.6))
    if STOESST + 4 <= f < TRAURIG:
        benommen(bild, f, round(x), 3, weit=4)
    # zwei Mäuse helfen, sie drücken von beiden Seiten
    if f >= HILFE - 8:
        weit = 6 + voll * 2 - (2 if DRUECKT <= f < PLOPP and (f // 2) % 2 else 0)
        for n, s in enumerate((-1, 1)):
            start = -6 if s < 0 else 70
            mx = start + (PLATZ + s * weit - start) * weich(f, HILFE - 8, DRUECKT)
            if f >= PLOPP:
                mx = PLATZ + s * 11 + (27 - 11) * (n * weich(f, FALLEN, HEIM - 2))  # die rechte macht die Tür frei
            geht_m = f < DRUECKT or n and FALLEN <= f < HEIM
            my = 13 - ((f // 3) % 2 if geht_m else huepft(f + 4 * n, 2, 7) if f > FALLEN else 0)
            maus(bild, mx, my, f, links=bool(n) and not FALLEN <= f < HEIM, zu_=DRUECKT <= f < PLOPP or f > DRIN and (f // 9) % 2 == n)
    # plopp, die Nüsse spritzen hoch und fallen herunter
    if f >= PLOPP:
        for k, (lx, ly) in enumerate(LANDEN):
            u = (f - PLOPP - k) / 20
            if 0 <= u < 1:
                nx, ny = bogen(u, PLATZ, 4, lx, ly, 7)
                if ny > -2:
                    nuss(bild, nx, ny)
            elif u >= 1:
                nuss(bild, lx, ly)
    if TRAURIG + 2 <= f < HILFE + 12:
        ausruf(bild, PLATZ, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 240)
