"""Dem Christbaum fehlt der Stern, da setzt sich die Maus hin und strickt eine Leiter, Sprosse um Sprosse, bis sie den Stern am Himmel erreicht. Während sie oben ist, spielt unten der Kater mit dem Wollfaden, und die ganze Leiter löst sich auf, da legt er sich schnell auf den Rücken, und sie plumpst mit dem Stern auf seinen weichen Bauch."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _figurinen import stern
from _form import tannenbaum
from _gestalten import maus
from _raffen import gerafft
from _requisiten import katerkopf
from _schwenk import Blick, flaeche
from _truhe import kater

NAME = "strickleiter"
TITEL = "Die Strickleiter"
MODELL = "Opus 5.6"

HIMMEL = (34, 40, 124)
LX, SY = 30, -10                                        # Leiter und Stern
STRICKT, HINAUF, OBEN, HINAB, UNTEN, LOEST, MERKT, LEGT, FAELLT, LANDET, STECKT, ENDE = 12, 68, 94, 104, 116, 122, 144, 152, 162, 176, 196, 254
ROSA, WEISS = (255, 90, 110), (255, 240, 240)


def leiter(b, oben, unten):
    for y in range(round(oben), round(unten) + 1):
        for x in (LX - 3, LX + 3):
            b.setze(x, y, ROSA if (y // 2) % 2 else WEISS)
        if y % 3 == 0:
            b.rechteck(LX - 2, y, 5, 1, (255, 215, 110))


def wolle(b, x, y, dreht=0, dick=0):
    x, y = round(x), round(y)
    b.rechteck(x - 2, y - 3 - dick, 5 + dick, 4 + dick, ROSA)
    b.rechteck(x - 1, y - 4 - dick, 3 + dick, 1, ROSA)
    for k in range(3 + dick):
        b.setze(x - 1 + k, y - 3 - dick + (k + dreht) % (3 + dick), WEISS)


def extra(bild, f, leer):
    flaeche(leer, HIMMEL)
    b = Blick(bild, 0, -11 * weich(f, HINAUF, OBEN) + 11 * weich(f, HINAB, UNTEN))
    b.rechteck(0, -14, 64, 28, HIMMEL)
    b.rechteck(0, 14, 64, 1, (225, 232, 250))
    b.rechteck(0, 15, 64, 1, (120, 136, 192))
    for k, (x, y) in enumerate(((6, -7), (15, -2), (48, -8), (57, -3), (42, -1), (60, -10))):
        if (f // 10 + k) % 4:
            b.setze(x, y, (150, 160, 220))
    tannenbaum(b, 53, 5, 12)
    for x, y, c in ((52, 8, (255, 215, 60)), (55, 9, (90, 170, 255)), (50, 11, (255, 80, 90)), (54, 12, (255, 215, 60)), (57, 12, (255, 120, 220))):
        b.setze(x, y, c)
    # Leiter wächst nach oben und löst sich später von unten auf
    oben = 13 - 23 * weich(f, STRICKT, HINAUF - 4) if f < HINAUF - 4 else SY + 3
    unten = 13 - 18 * min(1, max(0, (f - LOEST) / (MERKT - LOEST)))
    if unten > oben + 1 and f >= STRICKT:
        leiter(b, oben, unten)
    if f < OBEN + 4:
        stern(b, LX, SY)
    # Wollknäuel und Faden
    kx = 7 + 11 * weich(f, UNTEN - 4, LOEST)
    if f < MERKT + 2:
        b.rechteck(round(kx) + 2, 13, LX - 3 - round(kx) - 2, 1, ROSA)
        if f >= LOEST:                                  # der Faden läuft von der Leiter herunter
            b.rechteck(LX - 3, round(unten), 1, 14 - round(unten), ROSA)
        dreht = (f // 4) % 3 if f < HINAUF or f >= LOEST else 0
        wolle(b, kx, 13, dreht, 1 if f > LOEST + 10 else 0)
    # die Maus strickt, klettert und holt den Stern
    if f < HINAUF:
        maus(b, 18, 13, f)
        s = (f // 4) % 2 if STRICKT <= f < HINAUF - 4 else 0
        for k in range(4):                              # die Nadeln klappern
            b.setze(21 + k, 11 - k + s, (170, 220, 255))
            b.setze(21 + k, 8 + k - s, (255, 255, 255))
    elif f < FAELLT:
        x = 18 + (LX - 18) * weich(f, HINAUF, HINAUF + 8)
        maus(b, x, 13 - 17 * weich(f, HINAUF, OBEN), f)
        if f >= OBEN + 4:
            stern(b, LX + 7, -6)
    # der Kater spielt mit dem Knäuel, erschrickt und legt sich auf den Rücken
    if UNTEN - 14 <= f < LEGT + 6:
        q = weich(f, LEGT - 4, LEGT + 6)
        x = -12 + 20 * weich(f, UNTEN - 14, UNTEN) + 15 * q
        kater(b, x, 13, f, geht=f < UNTEN or q > 0, augen="weit" if f >= MERKT else "auf")
        if LOEST <= f < MERKT:
            b.rechteck(round(x) + 4, 10 + (f // 4) % 2, 4, 2, (255, 140, 40))
        if MERKT + 2 <= f < LEGT:
            ausruf(b, 18, 2, (255, 90, 100))
    elif f >= LEGT + 6:
        druck = 1 if LANDET <= f < LANDET + 4 else 0
        b.rechteck(LX - 2, 10, 11, 4, (255, 140, 40))
        b.rechteck(LX - 1, 9 + druck, 8, 2, (255, 245, 230))
        for x in (LX - 1, LX + 6):
            b.rechteck(x, 7 + (f // 6 + x) % 2, 2, 2, (255, 140, 40))
        katerkopf(b, LX - 6, 13, zu_=f > LANDET + 12 and (f // 14) % 2 == 0)
    # sie plumpst auf seinen Bauch und steckt den Stern auf den Baum
    if f >= FAELLT:
        if f < LANDET:
            y = -4 + 12 * ((f - FAELLT) / (LANDET - FAELLT)) ** 2
        else:
            u = f - LANDET
            y = 8 - round(4 * abs(math.sin(u * math.pi / 10)) * max(0, 1 - u / 20))
        maus(b, LX + 3, y, f, zu_=f > LANDET and (f // 12) % 2 == 0)
        if f < STECKT:
            stern(b, LX + 10, y - 3)
        else:
            q = weich(f, STECKT, STECKT + 14)
            stern(b, LX + 10 + (43 - LX) * q, 5 - 2.4 * q - math.sin(math.pi * q))
            if q >= 1:
                for k in range(4):
                    if (f // 6 + k) % 2:
                        b.setze(53 + (-5, 5, -4, 4)[k], (1, 1, 5, 5)[k], (255, 240, 150))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 208)
