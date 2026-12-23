"""Der Storch wartet an der Haltestelle auf den Bus, die Sonne geht auf und unter und wieder auf, und er steht sich die langen Beine in den Bauch, bis er flach im Schnee sitzt. Endlich kommt der Bus und fährt einfach vorbei, da springen ihm die Beine wieder heraus, er rennt hinterher, und nun schaut er oben aus der Luke heraus."""
import math

from szene import szene
from _allerlei import sonne
from _beiwerk import ausruf
from _buehne import scheibe, weich
from _flohmarkt import strecke, tanne
from _form import mal
from _raffen import gerafft
from _stell import mischen, zu

NAME = "beine_im_bauch"
TITEL = "Er steht sich die Beine in den Bauch"
MODELL = "Opus 5.6"

TAG, NACHT = (76, 140, 236), (24, 30, 100)
STORCH = [".....www....", ".....wkw....", ".....wwwrrrr", "......w.....", ".....ww.....", "wwwwwww.....", "dwwwwww.....", ".ddwwww....."]
SF = {"w": (255, 255, 255), "k": (20, 16, 40), "r": (255, 70, 60), "d": (50, 44, 100)}
BUS = ["rrrrrrrrrrrrrrrrrr.", "rrrrrrrrrrrrrrrrrrr", "rffrffrffrffrrfffrr", "rffrffrffrffrrfffrr", "rffrffrffrffrrfffrr", "yyyyyyyyyyyyyyyyyyy", "rrrrrrrrrrrrrrrrrrg", "rrrrrrrrrrrrrrrrrrr"]
BF = {"r": (240, 60, 70), "f": (190, 236, 255), "y": (255, 225, 110), "g": (255, 250, 190)}
ABEND1, MORGEN2, ABEND2, MORGEN3, BUSDA, VORBEI, RENNT, WEG, FAHRT, ENDE = 42, 72, 98, 122, 134, 164, 172, 192, 194, 256
SX = 31


def tag(f):
    n = weich(f, ABEND1, ABEND1 + 10) - weich(f, MORGEN2, MORGEN2 + 10) + weich(f, ABEND2, ABEND2 + 8) - weich(f, MORGEN3, MORGEN3 + 10)
    return 1 - round(6 * n) / 6


def auf(f, a, b):
    """0 = unter dem Horizont, 1 = oben am Himmel."""
    return weich(f, a, a + 14) - weich(f, b, b + 12)


def hinten(bild, f, leer):
    c = mischen(NACHT, TAG, tag(f))
    for b, q in ((bild, c), (leer, TAG)):
        b.rechteck(0, 0, 64, 14, q)
    # Sonne und Mond gehen links auf und unter
    for a, b in ((-40, ABEND1 - 6), (MORGEN2 - 2, ABEND2 - 6), (MORGEN3 - 2, 400)):
        p = auf(f, a, b)
        if p > 0 and f < WEG + 2:
            sonne(bild, 9, 20 - 15 * p, f, r=2.6)
    for a, b in ((ABEND1 + 4, MORGEN2 - 4), (ABEND2 + 4, MORGEN3 - 6)):
        p = auf(f, a, b)
        if p > 0:
            scheibe(bild, 9, 20 - 15 * p, 3, (255, 240, 180))
            scheibe(bild, 11, 19 - 15 * p, 2.4, c)
    for b in (bild, leer):
        b.rechteck(0, 14, 64, 1, (228, 236, 252))
        b.rechteck(0, 15, 64, 1, (124, 142, 202))


def schild(b, x):
    """Haltestelle: gelbe Scheibe mit grünem Rand an der Stange."""
    b.rechteck(x, 7, 1, 7, (200, 206, 232))
    mal(b, x + 0.5, 7, ["..ggg..", ".gyyyg.", "gyyyyyg", "gyrrryg", "gyrrryg", ".gyyyg.", "..ggg.."], {"g": (30, 150, 80), "y": (255, 230, 80), "r": (240, 60, 70)})


def bus(b, x, f, storch=False):
    x = round(x)
    y = 12 - (f // 4) % 2
    if storch:                                          # er schaut oben aus der Luke
        z = [r for r in STORCH[:5]]
        if zu(f, 40, 12) or (f // 12) % 3 == 0:
            z[1] = ".....www...."
        mal(b, x - 1, 4, z, SF)
    mal(b, x, y, BUS, BF)
    # die Maus sitzt am Steuer
    b.rechteck(x + 6, y - 4, 2, 2, (196, 200, 226))
    b.setze(x + 5, y - 5, (255, 120, 160))
    b.setze(x + 7, y - 4, (18, 12, 34))
    for wx in (-6, 5):
        b.rechteck(x + wx - 1, 11, 3, 3, (40, 36, 70))
        b.setze(x + wx, 12, (220, 226, 246) if (f // 3) % 2 else (150, 160, 200))


def storch(b, x, lang, f, rennt=False, zu_=False):
    """Storch mit Beinen, die lang Zeilen messen; der Rest steckt im Bauch."""
    x, lang = round(x), max(0, round(lang))
    z = list(STORCH)
    if zu_ or zu(f, 48, 12):
        z[1] = ".....www...."
    for k in range(lang):
        y = 14 - lang + k
        s = 0
        if rennt:
            s = round(2.4 * math.sin(f * 0.9) * (k + 1) / lang)
        b.setze(x - 2 + s, y, SF["r"])
        b.setze(x - s, y, SF["r"])
    mal(b, x, 13 - lang, z, SF)


def extra(bild, f, leer):
    if f < WEG + 2:
        schild(bild, 19)
        if BUSDA <= f < VORBEI + 2:                     # der Bus braust einfach vorbei
            bus(bild, -12 + 96 * (f - BUSDA) / (VORBEI - BUSDA), f)
            for k in range(3):
                bild.setze(-24 + 96 * (f - BUSDA) / (VORBEI - BUSDA) - 3 * k, 13 - (f + k) % 3, (255, 255, 255))
        lang = 5 - 2 * weich(f, 18, 40) - 2 * weich(f, ABEND1 + 10, MORGEN2) - weich(f, MORGEN2 + 12, ABEND2 - 4)
        x = SX
        if f >= RENNT - 4:
            lang = 5 * weich(f, RENNT - 4, RENNT + 1)
            x = SX + 46 * max(0, (f - RENNT - 3) / (WEG - RENNT - 3)) ** 1.3
        muede = ABEND1 + 6 < f < MORGEN2 + 4 or ABEND2 + 4 < f < MORGEN3 + 2
        storch(bild, x, lang, f, rennt=f > RENNT + 3, zu_=muede)
        if VORBEI - 14 <= f < RENNT + 2:
            ausruf(bild, 42, 1, (255, 230, 90))
    else:                                               # die Fahrt
        s = 1.7 * (f - WEG)
        strecke(bild, s, [(o, lambda b, x: tanne(b, x, 13, (40, 130, 120))) for o in (6, 58, 74, 96, 118, 131, 155, 176)])
        x = 16 + 18 * weich(f, FAHRT, FAHRT + 22)
        bus(bild, x, f, storch=True)
        for k in range(3):
            bild.setze(x - 12 - 3 * k - (f % 3), 13 - (f + k) % 3, (255, 255, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
