"""Der Kater schaufelt seinen Schnee über den Zaun zum Hund, und der Hund schaufelt ihn wieder zurück, immer schneller fliegt er hin und her. Da klettert die Maus auf den Zaun, und der ganze Schnee bleibt an ihr hängen, bis sie ein kleiner Schneemann ist, sie niest, und nun lachen alle drei."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, weich
from _figurinen import bogen
from _form import oval
from _gestalten import maus
from _raffen import gerafft
from _truhe import hund, kater

NAME = "schneeschieber_streit"
TITEL = "Der Streit am Gartenzaun"
MODELL = "Opus 5.6"

HIMMEL = (52, 92, 196)
WEISS, KANTE = (250, 252, 255), (176, 194, 244)
# (Abwurf, Dauer, Richtung) zuerst über den Zaun, dann auf die Maus
WUERFE = ((16, 18, 1), (40, 18, -1), (62, 16, 1), (82, 16, -1), (100, 14, 1), (116, 14, -1))
TREFFER = ((146, 9, 1), (158, 9, -1), (170, 9, 1), (182, 9, -1))
KOMMT, OBEN, NIEST, FREI, ENDE = 128, 140, 206, 212, 254
KX, HX = 10, 54


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def schaufel(b, x, y, s, hoch):
    """Schneeschaufel vor dem Tier; s = Richtung, hoch = 0 am Boden bis 1 oben."""
    bx, by = x + s * (6 - 1 * hoch), 13 - 6 * hoch
    b.linie(round(x), round(y), round(bx), round(by), (255, 214, 150))
    b.rechteck(round(bx) - (0 if s > 0 else 2), round(by) - 1, 3, 2, (255, 80, 110))


def haufen(b, x, h):
    if h > 0.4:
        for k in range(round(h)):
            w = round(4.5 * (1 - k / (h + 1.2)))
            b.rechteck(x - w, 13 - k, 2 * w + 1, 1, WEISS)
            b.setze(x + w, 13 - k, KANTE)


def klumpen(b, x, y):
    b.rechteck(round(x) - 1, round(y) - 1, 4, 3, WEISS)
    b.rechteck(round(x) - 2, round(y), 1, 1, WEISS)
    b.rechteck(round(x), round(y) + 1, 3, 1, KANTE)


def extra(bild, f, leer):
    alle = WUERFE + TREFFER
    # wie viel Schnee liegt wo? (links beim Kater, rechts beim Hund)
    li, re = 4.0, 1.0
    for t, d, s in WUERFE:
        if s > 0:
            li, re = li - 3 * (f >= t), re + 3 * (f >= t + d)
        else:
            li, re = li + 3 * (f >= t + d), re - 3 * (f >= t)
    li, re = max(1, li), max(1, re)
    lacht = f >= FREI + 6
    # Kater und Hund
    hk, hh = (round(abs(math.sin(f * 0.35 + k))) if lacht else 0 for k in (0, 1))
    kater(bild, KX, 13 - hk, f, augen="zu" if lacht and (f // 10) % 2 else "auf", maul="auf" if lacht else "zu")
    hund(bild, HX, 13 - hh, f, links=True, froh=lacht)
    haufen(bild, 23, li)
    haufen(bild, 41, re)
    for s, x in ((1, 16), (-1, 47)):
        hub = 0
        for t, d, r in alle:
            if r == s:
                hub = max(hub, weich(f, t - 5, t) - weich(f, t + 2, t + 8))
        if not lacht:
            schaufel(bild, x, 10, s, hub)
    # die Maus klettert hinter dem Zaun hinauf
    schnee = sum(f >= t + d for t, d, _ in TREFFER) if f < NIEST else 0
    if f >= KOMMT:
        y = 13 - 6 * weich(f, KOMMT, OBEN)
        zittert = (1 if f % 2 else 0) if NIEST - 10 <= f < NIEST else 0
        if schnee < 3:
            maus(bild, 32 + zittert, round(y) - (round(abs(math.sin(f * 0.35 + 2))) if lacht else 0), f, zu_=lacht and (f // 9) % 2 == 0)
            if schnee:
                bild.rechteck(30, 3, 3, 1, WEISS)       # Schneehaube und Schneebauch
                if schnee > 1:
                    bild.rechteck(29, 6, 6, 2, WEISS)
        else:                                           # ein kleiner Schneemann
            x = 32 + zittert
            oval(bild, x, 6, 4 if schnee > 3 else 3.4, 1.4, WEISS)
            oval(bild, x, 3, 2.4, 1.6, WEISS)
            bild.rechteck(x - 2, 1, 5, 1, (90, 50, 160))    # der Hut
            bild.rechteck(x - 1, 0, 3, 1, (90, 50, 160))
            bild.setze(x - 1, 3, (20, 16, 40))
            bild.setze(x + 1, 3, (20, 16, 40))
            bild.setze(x, 4, (255, 120, 30))
            bild.setze(x, 6, (20, 16, 40))
    # der Zaun
    for x in (28, 31, 34):
        bild.rechteck(x, 9, 2, 5, (255, 196, 140))
        bild.setze(x, 8, (255, 220, 180))
        bild.setze(x + 1, 8, (255, 220, 180))
    bild.rechteck(27, 11, 10, 1, (214, 130, 90))
    # der fliegende Schnee
    for t, d, s in WUERFE:
        if t <= f < t + d:
            klumpen(bild, *bogen((f - t) / d, 32 - s * 10, 9, 32 + s * 9, 11, 7.6))
    for t, d, s in TREFFER:
        if t <= f < t + d:
            klumpen(bild, *bogen((f - t) / d, 32 - s * 10, 7, 32 - s * 4, 5, 1))
    # Hatschi: der Schnee fliegt nach beiden Seiten davon
    u = f - NIEST
    if 0 <= u < 16:
        for s in (-1, 1):
            for k in range(6):
                bild.rechteck(round(32 + s * (4 + u * (0.35 + 0.13 * k))), min(13, round(5 - 0.5 * k + 0.045 * u * u)), 2 if k % 2 else 1, 1, WEISS)
    if f >= NIEST + 12:                                 # beide haben eine Haube auf dem Kopf
        bild.rechteck(KX, 4 - hk, 3, 2, WEISS)
        bild.rechteck(HX - 3, 4 - hh, 3, 1, WEISS)
    if OBEN <= f < TREFFER[0][0]:
        ausruf(bild, 38, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
