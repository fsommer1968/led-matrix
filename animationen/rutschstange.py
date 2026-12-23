"""Oben im Haus schlafen drei Mäuse in ihren Betten, da blinkt das rote Licht. Eine nach der anderen saust an der goldenen Stange hinunter und springt unten ins rote Auto, und sie brausen los zum Christbaum, denn dem fehlt der Stern."""

from szene import szene
from _beiwerk import herz
from _buehne import weich
from _figurinen import bogen, stern
from _form import mal
from _gestalten import maus
from _kabinett import wenig_farben
from _naehkaestchen import minimaus
from _raffen import gerafft
from _schwenk import Blick
from _zutaten import lichterbaum

NAME = "rutschstange"
TITEL = "Die Mäusefeuerwehr"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCHATTEN = (20, 30, 100), (225, 232, 250), (120, 136, 192)
OBEN, UNTEN, DECKE = (84, 66, 160), (56, 88, 160), (255, 190, 110)
STANGE, BETT = 33, (22, 13, 4)                         # die vorderste springt zuerst
AUTO = ["....................", "..............rrr...", "rrrrrrrrrrrrrrwwwr..", "ryyyyyyyyyyyyrwwwr..", "rrrrrrrrrrrrrrrrrrr.", "rrwwwwwwwwwwwwwrrrr.", ".kkk.......kkk......", ".kkk.......kkk......"]
AF = {"r": (240, 44, 60), "w": (220, 240, 255), "y": (255, 214, 90), "k": (255, 176, 70)}
ALARM, RAUS, TAKT, FAEHRT, DA, LEITER, OBENAN, ENDE = 20, 34, 22, 112, 158, 172, 200, 254
BAUM = 112                                              # Bühnenspalte des Christbaums


def kamera(f):
    return 64 * weich(f, FAEHRT + 4, DA)


def hinten(bild, f, leer):
    leer.rechteck(0, 0, 64, 16, NACHT)
    for b, dx in ((bild, round(kamera(f))),):
        v = Blick(b, dx)
        v.rechteck(0, 0, 64, 7, OBEN)
        v.rechteck(0, 7, 64, 1, DECKE)
        v.rechteck(STANGE - 3, 7, 7, 1, UNTEN)
        v.rechteck(0, 8, 64, 6, UNTEN)
        v.rechteck(0, 14, 64, 1, (206, 128, 76))
        v.rechteck(0, 15, 64, 1, (134, 80, 60))
        v.rechteck(STANGE, 0, 1, 14, (255, 214, 60))
        v.rechteck(62, 0, 2, 8, DECKE)
        v.rechteck(64, 0, 64, 14, NACHT)
        v.rechteck(64, 14, 64, 1, SCHNEE)
        v.rechteck(64, 15, 64, 1, SCHATTEN)
        for x, y in ((72, 2), (86, 4), (97, 1), (124, 3)):
            v.setze(x, y, (150, 164, 224))


def extra(bild, f, leer):
    v = Blick(bild, round(kamera(f)))
    # Betten oben, mit Mäusen, solange sie schlafen
    for k, x in enumerate(BETT):
        t = RAUS + TAKT * k
        v.rechteck(x - 3, 5, 8, 2, ((90, 170, 255), (120, 220, 140), (255, 150, 200))[k])
        v.rechteck(x - 3, 6, 8, 1, (250, 214, 160))
        v.rechteck(x - 4, 3, 1, 4, (250, 214, 160))
        if f < t:
            minimaus(v, x, 5, f, zu_=f < ALARM + 4 + 3 * k)
    # rotes Licht
    an = ALARM <= f < FAEHRT + 10 and (f // 5) % 2 == 0
    v.rechteck(48, 0, 5, 1, (190, 200, 230))
    v.rechteck(49, 1, 3, 2, (255, 60, 60) if an else (110, 40, 80))
    if an:
        for dx, dy in ((-2, 1), (-3, 2), (5, 1), (6, 2), (1, 4)):
            v.setze(49 + dx, 1 + dy, (255, 120, 90))
    # das Auto
    if f < FAEHRT:
        ax, wackel = 41, 0
    else:
        ax = 41 + 40 * weich(f, FAEHRT, DA)
        wackel = (f // 3) % 2 if f < DA else 0
    ax = round(ax)
    sitz = (13, 6, 0)                                  # die erste fährt, zwei sitzen hinten
    for k, x in enumerate(BETT):                        # Mäuse laufen, rutschen, springen ins Auto
        u = f - RAUS - TAKT * k
        weg = max(3, (STANGE - x) // 2 - 1)
        if u < 0:
            continue
        if u < weg:
            maus(v, x + (STANGE - 2 - x) * u / weg, 6 - (f // 2) % 2, f)
        elif u < weg + 8:
            maus(v, STANGE - 1, 6 + 7 * (u - weg) / 7, f)
        elif u < weg + 20:
            px, py = bogen((u - weg - 8) / 11, STANGE, 13, ax + sitz[k] + 2, 8, 1.5)
            maus(v, px, py, f)
        elif k:
            minimaus(v, ax + sitz[k] + 2, 7 - wackel, f + 7 * k)
    ausgefahren = weich(f, DA + 2, LEITER)
    mal(v, ax + 10, 13, AUTO, AF)
    if RAUS + 25 <= f < LEITER:                         # die Fahrerin schaut durch die Scheibe, ihre Ohren ragen übers Dach
        v.rechteck(ax + 14, 8, 3, 2, (206, 210, 232))
        v.setze(ax + 14, 8, (24, 16, 40))
        v.setze(ax + 16, 8, (24, 16, 40))
        v.setze(ax + 14, 6, (255, 120, 160))
        v.setze(ax + 17, 6, (255, 120, 160))
    r = (f // 3) % 4 if FAEHRT <= f < DA else 0
    for q in (2, 12):  # Räder
        dx, dy = ((0, -1), (1, 0), (0, 1), (-1, 0))[r]
        v.setze(ax + q + dx, 12.4 + dy * 0.6, (150, 60, 50))
    if FAEHRT <= f < DA:
        v.rechteck(ax + 15, 6, 2, 1, (90, 190, 255) if (f // 4) % 2 else (230, 245, 255))
    # der Christbaum; die Leiter schiebt sich hinauf
    fertig = f >= OBENAN + 6
    lichterbaum(v, BAUM, 3, 12, f, an=fertig)
    if not fertig:
        v.rechteck(BAUM - 1, 3, 3, 1, NACHT)
        v.setze(BAUM, 2, NACHT)
        v.setze(BAUM, 3, (0, 125, 50))
    lx, ly, zx, zy = ax + 13, 9, BAUM - 3, 3
    if ausgefahren > 0:
        n = round(zx - lx)
        for k in range(n + 1):                          # zwei Holme mit Sprossen
            if k <= ausgefahren * n:
                y = round(ly + (zy - ly) * k / n)
                v.setze(lx + k, y, (255, 214, 90))
                v.setze(lx + k, y + 3, (255, 214, 90))
                if k % 3 == 1:
                    v.rechteck(round(lx + k), y + 1, 1, 2, (255, 214, 90))
    if f >= LEITER:                                     # die erste Maus trägt den Stern hinauf
        p = weich(f, LEITER + 2, OBENAN - 4)
        mx, my = lx + (zx - 3 - lx) * p, ly + (zy + 1 - ly) * p
        maus(v, mx - weich(f, OBENAN, OBENAN + 6), my - 1, f)
        if not fertig:
            q = weich(f, OBENAN - 4, OBENAN + 6)
            stern(v, mx + 5 + (BAUM - mx - 5) * q, max(1, my - 4) + (2 - max(1, my - 4)) * q, gross=False)
    if fertig:
        stern(v, BAUM, 2)
        herz(v, ax + 7, 0 + (f // 10) % 2)


bilder = wenig_farben(gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190))
