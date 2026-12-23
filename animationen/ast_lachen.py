"""Die Maus macht vor dem Bären Faxen, und er lacht sich einen Ast, der wächst ihm grün aus der Schulter, sie macht den Handstand, und er lacht sich noch einen auf der anderen Seite. Da kommen zwei Vögel geflogen und setzen sich darauf, und nun hält der Bär ganz still und schmunzelt nur noch."""
import math

from szene import szene
from _beiwerk import BAER, BAERF
from _buehne import draussen, huepft, weich
from _form import mal
from _gestalten import MAUS, MF, maus
from _pfad import pfad
from _raffen import gerafft
from _schelme import vogel
from _stell import zu
from _truhe import MAUSVORN, MVF
from _zutaten import notenflug

NAME = "ast_lachen"
TITEL = "Er lacht sich einen Ast"
MODELL = "Opus 5.6"

HIMMEL = (48, 66, 168)
AST, BLATT, BLATT_H = (214, 150, 96), (60, 200, 90), (170, 250, 130)
FAXEN, LACHT1, AST1, RUHE, STAND, LACHT2, AST2, AUS, VOGEL1, VOGEL2, WIEDER, ENDE = 14, 32, 40, 66, 74, 88, 94, 122, 136, 152, 190, 254
BX = 36
# Ast von der Schulter nach außen: Spalten von der Bärenmitte und Zeilen
WEG = ((5, 9), (6, 8), (7, 8), (8, 7), (9, 7), (10, 7), (11, 6), (12, 6), (13, 6), (14, 6), (15, 6))
BLAETTER = ((7, 6), (9, 5), (10, 9), (13, 8), (15, 5), (16, 7))


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def ast(b, s, p, zittert=0):
    """Ast an der Seite s, p = 0 bis 1 gewachsen, mit Blättern."""
    n = round(len(WEG) * p)
    for k, (dx, y) in enumerate(WEG[:n]):
        x = BX + s * dx - (1 if s > 0 else 0)
        b.setze(x, y + (zittert if k > 4 else 0), AST)
        if k < 4:
            b.setze(x, y + 1, AST)
    for k, (dx, y) in enumerate(BLAETTER):
        if dx <= 4 + n * 1.0:
            x = BX + s * dx - (1 if s > 0 else 0)
            y += zittert if dx > 9 else 0
            b.rechteck(x if s > 0 else x - 1, y, 2, 1, BLATT)
            b.setze(x, y - 1 if y < 7 else y + 1, BLATT_H)


def extra(bild, f, leer):
    lacht = LACHT1 <= f < RUHE or LACHT2 <= f < AUS
    prustet = WIEDER + 6 <= f < WIEDER + 40
    wackelt = (f // 2) % 2 if lacht else 0
    # die Äste
    p1 = weich(f, AST1, AST1 + 20)
    p2 = weich(f, AST2, AST2 + 20)
    z1 = wackelt if f < AST1 + 20 or f >= LACHT2 else 0
    if p1 > 0:
        ast(bild, 1, p1, -z1)
    if p2 > 0:
        ast(bild, -1, p2, -wackelt)
    # der Bär
    z = list(BAER)
    if lacht:
        z[2] = "bbnbbbbnbb"
        z[4], z[5] = ".bbkkkkbb.", ".bbkrrkbb." if (f // 4) % 2 else ".bbbkkbbb."
    elif f >= VOGEL2 + 14 and not prustet:              # er schmunzelt mit geschlossenen Augen
        if (f // 14) % 2:
            z[2] = "bbnbbbbnbb"
        z[5] = ".bbknnkbb."
    elif f >= VOGEL1:                                   # er schielt zum Vogel
        z[2] = "bbbkbbbbkb" if f < VOGEL2 else "bkbbbbkbbb"
    elif zu(f, 50, 10):
        z[2] = "bbnbbbbnbb"
    if prustet:                                         # er hält das Lachen zurück, dicke rote Backen
        z[2] = "bbnbbbbnbb"
        z[4] = ".rrnkknrr."
    mal(bild, BX, 13 - wackelt, z, {**BAERF, "r": (255, 110, 110)})
    if lacht:                                           # Lachtränen
        for s in (-1, 1):
            u = (f + 4 * (s > 0)) % 9
            bild.setze(BX - (1 if s > 0 else 0) + s * (5 + u // 2) + (1 if s > 0 else 0), 5 + (u * u) // 12, (160, 226, 255))
    # die Maus macht Faxen
    mx = 9
    if f < FAXEN:
        maus(bild, -6 + 15 * weich(f, 0, FAXEN), 13 - (f // 4) % 2, f)
    elif f < RUHE:                                      # Grimasse: Zunge heraus, große rote Nase
        z = list(MAUSVORN)
        y = 13 - huepft(f, 1, 5)
        mal(bild, mx + 0.5 + (f // 5) % 2, y, z, MVF)
        x = round(mx) + (f // 5) % 2
        bild.rechteck(x, y - 1, 1, 2, (255, 60, 90))
        for s in (-1, 1):                               # sie zieht an den Ohren
            bild.setze(x + 3 * s, y - 4 - (f // 5) % 2, (255, 120, 160))
            bild.setze(x + 4 * s, y - 5 - (f // 5) % 2, (255, 120, 160))
    elif f < STAND:
        maus(bild, mx, 13, f)
    elif f < AUS:                                       # Handstand
        u = f - STAND
        z = MAUS[::-1]
        mal(bild, mx + round(math.sin(f * 0.4)), 13 - (2 if u < 5 else 0), z, MF)
    elif WIEDER <= f < WIEDER + 40:                     # noch einmal die Grimasse
        z = list(MAUSVORN)
        mal(bild, mx + 0.5, 13 - huepft(f, 1, 5), z, MVF)
        bild.rechteck(mx, 12 - huepft(f, 1, 5), 1, 2, (255, 60, 90))
    else:
        maus(bild, mx, 13, f, zu_=f > WIEDER and (f // 9) % 2 == 0)
    # die Vögel setzen sich darauf
    for t, s, x0, farbe in ((VOGEL1, 1, 70, (255, 90, 90)), (VOGEL2, -1, -8, (90, 200, 255))):
        if f >= t:
            zx = BX + s * 13 - (1 if s > 0 else 0)
            x, y = pfad(f, ((t, x0, 6), (t + 14, zx + 3 * s, 5), (t + 18, zx, 5)))
            sitzt = f >= t + 18
            if not sitzt:
                y -= (f // 2) % 2
            vogel(bild, x, y, f, links=s > 0, farbe=farbe, bauch=(255, 230, 150), versatz=6 * (s > 0))
            if not sitzt and (f // 2) % 2:
                bild.rechteck(round(x) - 1, round(y) - 5, 2, 1, farbe)
    for k in range(3):
        for s in (-1, 1):
            u = (f - VOGEL2 - 26 - 18 * k - 9 * (s > 0)) / 22
            if 0 <= u <= 1 and f < WIEDER + 4:
                notenflug(bild, u, BX + s * 19, 3, BX + s * 24, (255, 235, 120), hoch=2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
