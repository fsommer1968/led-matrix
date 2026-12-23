"""Der Hase schleppt schwitzend einen riesigen Goldklumpen und tauscht ihn gegen ein Schwein, das nicht laufen will, das Schwein gegen eine Gans, die ihn zwickt, und die Gans gegen einen einzigen Luftballon. Der hebt ihn hoch hinauf ins Feuerwerk, und er ist der glücklichste Hase der Welt."""
import math

from szene import szene
from _allerlei import schwein
from _beiwerk import ausruf, baer, tropfen
from _buehne import huepft, scheibe, weich
from _figurinen import bogen, hase, wichtel
from _form import mal
from _gestalten import maus
from _manege import GANS, GANSF, herzen, tier
from _raffen import gerafft
from _strahlen import strahlen

NAME = "gluckstausch"
TITEL = "Hase im Glück"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCHATTEN = (22, 34, 112), (225, 232, 250), (120, 136, 192)
GOLD = [".gggggg.", "ghhggggg", "ghgggggd", "ggggggdd", ".ggggdd."]
GF = {"g": (255, 205, 40), "h": (255, 250, 190), "d": (210, 140, 20)}
HX = 13
TAUSCH1, STUR, TAUSCH2, ZWICKT, TAUSCH3, STEIGT, ENDE = 34, 62, 88, 116, 142, 178, 254


def boden(f):
    return 14 + round(8 * weich(f, STEIGT, STEIGT + 26))


def hinten(bild, f, leer):
    for b, y in ((bild, boden(f)), (leer, 14)):
        b.rechteck(0, 0, 64, 16, NACHT)
        b.rechteck(0, y, 64, 1, SCHNEE)
        b.rechteck(0, y + 1, 64, 16, SCHATTEN)
    for n in range(5):
        strahlen(bild, f, STEIGT + 4 + 12 * n, (44, 9, 56, 46, 8)[n], (5, 6, 10, 6, 8)[n], ((255, 250, 210), ((255, 90, 130), (255, 220, 80), (110, 230, 160), (130, 200, 255), (255, 140, 230))[n]), 5, NACHT, 32)


def ballon(b, x, y, schnur=5):
    x, y = round(x), round(y)
    scheibe(b, x, y, 2.5, (255, 60, 80))
    b.setze(x - 1, y - 1, (255, 255, 255))
    for k in range(schnur):
        b.setze(x, y + 3 + k, (230, 235, 255))


def besuch(f, t):
    """Der Tauschpartner kommt von rechts (ab t-20), tauscht bei t und geht wieder; liefert x oder None."""
    if t - 20 <= f < t + 34:
        return 46 + 28 * (1 - weich(f, t - 20, t - 4)) + 28 * weich(f, t + 14, t + 34)
    return None


def extra(bild, f, leer):
    # Goldklumpen: auf dem Kopf des Hasen, dann beim Wichtel
    hy, wackel = 13, 0
    if f < TAUSCH1:
        wackel = 1 if (f // 6) % 2 else 0
        mal(bild, HX + wackel, 5, GOLD, GF)
        tropfen(bild, f, HX + 6, 6, (170, 225, 255))
        tropfen(bild, f + 4, HX - 5, 6, (170, 225, 255), -1)
    x = besuch(f, TAUSCH1)
    if x is not None:
        wichtel(bild, x, 13, f, links=f < TAUSCH1 + 14, geht=not TAUSCH1 - 4 <= f < TAUSCH1 + 14, froh=f > TAUSCH1)
        if f >= TAUSCH1 + 12:
            mal(bild, x, 4, GOLD, GF)
        elif f >= TAUSCH1:
            gx, gy = bogen((f - TAUSCH1) / 12, HX, 5, x, 4, 2)
            mal(bild, gx, max(4, gy), GOLD, GF)
    # das Schwein
    if TAUSCH1 - 20 <= f < TAUSCH2 + 34:
        if f < TAUSCH1:
            sx = 34 + 28 * (1 - weich(f, TAUSCH1 - 20, TAUSCH1 - 4))
        elif f < TAUSCH2:
            sx = 34 - 5 * weich(f, TAUSCH1, TAUSCH1 + 14)
        else:
            sx = 29 + 43 * weich(f, TAUSCH2, TAUSCH2 + 30)  # hinter der Gans vorbei
        stur = STUR <= f < TAUSCH2
        schwein(bild, sx, 13, f, links=f < TAUSCH2, geht=f < TAUSCH1 or f >= TAUSCH2, zu_=stur and (f // 12) % 2 == 0)
        if TAUSCH1 + 12 <= f < TAUSCH2:                 # der Hase zieht am Strick, es rührt sich nicht
            zieht = (f // 4) % 2 if stur else 0
            bild.linie(HX + 3 - 3 * (f >= STUR) - zieht, 10, round(sx) - 5, 11, (255, 235, 160))
    y = besuch(f, TAUSCH2)
    if y is not None:
        baer(bild, y + 8, 13, f, froh=f > TAUSCH2)
    # die Gans
    if TAUSCH2 - 20 <= f < TAUSCH3 + 48:
        if f < TAUSCH2:
            gx = 43 + 28 * (1 - weich(f, TAUSCH2 - 20, TAUSCH2 - 4))
        elif f < TAUSCH3:
            gx = 43 - 20 * weich(f, TAUSCH2 + 10, TAUSCH2 + 26)
            if f >= ZWICKT:
                gx = 23 - (2 if (f // 5) % 3 == 0 else 0)
        else:
            gx = 23 + 10 * weich(f, TAUSCH3, TAUSCH3 + 14) + 40 * weich(f, TAUSCH3 + 16, TAUSCH3 + 46)
        hoch = huepft(f, 2, 5) if TAUSCH2 + 10 <= f < TAUSCH2 + 26 else 0
        tier(bild, gx, 13 - hoch, f, GANS, GANSF, links=f < TAUSCH3, geht=f < TAUSCH2 + 26 or f >= TAUSCH3)
    # die Maus mit dem Ballon
    m = besuch(f, TAUSCH3)
    if m is not None:
        maus(bild, m, 13, f, links=f < TAUSCH3 + 14)
        if f < TAUSCH3:
            ballon(bild, m - 5, 4, 6)
    # der Hase
    hx = HX
    zwick = ZWICKT <= f < TAUSCH3
    if STUR <= f < TAUSCH2:
        hx = HX - 3 - (f // 4) % 2
    elif zwick:
        hy = 13 - huepft(f, 3, 5)
        hx = HX - 2
        ausruf(bild, 4, 1, (255, 80, 80))
    if TAUSCH3 <= f < STEIGT:                           # der Ballon wandert zu ihm
        p = weich(f, TAUSCH3, TAUSCH3 + 14)
        ballon(bild, 41 - 23 * p, 4, 6)
        bild.rechteck(HX + 3, 9, 2, 1, (246, 246, 255)) if p == 1 else None
    if f >= STEIGT:
        u = f - STEIGT
        hx = HX + 14 * weich(f, STEIGT, STEIGT + 30) + 3 * math.sin(u * 0.08)
        hy = 13 + (f // 12) % 2
        ballon(bild, hx + 5, hy - 9, 6)
        bild.rechteck(round(hx) + 3, hy - 4, 2, 1, (246, 246, 255))
    hase(bild, hx, hy, f, froh=f >= TAUSCH3 + 14)
    if f > STEIGT + 10:
        herzen(bild, f, STEIGT + 10, ((34, 9),), farbe=(255, 80, 140))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 204)
