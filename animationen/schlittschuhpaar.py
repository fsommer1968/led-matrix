"""Zwei Flamingos haben zusammen nur ein Paar Schlittschuhe, und beide wollen es haben und schauen beleidigt aneinander vorbei. Da fällt ihnen ein, dass sie sowieso immer auf einem Bein stehen, jeder nimmt sich einen, und sie gleiten im Takt nebeneinander über das Eis."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import weich
from _figurinen import bogen
from _raffen import gerafft
from _schmuckkasten import flami, schlittschuh

NAME = "schlittschuhpaar"
TITEL = "Zwei Flamingos, ein Paar Schlittschuhe"
MODELL = "Opus 5.6"

HIMMEL, EIS, EIS_D = (26, 60, 150), (170, 222, 255), (110, 170, 236)
FUSS = 12
LX, RX = 15, 48                                         # Plätze am Anfang
WILL, BOESE, IDEE, HOLT, AN, GLEITET, ENDE = 20, 54, 104, 124, 136, 150, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, EIS)
        b.rechteck(0, 15, 64, 1, EIS_D)
        for x, y in ((3, 2), (24, 3), (60, 3)):
            b.setze(x, y, (150, 170, 226))


def orte(f):
    """Spalten der beiden Flamingos und die gemeinsame Bewegung beim Gleiten."""
    nah = 4 * weich(f, WILL, WILL + 14) - 4 * weich(f, BOESE, BOESE + 12)
    l, r = LX + nah, RX - nah
    if f >= GLEITET:                                    # erst zusammen, dann in weiten Bögen hin und her
        p = weich(f, GLEITET, GLEITET + 18)
        s = 13 * math.sin((f - GLEITET - 18) * math.pi / 34) if f > GLEITET + 18 else 0
        l, r = l + (22 - l) * p + s, r + (41 - r) * p + s
    return l, r


def extra(bild, f, leer):
    l, r = orte(f)
    an = f >= AN
    boese = BOESE + 8 <= f < IDEE
    # die Schlittschuhe stehen in der Mitte, dann fliegt jeder an seinen Fuß
    if f < HOLT:
        schlittschuh(bild, 27, FUSS, schaft=3)
        schlittschuh(bild, 37, FUSS, links=True, schaft=3)
    elif f < AN:
        p = (f - HOLT) / (AN - HOLT)
        schlittschuh(bild, *bogen(p, 27, FUSS, LX - 2, FUSS, 1.5), schaft=2)
        schlittschuh(bild, *bogen(p, 37, FUSS, RX + 1, FUSS, 1.5), links=True, schaft=2)
    richtung = math.cos((f - GLEITET - 18) * math.pi / 34) if f > GLEITET + 18 else 1
    beide_links = f > GLEITET + 18 and richtung < 0     # beim Gleiten schauen beide in Fahrtrichtung
    fahrt = f > GLEITET + 18
    ein = f >= IDEE + 6
    flami(bild, l, FUSS, f, links=beide_links if fahrt else False, schuh=an, einbein=ein, hinten=boese, zu_=boese and (f // 12) % 3 == 0)
    flami(bild, r, FUSS, f + 20, links=beide_links if fahrt else True, schuh=an, einbein=ein, hinten=boese, zu_=boese and (f // 12) % 3 == 1)
    if WILL + 10 <= f < BOESE:
        ausruf(bild, 31, 1, (255, 90, 110))
    if boese:                                           # beide schmollen
        for x in (LX + 9, RX - 9):
            if (f // 6) % 2:
                for dx, dy in ((0, 0), (2, 0), (1, 1), (0, 2), (2, 2)):
                    bild.setze(x + dx - 1, 1 + dy, (255, 100, 100))
    if IDEE <= f < HOLT:
        ausruf(bild, 31, 1)
    if fahrt:                                           # Spuren im Eis
        s = 1 if beide_links else -1
        for x in (l, r):
            for k in range(3):
                bild.setze(x + s * (5 + 2 * k), 14, (255, 255, 255))
        herz(bild, round((l + r) / 2) - (0 if not beide_links else 1), 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
