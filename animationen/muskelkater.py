"""Der Bär hat sich fürs neue Jahr etwas vorgenommen und stemmt die Hantel auf und ab, bis der Mond am Himmel steht. Am nächsten Morgen kommt er nicht vom Fleck, denn an seinem Arm hängt ein Kater mit dicken Muskeln, der Muskelkater, da krault ihn die Maus unterm Kinn, und er wird kleiner und kleiner und schläft schnurrend ein."""
import math

from szene import szene
from _allerlei import sonne
from _beiwerk import BAER, BAERF, ausruf, herz, tropfen
from _buehne import huepft, scheibe, weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import mischen, zu
from _truhe import katersitzt
from _wundertuete import verkleinert
from _zutaten import puff, schlafkater, zett

NAME = "muskelkater"
TITEL = "Der Muskelkater"
MODELL = "Opus 5.6"

TAG, NACHT = (78, 132, 226), (24, 30, 100)
KATER = ["oo..o...o..oo", "oo..oo.oo..oo", "oo..ooooo..oo", "oo..okoko..oo", "oooowwnwwoooo", "oooooowooooo.", ".ooooooooooo.", "..oohhohhoo..", "...ooooooo...", "...ohhohho...", "....ooooo....", "....oo.oo...."]
KF = {"o": (255, 140, 40), "k": (20, 12, 36), "w": (255, 245, 230), "n": (255, 90, 130), "h": (255, 190, 100)}
HEBT = tuple(12 + 15 * k for k in range(5))
ABEND, NACHT_, MORGEN, WACH, ZIEHT, MAUS_DA, KRAULT, KLEIN, SCHLAEFT, FREI, ENDE = 62, 92, 104, 116, 126, 150, 158, 176, 190, 200, 256
BX, KX = 26, 43


def hinten(bild, f, leer):
    n = weich(f, ABEND, ABEND + 14) - weich(f, MORGEN - 6, MORGEN + 6)
    c = mischen(TAG, NACHT, round(6 * n) / 6)
    for b, q in ((bild, c), (leer, TAG)):
        b.rechteck(0, 0, 64, 14, q)
    if f < ABEND + 12 or f > MORGEN - 2:
        p = 1 - weich(f, ABEND - 4, ABEND + 10) if f < MORGEN - 4 else weich(f, MORGEN - 2, MORGEN + 12)
        sonne(bild, 7, 20 - 15 * p, f, r=2.6)
    if ABEND + 6 < f < MORGEN + 4:
        p = weich(f, ABEND + 6, ABEND + 20) - weich(f, MORGEN - 10, MORGEN + 2)
        scheibe(bild, 7, 20 - 15 * p, 3, (255, 240, 180))
        scheibe(bild, 9, 19 - 15 * p, 2.4, c)
        if n > 0.8:
            for x, y in ((18, 2), (47, 3), (57, 6)):
                bild.setze(x, y, (200, 206, 250))
    for b in (bild, leer):
        b.rechteck(0, 14, 64, 1, (228, 236, 252))
        b.rechteck(0, 15, 64, 1, (124, 142, 202))


def hantel(b, x, y):
    x, y = round(x), round(y)
    b.rechteck(x - 8, y, 17, 1, (220, 226, 246))
    for s in (-9, 8):
        b.rechteck(x + s, y - 1, 2, 3, (70, 60, 150))
        b.setze(x + s, y - 1, (150, 140, 230))


def extra(bild, f, leer):
    if f < NACHT_ + 14:                                 # er stemmt und stemmt
        z = list(BAER)
        h = 0
        for t in HEBT:
            h += weich(f, t, t + 5) - weich(f, t + 8, t + 13)
        muede = f > HEBT[-1] + 14
        if h > 0.3:
            z[2] = "bbnbbbbnbb"
            z[5] = ".bbkkkkbb."
        elif muede:
            z[2] = "bbnbbbbnbb"
        elif zu(f, 50, 8):
            z[2] = "bbnbbbbnbb"
        mal(bild, BX, 13, z, BAERF)
        hy = 12 - 11 * h if not muede else 12
        hantel(bild, BX, hy)
        for s, ax in ((-1, BX - 5), (1, BX + 4)):       # die Arme gehen mit
            y0, y1 = sorted((9, round(hy) + 1))
            bild.rechteck(ax + (s if h > 0.5 else 0), y0, 1, max(1, y1 - y0), BAERF["b"])
            bild.setze(ax + (s if h > 0.5 else 0), round(hy), BAERF["o"])
        if h > 0.5 or 20 < f < HEBT[-1] + 14:
            tropfen(bild, f, BX + 7, 5)
        if muede:
            zett(bild, f, BX + 8, 4, (200, 212, 255))
    else:                                               # am nächsten Morgen
        x = BX
        z = list(BAER)
        ruck = 0
        if ZIEHT <= f < KLEIN - 6:                      # er will los, doch der Kater hält ihn fest
            ruck = round(1.6 * abs(math.sin((f - ZIEHT) * 0.28)))
            z[2] = "bbnbbbbnbb"
            z[5] = ".bbkkkkbb." if ruck else ".bbbkkbbb."
        elif WACH <= f < ZIEHT:
            z[1], z[2], z[5] = "bbwbbbbwbb", "bbkbbbbkbb", ".bbbkkbbb."
        elif f >= FREI and (f // 9) % 2:
            z[2] = "bbnbbbbnbb"
        x -= ruck
        y = 13 - (huepft(f, 2, 9) if f > FREI + 6 else 0)
        mal(bild, x, y, z, {**BAERF, "w": (255, 255, 255)})
        if f < KLEIN:                                   # der Arm in der Pfote des Katers
            bild.rechteck(x + 4, 9, KX - 7 - x - 3, 2, BAERF["b"])
        # der Muskelkater
        p = 1 - 0.25 * weich(f, KRAULT + 6, KLEIN)
        if f < KLEIN:
            kz = list(KATER)
            if f >= KRAULT or zu(f, 40, 20):
                kz[3] = kz[3].replace("k", "o")
            if (f // 8) % 2 and f < KRAULT:             # er spannt die Muskeln an
                kz[4], kz[5] = "oooowwnwwoooo", "ooooowwwooooo"
            verkleinert(bild, lambda e, a, b: mal(e, a + 0.5, b, kz, KF), KX, 13, p)
        elif f < SCHLAEFT:                              # und auf einmal ist er ein ganz normaler Kater
            katersitzt(bild, KX, 13, f, augen="zu")
        else:
            schlafkater(bild, KX, 13, f, links=True)
            zett(bild, f, KX + 1, 5, (255, 255, 255))
        puff(bild, KX, 10, f - WACH + 12, 11, (255, 236, 200), r=7)
        puff(bild, KX, 9, f - KLEIN + 3, 10, (255, 236, 200), r=6)
        if WACH <= f < ZIEHT + 4:
            ausruf(bild, 17, 1)
    # die Maus krault ihn
    if f >= MAUS_DA - 20:
        mx = 72 - 18 * weich(f, MAUS_DA - 20, MAUS_DA) 
        krault = KRAULT <= f < SCHLAEFT
        maus(bild, mx - (1 if krault and (f // 3) % 2 else 0), 13 - ((f // 4) % 2 if f < MAUS_DA else 1 if krault and (f // 6) % 2 else 0), f, links=True, zu_=krault and (f // 10) % 2 == 0)
        if f >= KRAULT + 6:
            herz(bild, 55, 2 - (f // 10) % 2, gross=True)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
