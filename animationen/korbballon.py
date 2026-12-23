"""In der Silvesternacht bringt der Mäuserich der Maus eine Blume, doch sie drückt ihm nur einen leeren Korb in die Hand. Traurig setzt er sich hinein, da kommt ein großer roter Ballon geflogen, er bindet ihn an den Korb und hebt ab, und nun will sie doch mit, sie springt im letzten Augenblick hinein, und zu zweit schweben sie durch das Feuerwerk."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import SCHNEE, scheibe, weich
from _figurinen import bogen
from _gestalten import maus
from _raffen import gerafft
from _schwenk import Blick, flaeche
from _strahlen import strahlen

NAME = "korbballon"
TITEL = "Der Korb"
MODELL = "Opus 5.6"

NACHT, SCHATTEN = (14, 18, 78), (120, 136, 192)
KORB, KORB_D = (230, 160, 80), (170, 104, 50)
KOMMT, REICHT, NEIN, GIBT, SITZT, BALLON, FEST, HEBT, KLETTERT, DRIN, STEIGT, HOCH, ENDE = 4, 24, 40, 56, 72, 84, 106, 114, 142, 156, 164, 190, 254
KX, SIE = 28, 46                                        # der Korb und die Maus mit der Schleife


def korb(b, x, y):
    x, y = round(x), round(y)
    b.rechteck(x - 4, y - 2, 9, 1, (255, 206, 130))
    b.rechteck(x - 4, y - 1, 9, 1, KORB)
    b.rechteck(x - 3, y, 7, 1, KORB_D)
    for k in range(-3, 4, 2):
        b.setze(x + k, y - 1, KORB_D)


def ballon(b, x, y):
    x, y = round(x), round(y)
    scheibe(b, x, y, 3.3, (240, 40, 70))
    b.rechteck(x - 1, y - 3, 2, 1, (255, 170, 180))
    b.rechteck(x - 2, y - 2, 1, 2, (255, 170, 180))


def sie(b, x, y, f, links=True):
    maus(b, x, y, f, links=links, versatz=7, schal=(255, 220, 80))
    s = 1 if links else -1
    x, y = round(x), round(y)
    b.setze(x + s, y - 5, (255, 220, 80))
    b.setze(x + 2 * s, y - 5, (255, 120, 180))
    b.setze(x + 3 * s, y - 5, (255, 220, 80))


def blume(b, x, y):
    x, y = round(x), round(y)
    b.rechteck(x, y, 1, 3, (80, 210, 100))
    for dx, dy in ((0, -2), (-1, -1), (1, -1), (0, 0)):
        b.setze(x + dx, y + dy, (255, 90, 150))
    b.setze(x, y - 1, (255, 225, 90))


def hinten(bild, f, leer):
    flaeche(leer, NACHT)
    hub = 3 * weich(f, HEBT, HEBT + 16) + 18 * weich(f, STEIGT, HOCH)
    dy = -1 * weich(f, HEBT, HEBT + 16) - 21 * weich(f, STEIGT, HOCH)
    b = Blick(bild, 0, dy)
    b.rechteck(0, -34, 64, 54, NACHT)
    for x, y in ((4, 2), (15, 5), (39, 2), (55, 5), (61, 1), (8, -9), (50, -6), (20, -13), (43, -18), (58, -14), (3, -18)):
        b.setze(x, y, (160, 170, 236))
    b.rechteck(0, 14, 64, 1, SCHNEE)
    b.rechteck(0, 15, 64, 8, SCHATTEN)
    if f >= HOCH - 4:                                   # oben blüht das Feuerwerk
        farben = (((120, 230, 255), (255, 255, 255)), ((150, 255, 140), (255, 240, 130)), ((255, 200, 70), (255, 240, 170)), ((230, 150, 255), (255, 230, 255)))
        for k in range(6):
            x, y = ((9, 5), (53, 6), (10, 9), (54, 9), (8, 5), (54, 5))[k]
            strahlen(bild, f, HOCH - 4 + 10 * k, x, y, farben[k % 4], 5)
    # die Maus wartet; dann klettert sie die Leiter hinauf
    wiegt = round(0.8 * math.sin(f * 0.1)) if f >= HEBT + 16 else 0
    ky = 13 - hub
    kx = KX + (4 * weich(f, STEIGT, HOCH + 10)) + wiegt
    if f < KLETTERT:
        dreht = NEIN <= f < GIBT and (f // 4) % 2
        sie(b, SIE, 13, f, links=not dreht)
    elif f < DRIN:                                      # im letzten Augenblick springt sie hinein
        p = (f - KLETTERT) / (DRIN - KLETTERT)
        sie(b, *bogen(p, SIE, 13, KX + 2, ky - 1, 4), f)
    else:
        sie(b, kx + 2, ky - 1, f)
    # der Mäuserich
    if f < SITZT:
        x = -6 + (KX + 1) * weich(f, KOMMT, REICHT)
        traurig = f >= NEIN + 8
        if f < SITZT - 10:
            maus(b, x, 13, f, schal=(90, 200, 255), zu_=traurig and (f // 8) % 2 == 0)
        else:
            q = (f - SITZT + 10) / 10
            maus(b, *bogen(q, KX - 5, 13, KX, 12, 4), f, schal=(90, 200, 255))
        if f < GIBT:
            blume(b, x + 5, 9)
    else:
        maus(b, kx - 2 if f >= DRIN else kx, ky - 1, f, schal=(90, 200, 255), zu_=f < BALLON + 8 and (f // 10) % 2 == 0, links=False)
        if f < BALLON + 6:                              # eine Träne
            u = f % 12
            if u < 9:
                b.setze(kx + 5, 9 + u // 3, (130, 220, 255))
    # der Korb wandert von ihr zu ihm
    if f >= GIBT - 6:
        q = weich(f, GIBT - 2, GIBT + 6)
        korb(b, kx if f >= GIBT + 6 else 39 + (KX - 39) * q, ky if f >= GIBT + 6 else 13)
    # der Ballon
    if f >= BALLON:
        p = weich(f, BALLON, FEST)
        bx, by = (kx, ky - 9) if f >= FEST else (-6 + (KX + 6) * p, 4 + 1.2 * math.cos(p * 9) * (1 - p))
        ballon(b, bx, by)
        bx, by = round(bx), round(by)
        if f < FEST:
            b.linie(bx, by + 4, bx - 1, by + 5, (255, 255, 255))
        else:
            for s in (-1, 1):
                b.linie(bx + 2 * s, by + 4, round(kx) + 4 * s, round(ky) - 3, (255, 240, 200))
    if HEBT + 6 <= f < KLETTERT:
        ausruf(b, SIE + 1, 2, (255, 225, 90))
    if REICHT <= f < NEIN:                              # sein Herz klopft
        for dx, dy in ((0, 0), (2, 0), (0, 1), (1, 1), (2, 1), (1, 2)):
            b.setze(32 + dx, 3 + dy - (f // 6) % 2, (255, 60, 110))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten), 208)
