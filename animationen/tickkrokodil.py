"""Die Maus sucht überall ihren großen Wecker, es ist doch gleich Mitternacht, da hört sie es ticken, und zwar aus dem Bauch des Krokodils, das ganz verlegen dreinschaut. Um Mitternacht klingelt es so gewaltig, dass das Krokodil am ganzen Leib hüpft, der Wecker springt heraus, und das Feuerwerk beginnt."""
import math

from szene import szene
from _beiwerk import ausruf, frage, tropfen
from _buehne import draussen, huepft, scheibe, weich
from _figurinen import bogen
from _form import oval
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen

NAME = "tickkrokodil"
TITEL = "Es tickt im Krokodil"
MODELL = "Opus 5.6"

NACHT = (20, 30, 104)
GRUEN, GRUEN_D, GRUEN_H, MAUL = (60, 184, 84), (26, 120, 64), (190, 240, 140), (150, 24, 60)
ROT, WEISS, ZEIGER, GELB = (240, 50, 70), (255, 255, 255), (30, 24, 70), (255, 220, 80)
SUCHT, HORCHT, FINDET, KLINGELT, SPUCKT, LANDET, FREUT, ENDE = 20, 64, 84, 122, 162, 176, 188, 254
CX = 43                                                 # Mitte des Bauchs


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for n in range(5):                                  # Feuerwerk, sobald der Wecker heraus ist
        t = SPUCKT + 8 + 13 * n
        strahlen(bild, f, t, (30, 55, 20, 44, 32)[n], (4, 3, 5, 3, 4)[n], ((255, 250, 210), ((255, 90, 130), GELB, (110, 210, 255), (150, 240, 130), (255, 140, 230))[n]), 4, NACHT, 30)


def wecker(b, x, y, f, klingelt=False, klein=False):
    """Runder Wecker mit zwei Glocken, 7 breit; (x, y) = Mitte."""
    x, y = round(x), round(y)
    if klein:
        scheibe(b, x, y, 2, ROT)
        b.rechteck(x - 1, y - 1, 3, 3, (255, 236, 200))
        b.rechteck(x, y - 1, 1, 2, ZEIGER)
        b.setze(x + 1, y, ZEIGER)
        b.setze(x - 2, y - 2, (250, 170, 30))
        b.setze(x + 2, y - 2, (250, 170, 30))
        return
    s = (1 if (f // 2) % 2 else -1) if klingelt else 0
    b.rechteck(x - 3 + s, y - 4, 2, 1, GELB)
    b.rechteck(x + 2 + s, y - 4, 2, 1, GELB)
    scheibe(b, x + s, y, 3, ROT)
    scheibe(b, x + s, y, 2, WEISS)
    b.rechteck(x + s, y - 1, 1, 2, ZEIGER)
    b.setze(x + s + (0 if f >= KLINGELT else 1), y - (1 if f >= KLINGELT else 0), ZEIGER)
    b.setze(x - 2 + s, y + 4, ZEIGER)
    b.setze(x + 2 + s, y + 4, ZEIGER)


def krokodil(b, x, y, f, offen=0, verlegen=False, froh=False, mituhr=True, klingelt=False):
    """Dickes Krokodil, schaut nach links; x = Mitte des Bauchs, y = Zeile der Füße."""
    x, y = round(x), round(y)
    for k in range(10):                                 # Schwanz
        b.rechteck(x + 9 + k, y - 5 + k // 3 * 1, 1, max(1, 5 - k // 2), GRUEN)
    oval(b, x, y - 4.5, 10.5, 4.5, GRUEN)
    for k in range(5):                                  # Zacken auf dem Rücken
        b.rechteck(x - 7 + 3 * k, y - 9 + (abs(k - 2) == 2) + (0 if 0 < k < 4 else 0), 1, 1, GRUEN_D)
        b.setze(x - 6 + 3 * k, y - 9 + (abs(k - 2) == 2), GRUEN_D)
    oval(b, x, y - 3.4, 7.5, 3.2, GRUEN_H)
    for s in (-6, 5):
        b.rechteck(x + s, y - 1, 3, 2, GRUEN_D)
    # Kopf mit langer Schnauze
    kx = x - 11
    b.rechteck(kx - 9, y - 6 - offen, 12, 3, GRUEN)     # Oberkiefer
    b.rechteck(kx - 9, y - 3, 12, 2, GRUEN)             # Unterkiefer
    if offen:
        b.rechteck(kx - 7, y - 3 - offen, 9, offen, MAUL)
    for k in range(4):
        b.setze(kx - 8 + 2 * k, y - 3 - offen, WEISS)
    b.setze(kx - 9, y - 7 - offen, GRUEN)
    b.rechteck(kx, y - 8 - offen, 4, 3, GRUEN)          # Augenhügel
    if zu(f, 50, 14) or froh and (f // 9) % 2 or klingelt and (f // 4) % 2:
        b.rechteck(kx, y - 7 - offen, 3, 1, ZEIGER)
    else:
        b.rechteck(kx, y - 8 - offen, 3, 2, WEISS)
        b.setze(kx + (2 if verlegen else 0), y - 7 - offen, ZEIGER)
        if verlegen:
            b.rechteck(kx - 3, y - 5, 2, 1, (255, 140, 120))
    if mituhr:                                          # der Wecker schimmert durch den Bauch
        s = (1 if (f // 2) % 2 else -1) if klingelt else 0
        scheibe(b, x + s, y - 4, 3, (150, 214, 120) if not klingelt else (255, 190, 120))
        scheibe(b, x + s, y - 4, 2, WEISS)
        b.rechteck(x + s, y - 5, 1, 2, ZEIGER)
        if (f // 10) % 2:
            b.setze(x + s + 1, y - 4, ZEIGER)
        else:
            b.setze(x + s - 1, y - 4, ZEIGER)


def extra(bild, f, leer):
    klingelt = KLINGELT <= f < SPUCKT
    hoch = huepft(f, 2, 5) if klingelt else huepft(f, 1, 9) if f > FREUT else 0
    offen = 3 if SPUCKT - 4 <= f < SPUCKT + 14 else 1 if klingelt and (f // 4) % 2 else 0
    krokodil(bild, CX, 13 - hoch, f, offen, verlegen=FINDET <= f < KLINGELT, froh=f > FREUT, mituhr=f < SPUCKT and f >= HORCHT - 14, klingelt=klingelt)
    if HORCHT - 14 <= f < KLINGELT and (f // 10) % 2:   # tick, tack
        for s in (-1, 1):
            bild.linie(CX + 5 * s, 2, CX + 6 * s, 0, GELB)
        bild.rechteck(CX, 0, 1, 2, GELB)
    if klingelt:
        for k in range(7):
            w = math.pi * (1.08 + 0.14 * k)
            r = 8 + (f // 2 + k) % 4
            bild.setze(CX + 1.3 * r * math.cos(w), 9 + r * math.sin(w), GELB)
    if FINDET <= f < KLINGELT:
        tropfen(bild, f, CX - 5, 3)
    # die Maus
    if f < SUCHT:
        x, links = 9, False
        maus(bild, x, 13, f)
    elif f < HORCHT:                                    # sucht hin und her
        x = 9 + 5 * math.sin((f - SUCHT) * 0.28)
        maus(bild, x, 13, f, links=math.cos((f - SUCHT) * 0.28) < 0)
    elif f < SPUCKT - 6:
        x = 9 + 3 * weich(f, HORCHT, FINDET)
        maus(bild, x, 13 - (huepft(f, 2, 7) if klingelt else 0), f)
        if FINDET <= f < KLINGELT - 6:
            ausruf(bild, 17, 2)
    else:
        x = 12 - 7 * weich(f, SPUCKT - 6, SPUCKT + 6)
        maus(bild, x, 13 - (huepft(f, 2, 9) if f > FREUT else 0), f)
    if 6 <= f < HORCHT - 4:                             # sie denkt an ihren Wecker
        oval(bild, 16, 3.5, 8, 3.6, (236, 240, 255))
        wecker(bild, 13, 4, f, klein=True)
        frage(bild, 18, 1, (60, 60, 170))
        bild.setze(11, 8, (236, 240, 255))
    # der Wecker fliegt heraus
    if SPUCKT <= f < LANDET:
        x, y = bogen((f - SPUCKT) / (LANDET - SPUCKT), CX - 18, 9, 15, 9, 1.6)
        wecker(bild, x, y, f, klingelt=True)
    elif f >= LANDET:
        wecker(bild, 15, 9 - (huepft(f + 4, 1, 9) if f > FREUT else 0), f, klingelt=f < FREUT + 10)
    if f > FREUT:
        herzen(bild, f, FREUT, ((7, 3),))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
