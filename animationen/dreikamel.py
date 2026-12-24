"""Die Maus mit der Krone will zur Krippe, doch der Weg ist weit, und sie hat kein Reittier. Da kippt die große 3 vom Türchen um, und die beiden Bögen sind zwei Höcker, sie bekommt Beine, Hals und Kopf und ist ein Kamel, und die Maus reitet zwischen den Höckern dem Stern entgegen."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _figurinen import bogen, stern
from _form import mal
from _gestalten import huepft, maus
from _krimskrams import dreh, schneestaub
from _raffen import gerafft
from _schwenk import Blick
from _stell import mischen
from _setzkasten import herzchen, nacht, tuerchen

NAME = "dreikamel"
TITEL = "Die Drei mit zwei Höckern"
MODELL = "Opus 5.6"

DREI = ["yyyyyy..", "yyyyyyy.", "....yyyy", ".....yyy", "....yyy.", "..yyyy..", "....yyy.", ".....yyy", "....yyyy", "yyyyyyy.", "yyyyyy.."]
KAMEL = ["...........ccc..", "...........ckccc", "...........ccccn", "...........cc...", "..cc...cc..cc...", ".cccc.cccc.cc...", "ccccccccccccc...", "ccccccccccccc...", "cccccccccccc....", "cc.cc...cc.cc...", "cc.cc...cc.cc...", "dd.dd...dd.dd..."]
FB = {"y": (255, 214, 60), "x": (142, 20, 48), "c": (244, 180, 96), "k": (30, 16, 34), "n": (150, 80, 60), "d": (180, 110, 70)}
STERNE = ((2, 2), (33, 1), (38, 4))
TX, KX = 18.5, 40                                       # die 3 auf dem Türchen, das Kamel im Schnee
SEUFZT, RUCK, LOS, LIEGT, FELL, BEINE, HALS, KOPF, LAUF, SPRUNG, SITZT, REITET, DA, ENDE = 20, 38, 50, 72, 74, 82, 90, 98, 108, 130, 146, 152, 214, 254


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def stall(b, x):
    """Kleiner Stall mit Krippe, 23 breit; x = Mitte."""
    for k in range(3):
        b.rechteck(x - 6 - 3 * k, 5 + k, 13 + 6 * k, 1, (214, 118, 70))
    b.rechteck(x - 10, 8, 21, 6, (96, 66, 120))
    for d in (-11, 10):
        b.rechteck(x + d, 8, 2, 6, (190, 104, 66))
    b.rechteck(x - 4, 10, 9, 1, (255, 224, 110))        # Stroh, darauf ein kleines Gesicht
    b.rechteck(x - 1, 9, 3, 2, (255, 214, 180))
    b.rechteck(x - 4, 11, 9, 2, (214, 130, 70))
    b.setze(x - 3, 13, (214, 130, 70))
    b.setze(x + 3, 13, (214, 130, 70))


def reiterin(b, x, y, f, links=False):
    maus(b, x, y, f, links=links, schal=(230, 90, 220))
    x = round(x)
    b.rechteck(x - 1, round(y) - 5, 3, 1, FB["y"])
    b.setze(x - 1, round(y) - 6, FB["y"])
    b.setze(x + 1, round(y) - 6, FB["y"])


def extra(bild, f, leer):
    q = weich(f, REITET + 8, DA)
    welt = Blick(bild, 56 * q)
    # der Stern zieht mit und bleibt am Ende über dem Stall stehen
    sx = 57 - 7 * q
    if (f // 10) % 2:
        for d in (-4, 4):
            bild.setze(sx + d, 3, (255, 240, 160))
    stall(welt, 106)
    stern(bild, sx, 2)
    tuerchen(welt, 10, 27)
    if f >= LOS:
        dreh(welt, TX, 7, [z.replace("y", "x") for z in DREI], FB, 0)
    # aus der 3 wird ein Kamel
    gang = REITET + 8 < f < DA
    kx = KX + 31 * weich(f, REITET + 4, DA) if f >= REITET else KX
    if f < LOS:
        dreh(welt, TX + ((f // 2) % 2 if f >= RUCK else 0), 7, DREI, FB, 0)
    elif f < FELL:
        p = min(1, (f - LOS) / (LIEGT - LOS))
        x, y = bogen(p, TX, 7, KX, 9.5, 0.8)
        dreh(welt, x if p < 1 else KX, y if p < 1 else 9.5, DREI, {"y": mischen(FB["y"], FB["c"], round(p * 4) / 4)}, -round(p * 8) / 8 * math.pi / 2)
        schneestaub(welt, KX, 13, f - LIEGT, 6)
    else:
        z = list(KAMEL)
        if f < KOPF:
            z[0:3] = ["." * 16, "." * 16, "...........cc..." if f >= HALS + 4 else "." * 16]
        if f < HALS:
            z[3] = "." * 16
            z[4:8] = ["..cc...cc......", ".cccc.cccc......", "ccccccccccc.....", "ccccccccccc....."]
        if f < BEINE:                                   # noch die beiden Beine der 3
            z[8:12] = ["ccc.ccc.ccc.....", "cc...c...cc.....", "cc.......cc.....", "cc.......cc....."]
        elif gang and (f // 5) % 2:
            z[9:12] = [".cccc...cccc....", "..cc.....cc.....", "..dd.....dd....."]
        if f >= KOPF and f % 50 in (20, 21, 22):
            z[1] = z[1].replace("k", "c")
        if f >= SITZT:                                  # die Maus sitzt zwischen den Höckern, die Beine dahinter
            reiterin(welt, kx + 0.5, 6, f)
        mal(welt, kx + 2.5, 13, z, FB)
        welt.setze(kx - 6, 7 + (f // 8) % 2, FB["d"]) if f >= KOPF else None
    # die Maus: seufzt, staunt, läuft von hinten heran und springt auf
    if f < SPRUNG:
        x = 4 + 20 * weich(f, LAUF, SPRUNG - 2)
        reiterin(welt, x, 13 - (huepft(f, 2, 9) if SEUFZT <= f < SEUFZT + 18 else 0), f)
        if KOPF <= f < KOPF + 14:
            ausruf(bild, 4, 1)
    elif f < SITZT:
        x, y = bogen((f - SPRUNG) / (SITZT - SPRUNG), 24, 13, KX + 0.5, 7, 1.2)
        reiterin(welt, x, max(6, y), f)
    if f >= DA + 6:
        herzchen(bild, 32, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
