"""Der große Bär kommt aus der Kälte in die warme Stube, und auf einmal ist seine Brille ganz weiß beschlagen, und er sieht gar nichts mehr. Da malt ihm die Maus zwei lustige Augen auf die Gläser, eines schaut nach oben und eines nach unten. Er merkt nichts davon, bis sie die Gläser blank wischt, und dann lachen beide."""
import math

from szene import szene
from _buehne import weich
from _beiwerk import frage
from _figurinen import bogen
from _gestalten import huepft, maus
from _krimskrams import wegpunkt
from _raffen import gerafft
from _raritaeten import ring
from _schatulle import baerkopf
from _setzkasten import herzchen

NAME = "brille_beschlaegt"
TITEL = "Der Bär mit den gemalten Augen"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (20, 32, 104), (238, 242, 255), (150, 168, 226)
WAND, WAND_H, BODEN, BODEN_D = (120, 48, 70), (150, 66, 84), (206, 128, 76), (134, 80, 60)
FELL, HELL, OHR = (196, 118, 58), (246, 210, 160), (240, 150, 140)
RAHMEN, NEBEL, DUNKEL = (90, 220, 255), (232, 240, 255), (30, 14, 36)
BX, WEIT, R = 32, 7, 5.0
TUER0, TUER1, BESCHLAEGT, WEISS, MALT1, MALT2, FERTIG, SCHAUT, WISCHT1, WISCHT2, BLANK, ENDE = 34, 52, 60, 84, 100, 134, 148, 152, 190, 212, 224, 274


def zimmer(b):
    b.rechteck(0, 0, 64, 14, WAND)
    for x in range(3, 64, 8):
        b.rechteck(x, 0, 2, 14, WAND_H)
    b.rechteck(0, 14, 64, 1, BODEN)
    b.rechteck(0, 15, 64, 1, BODEN_D)


def draussen(b, f):
    b.rechteck(0, 0, 64, 14, HIMMEL)
    b.rechteck(0, 14, 64, 1, SCHNEE)
    b.rechteck(0, 15, 64, 1, SCHATTEN)
    for k in range(7):
        x, y = (7 + 19 * k) % 64, (5 * k + f // 3) % 15
        b.rechteck(x, y, 1, 1, (225, 235, 255))


def hinten(bild, f, leer):
    zimmer(leer)
    zimmer(bild)
    kante = round(66 * (1 - weich(f, TUER0, TUER1)))    # erst ist er draußen, dann zieht die Stube herein
    if kante > 0:
        from basis import Bild
        kalt = Bild()
        draussen(kalt, f)
        for y in range(16):
            for x in range(min(64, kante)):
                bild.px[y][x] = kalt.px[y][x]
        if kante < 64:
            bild.rechteck(kante, 0, 2, 14, (230, 160, 100))


def extra(bild, f, leer):
    wackelt = 1 if TUER0 - 24 < f < TUER1 and (f // 5) % 2 else 0
    x = BX + (wegpunkt(f, ((SCHAUT, 0), (SCHAUT + 8, -4), (SCHAUT + 16, -4), (SCHAUT + 26, 4), (SCHAUT + 32, 4), (WISCHT1 - 4, 0))) if SCHAUT <= f < WISCHT1 else 0)
    froh = f >= BLANK + 4
    y = 8 - wackelt + (1 if froh and (f // 7) % 2 else 0)
    baerkopf(bild, x, y, FELL, HELL, OHR, augen="froh" if froh and (f // 18) % 3 else "auf", mund="lacht" if froh else "o" if WEISS <= f < WEISS + 14 or BLANK - 2 <= f < BLANK + 4 else "froh", weit=WEIT)
    x, y = round(x), round(y)
    # die Brille, ihre Gläser beschlagen vom Rand her
    nebel = weich(f, BESCHLAEGT, WEISS)
    for s in (-1, 1):
        gx, gy = x + s * WEIT, y - 2
        t = WISCHT1 if s > 0 else WISCHT2
        weg = weich(f, t, t + 12)                       # so weit ist das Glas schon blank gewischt
        if nebel > 0 and weg < 1:
            for py in range(gy - 5, gy + 6):
                for px in range(gx - 5, gx + 6):
                    d = math.hypot(px - gx, py - gy)
                    if d <= R - 0.6 and d >= (R + 0.6) * (1 - nebel) and px - gx + 5 > 11 * weg:
                        bild.setze(px, py, NEBEL)
            gemalt = MALT1 if s > 0 else MALT2
            if f >= gemalt and weg == 0:                # die gemalten Augen: eines oben, eines unten
                oy = -2 if s > 0 else 1
                for n, (dx, dy) in enumerate(((0, 0), (1, 0), (0, 1), (1, 1))):
                    if f >= gemalt + 3 * n:
                        bild.setze(gx - 1 + s + dx, gy + oy + dy, DUNKEL)
            if 0 < weg < 1:                             # der gelbe Lappen wischt die Scheibe blank
                for py in range(gy - 3, gy + 4):
                    lx = gx - 5 + round(11 * weg)
                    if math.hypot(lx - gx, py - gy) <= R:
                        bild.setze(lx, py, (255, 214, 60))
                        bild.setze(lx - 1, py, (255, 236, 150))
        ring(bild, gx, gy, R, R, RAHMEN)
    bild.rechteck(x - 2, y - 2, 5, 1, RAHMEN)
    # die Maus malt rechts, läuft hinter dem Bären herum und malt links
    if f < WEISS:
        mx, my, links = wegpunkt(f, ((TUER1 + 4, 70), (WEISS, 56))), 13, True
    elif f < MALT1 + 10:
        mx, my = bogen((f - MALT1 + 8) / 8, 56, 13, 48, 9, 0.5) if f < MALT1 else (48, 9 - (f // 3) % 2)
        links = True
    elif f < MALT2 + 10:
        if f < MALT1 + 18:
            mx, my = bogen((f - MALT1 - 10) / 8, 48, 9, 56, 13, 0.4)
            links = True
        elif f < MALT2 - 8:
            mx, my, links = -20, 13, False
        else:
            mx, my = bogen((f - MALT2 + 8) / 8, 6, 13, 15, 9, 0.5) if f < MALT2 else (15, 9 - (f // 3) % 2)
            links = False
    else:
        mx = wegpunkt(f, ((MALT2 + 10, 15), (FERTIG + 4, 7), (WISCHT1 - 12, 7), (WISCHT1 - 11, 57), (WISCHT2 - 6, 57)))
        my, links = 13, f >= WISCHT1 - 11
    if MALT1 + 18 <= f < MALT2 - 14:                    # hinter seinem Rücken herum
        mx = 56 + (f - MALT1 - 18) * 6
    wischt = WISCHT1 - 6 <= f < WISCHT1 + 12 or WISCHT2 - 6 <= f < WISCHT2 + 12
    if wischt:
        if f < WISCHT2 - 6:
            mx, my, links = 48, 9, True
        else:
            mx, my, links = 15, 9, False
    elif f >= WISCHT2 + 12:
        mx, my, links = wegpunkt(f, ((WISCHT2 + 12, 15), (WISCHT2 + 22, 7))), 13 - huepft(f, 2, 9), False
    if SCHAUT <= f < WISCHT1 - 12:                      # sie kichert
        my = 13 - huepft(f, 1, 5)
    maus(bild, mx, my, f, links=links, schal=(255, 214, 60))
    if WEISS + 2 <= f < MALT1 - 6:
        frage(bild, 52, 1)
    if froh and f >= BLANK + 10:
        herzchen(bild, 6, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
