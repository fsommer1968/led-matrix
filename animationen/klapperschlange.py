"""Die Mäuse feiern Silvester ohne Musik, da kommt eine lange Klapperschlange, und alle verstecken sich zitternd. Doch sie will nur mitfeiern und rasselt mit der Schwanzspitze den besten Takt der Nacht, und alle tanzen auf ihrem Rücken."""
import math

from szene import eff, szene
from _buehne import draussen, weich
from _stell import bluete, stell, zu

NAME = "klapperschlange"
TITEL = "Die Klapperschlange"
MODELL = "Opus 5.6"

HIMMEL = (26, 18, 88)
LEIB, LEIB_D, BAUCH, RASSEL, RASSEL_D = (255, 150, 60), (190, 60, 50), (255, 225, 150), (255, 235, 110), (190, 140, 50)
PAKET, BAND = (60, 110, 240), (255, 215, 60)
HUETE = [(255, 60, 90), (80, 230, 130), (90, 200, 255)]
START = [20, 31, 42]                                     # hier tanzen sie erst
VERSTECK = [2, 7, 12]                                   # hinter dem großen Paket
KOMMT, FLIEHEN, LIEGT, RASSELT, TRAUEN, TANZ, ENDE = 30, 38, 80, 90, 112, 152, 219


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def kopf_x(f):
    """Linkes Ende der Schlange (Schnauze)."""
    return 68 - 47 * weich(f, KOMMT, LIEGT)


def schlange(bild, f):
    if f < KOMMT:
        return
    x0 = round(kopf_x(f))
    kriecht = f < LIEGT
    tanzt = f >= RASSELT
    for k in range(6, 34):                              # der lange Leib mit Rautenmuster
        x = x0 + k
        w = 0
        if kriecht:
            w = round(0.7 * math.sin(k * 0.45 + f * 0.35))
        elif tanzt:
            w = round(0.7 * math.sin(k * 0.3 + f * 0.26))
        y = 11 + min(0, w)
        bild.rechteck(x, y, 1, 14 - y, LEIB)
        bild.setze(x, 13, BAUCH)
        if k % 7 in (1, 2):
            bild.rechteck(x, y, 1, 2, LEIB_D)
    nick = (f // 7) % 2 if tanzt else 0
    # Hals und Kopf, Blick nach links
    for k in range(5):
        bild.rechteck(x0 + 6 - k // 2, 11 - k + (nick if k > 2 else 0), 3, 2, LEIB)
    kx, ky = x0, 4 + nick
    bild.rechteck(kx, ky, 8, 4, LEIB)
    bild.rechteck(kx, ky + 3, 7, 1, BAUCH)
    if tanzt and (f // 14) % 3 == 2 or zu(f, 46):
        bild.rechteck(kx + 2, ky + 1, 2, 1, LEIB_D)
    else:
        bild.rechteck(kx + 2, ky, 2, 2, (255, 255, 255))
        bild.setze(kx + 2, ky + 1, (20, 10, 20))
    if tanzt:                                           # sie lacht, und der Partyhut sitzt schief
        bild.rechteck(kx + 1, ky + 3, 4, 1, (220, 40, 80))
    elif (f // 6) % 5 == 0:
        bild.rechteck(kx - 2, ky + 2, 2, 1, (255, 40, 80))
    bild.rechteck(kx + 5, ky - 1, 3, 1, HUETE[2])
    bild.rechteck(kx + 6, ky - 2, 2, 1, (255, 255, 255))
    bild.setze(kx + 7, ky - 3, HUETE[0])
    # die Schwanzspitze steht hoch und rasselt
    sx = x0 + 34
    w = (f // 2) % 2 * 2 - 1 if tanzt and (f // 12) % 3 != 2 else 0
    for k, y in enumerate(range(12, 7, -1)):
        bild.rechteck(sx + min(2, k), y, 2, 2, LEIB)
    for k, y in enumerate((7, 5, 3)):
        dx = w if k else 0
        bild.rechteck(sx + 1 + dx, y - 1, 4 - (k == 2), 2, RASSEL)
        bild.rechteck(sx + 1 + dx, y, 4 - (k == 2), 1, RASSEL_D)
    if w:
        for k in (-1, 1):
            bild.setze(sx + 3 + 4 * k, 3, (255, 255, 255))
            bild.setze(sx + 3 + 5 * k, 5, (255, 255, 255))


def paket(bild):
    bild.rechteck(0, 6, 15, 8, PAKET)
    bild.rechteck(6, 6, 3, 8, BAND)
    bild.rechteck(0, 8, 15, 1, BAND)
    bild.rechteck(4, 4, 3, 2, BAND)
    bild.rechteck(8, 4, 3, 2, BAND)


def hut(bild, x, y, n, links):
    """Partyhütchen über dem Mausekopf; y = Fußzeile der Maus."""
    x = round(x) + (-1 if links else 0)
    bild.rechteck(x - 1, round(y) - 6, 3, 1, HUETE[n])
    bild.setze(x, round(y) - 7, (255, 255, 255))


def maeuse(bild, f, vorn):
    for n in range(3):
        if f < FLIEHEN + 24:
            dahinter = f >= FLIEHEN + 14
            p = weich(f, FLIEHEN + 2 * n, FLIEHEN + 16)
            x = START[n] + (VERSTECK[n] - START[n]) * p
            y = 13 - (1 if f < KOMMT and (f // 9 + n) % 2 else 0)
            if 0 < p < 1:
                y -= round(4 * math.sin(math.pi * p))
            h = "geht" if 0 < p < 1 else "schreck" if KOMMT + 4 <= f else "steht"
            links = p > 0
        elif f < TRAUEN + 12 * n:                        # zitternd dahinter, nur die Ohren und Augen schauen hervor
            dahinter, x, y, h, links = True, VERSTECK[n] + (f // 2 + n) % 2 * (f < RASSELT + 12), 9, "schreck", False
        else:                                           # hopp, auf den Rücken
            t = TRAUEN + 12 * n
            p = min(1, (f - t) / 16)
            zx = 34 + 8 * n
            x = VERSTECK[n] + (zx - VERSTECK[n]) * p
            tanz = f >= TANZ
            hub = round(2 * abs(math.sin((f + 4 * n) * 0.22))) if tanz else 0
            y = 9 + p - 21 * p * (1 - p) - hub
            dahinter, h = p < 0.25, "steht"
            links = tanz and (f // 14 + n) % 2 == 1
        if dahinter == vorn:
            continue
        stell(bild, "maeuschen", x, y, h, f // 3, links)
        hut(bild, x, y, n, links)


def extra(bild, f, leer):
    for t, x, y, c in ((TANZ, 7, 2, (255, 90, 120)), (TANZ + 30, 7, 2, (90, 230, 255))):
        bluete(bild, f, t, x, y, c, HIMMEL, 4)
    maeuse(bild, f, False)
    paket(bild)
    schlange(bild, f)
    maeuse(bild, f, True)


bilder = szene("kammer", [], [eff("ausruf", KOMMT + 4, 14, 50, 1), eff("note", RASSELT + 6, 20, 48, 5), eff("note", TANZ + 24, 20, 20, 2), eff("herz", TANZ + 46, 28, 17, 2)], ende=ENDE, hinten=hinten, extra=extra)
