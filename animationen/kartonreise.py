"""Im leeren Geschenkkarton sitzen die Maus und der kleine Bär, sie machen die Augen zu, und auf einmal schaukelt er als Schiff über das Meer, und dann saust er als Rakete zwischen den Planeten hindurch. Da ruckelt es, und sie sind wieder in der Stube, denn auch der dicke Kater will mitfahren und quetscht sich dazu."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import scheibe, weich
from _figurinen import bogen, stern
from _raffen import gerafft
from _requisiten import katerkopf
from _sammelsurium import baerchen, iris
from _stell import zimmer
from _truhe import baumlicht, kater, katersitzt, mausvorn
from basis import Bild

NAME = "kartonreise"
TITEL = "Die Reise im Karton"
MODELL = "Opus 5.6"

WAND = (60, 44, 112)
KX = 32
PAPPE, PAPPE_H, PAPPE_D, ROT = (222, 158, 98), (255, 206, 150), (160, 98, 62), (240, 50, 72)
TRAEUMT, MEER, ALL, ZURUECK, KATER, DRIN, ENDE = 22, 40, 104, 164, 178, 208, 254


def stube(b, f):
    zimmer(b, b, WAND, (150, 92, 70), (92, 52, 60))
    baumlicht(b, 6, 3, 12, f)
    stern(b, 6, 2, gross=False)


def meer(b, f):
    b.rechteck(0, 0, 64, 11, (120, 200, 255))
    b.rechteck(0, 11, 64, 5, (20, 90, 214))
    for dx, dy in ((0, 0), (1, 0), (2, 0), (-1, 1), (0, 1), (1, 1), (2, 1), (3, 1)):     # ein Wölkchen
        b.setze(round(56 - (f - MEER) * 0.1) + dx, 1 + dy, (255, 255, 255))
    u = (f - MEER) % 34                                 # ein Fisch springt neben ihnen her
    if u < 18:
        y = 12 - 6 * math.sin(math.pi * u / 18)
        q = 52 if (f - MEER) // 34 % 2 == 0 else 10
        for dx, dy, c in ((0, 0, 0), (1, 0, 0), (2, 0, 0), (1, -1, 0), (-1, -1, 0), (-1, 1, 0), (2, 0, 1)):
            b.setze(q + dx + u // 6, y + dy, (30, 20, 50) if c else (255, 150, 60))


def wellen(b, f):
    """Wellen vor dem Karton."""
    for x in range(64):
        h = round(0.9 * math.sin((x + f * 0.6) * 0.45))
        b.rechteck(x, 13 + h, 1, 3 - h, (20, 90, 214))
        b.setze(x, 12 + h, (190, 230, 255))


def weltall(b, f):
    b.rechteck(0, 0, 64, 16, (10, 8, 44))
    for k in range(9):
        b.setze(63 - (f * (0.8 + 0.2 * (k % 3)) + 23 * k) % 64, (k * 7) % 15, (230, 235, 255))
    x = 74 - (f - ALL) * 1.3                            # Planet mit Ring, dann ein roter
    if x > -10:
        scheibe(b, x, 4, 3, (60, 200, 210))
        b.rechteck(round(x) - 5, 4, 11, 1, (220, 255, 250))
    x = 128 - (f - ALL) * 1.5
    if -6 < x < 70:
        scheibe(b, x, 10, 2.4, (255, 90, 110))
        b.setze(x - 1, 9, (255, 190, 190))


def karton(b, y, links, rechts):
    b.rechteck(links, y - 4, rechts - links + 1, 5, PAPPE)
    b.rechteck(links, y - 4, rechts - links + 1, 1, PAPPE_H)
    b.rechteck(links, y - 4, 1, 5, PAPPE_D)
    b.rechteck(rechts, y - 4, 1, 5, PAPPE_D)
    for s, x in ((-1, links - 1), (1, rechts + 1)):     # die offenen Klappen
        for k in range(3):
            b.setze(x + s * k, y - 4 + k, PAPPE_H)
    b.rechteck(links + 8, y - 3, 2, 4, ROT)


def hinten(bild, f, leer):
    zimmer(leer, leer, WAND, (150, 92, 70), (92, 52, 60))
    stube(bild, f)
    for t, malt in ((MEER, meer), (ALL, weltall), (ZURUECK, stube)):
        u = f - t
        if u >= 0:
            neu = Bild()
            malt(neu, f)
            iris(bild, neu, KX, 8, u * 3.2)


def extra(bild, f, leer):
    see = MEER + 6 <= f < ALL + 6
    fliegt = ALL + 6 <= f < ZURUECK + 4
    y = 13
    if see:
        y = 13 - round(0.5 + 0.9 * math.sin(f * 0.16))
    elif fliegt:
        y = 13 - round(1.5 + 0.8 * math.sin(f * 0.2))
    ruckelt = (f // 2) % 2 if ZURUECK - 2 <= f < ZURUECK + 10 or DRIN <= f < DRIN + 6 or f >= DRIN + 26 and f % 24 < 6 else 0
    links, rechts = KX - 10, KX + 9 + round(8 * weich(f, DRIN - 5, DRIN))
    zu_ = TRAEUMT <= f < MEER + 4 or f >= DRIN + 22
    baerchen(bild, KX + 4 + ruckelt, y - 4, f, zu_=zu_, froh=see or fliegt)
    mausvorn(bild, KX - 5 + ruckelt, y - 4, f, zu_=zu_, froh=see or fliegt, versatz=5)
    if f >= DRIN:
        katerkopf(bild, KX + 12.5 + ruckelt, y - 4, zu_=zu_ or f % 52 < 3)
    if see:                                             # Mast und Segel
        bild.rechteck(KX - 1, 0, 1, y - 4, (255, 230, 180))
        for k in range(4):
            bild.rechteck(KX - 2 - k * 2, k, 1 + 2 * k, 1, ROT if k % 2 == 0 else (255, 255, 255))
    if fliegt:                                          # Feuer aus dem Heck
        for k in range(3):
            n = 5 + (f + 2 * k) % 4 - abs(k - 1) * 2
            bild.rechteck(links - 3 - n, y - 3 + k, n, 1, (255, 230, 110) if k == 1 else (255, 130, 40))
    # der dicke Kater kommt
    if KATER <= f < DRIN - 14:
        kater(bild, 74 - 20 * weich(f, KATER, DRIN - 14), 13, f, links=True, geht=True)
    elif DRIN - 14 <= f < DRIN:
        px, py = bogen(weich(f, DRIN - 10, DRIN), 55, 13, KX + 12, 13, 2)
        katersitzt(bild, px, py, f)
    karton(bild, y, links + ruckelt, rechts + ruckelt)
    if see:
        wellen(bild, f)
    if KATER + 2 <= f < DRIN - 8:
        ausruf(bild, 17, 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
