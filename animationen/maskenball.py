"""Auf dem Silvesterball trägt die Maus eine Katzenmaske und der Kater eine Mausmaske, da kommt der Kater herein, erschrickt vor der großen Katze und flieht. Die Maus jagt ihn im Kreis, bis um Mitternacht beide die Masken abnehmen und lachen."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import huepft, weich
from _form import mal, strich
from _gestalten import maus
from _raffen import gerafft
from _stell import stell, zimmer
from _strahlen import strahlen

NAME = "maskenball"
TITEL = "Der Maskenball"
MODELL = "Opus 5.6"

WAND = (58, 34, 110)
KATZE = ["o.....o", "oo...oo", "ooooooo", "ogkogko", "oownwoo", "wwwwwww", ".ooooo."]
MAUSM = ["pp...pp", "ppp.ppp", "pbbbbbp", ".bkbkb.", ".bbbbb.", "..bnb..", "...b..."]
MF = {"o": (255, 140, 40), "g": (120, 255, 120), "k": (20, 12, 36), "w": (255, 245, 230), "n": (255, 90, 130), "p": (255, 130, 170), "b": (196, 198, 224)}
STAB = (240, 205, 130)
MAUS_X = 14
KOMMT, SIEHT, JAGD, ENDE_JAGD, UHR, AB, ENDE = 14, 44, 58, 146, 156, 168, 254
WIMPEL = ((255, 90, 160), (255, 215, 60), (90, 190, 255), (110, 230, 130))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for b in (bild, leer):
        for x in range(64):                             # Wimpelkette
            if not 25 <= x <= 39 and x % 7 < 4:
                b.setze(x, 0, WIMPEL[(x // 7) % 4])
        b.rechteck(25, 0, 15, 8, (214, 142, 84))        # Fenster
        b.rechteck(26, 0, 13, 7, (12, 16, 64))
    if f >= UHR:
        for n in range(4):
            strahlen(bild, f, UHR + 24 * n, (32, 30, 35, 31)[n], 3, (((255, 215, 70), (255, 80, 120)), ((120, 235, 255), (255, 215, 70)), ((140, 240, 140), (255, 240, 200)))[n % 3], 3, (12, 16, 64), 24)
        bild.rechteck(25, 7, 15, 1, (214, 142, 84))


def maske(bild, x, y, z):
    mal(bild, x, y, z, MF)


def maus_als_katze(bild, x, y, f, links, hoch=0):
    """Winzige Maus, vor dem Gesicht die große Katzenmaske am Stab."""
    maus(bild, x, y, f, links=links, schal=(255, 80, 110))
    s = -1 if links else 1
    strich(bild, [(x + 2 * s, y - 1), (x + 3 * s, y - 4)], STAB)
    maske(bild, x + 2 * s, y - 3 - hoch, KATZE)


def kater_als_maus(bild, x, y, f, links, haltung="steht", hoch=0):
    """Großer Kater mit Mausmaske."""
    stell(bild, "kater", x, y, haltung, (f // 4) % 2, links=links)
    s = -1 if links else 1
    maske(bild, x + 4 * s, y - 3 - hoch, MAUSM)


def runde(s):
    """Ort auf der Jagdrunde: rechts hinaus und links wieder herein."""
    return s % 104 - 18


def extra(bild, f, leer):
    if f < JAGD:
        # die Maus tanzt mit ihrer Maske
        hopp = huepft(f, 2, 9) if f < SIEHT else 0
        maus_als_katze(bild, MAUS_X + (round(math.sin(f * 0.17)) if f < SIEHT else 0), 13 - hopp, f, False)
        if f >= KOMMT:                                  # der Kater kommt herein
            x = 74 - 25 * weich(f, KOMMT, SIEHT - 4)
            if f < SIEHT:
                kater_als_maus(bild, x, 13, f, True, "geht")
            else:
                kater_als_maus(bild, 50 + (f // 2) % 2, 13 - round(2 * abs(math.sin((f - SIEHT) * math.pi / 14))), f, True, "buckel")
                ausruf(bild, 57, 2)
    elif f < ENDE_JAGD:                                 # verkehrte Welt: der Kater flieht, die Maus hinterher
        u = f - JAGD
        if u < 10:
            kater_als_maus(bild, 50 + 2.6 * u, 13, f, False, "rennt")
            maus_als_katze(bild, MAUS_X + 2.6 * u, 13 - (f // 3) % 2, f, False)
        else:
            s = 94 + 2.6 * (u - 10)
            kater_als_maus(bild, runde(s), 13, f, False, "rennt")
            maus_als_katze(bild, runde(s - 36), 13 - (f // 3) % 2, f, False)
    else:                                               # Mitternacht: sie stehen sich gegenüber, Masken ab
        p = weich(f, ENDE_JAGD, UHR)
        kx = 72 - 23 * p
        mx = -10 + 25 * p
        ab = f >= AB
        if not ab:
            maus_als_katze(bild, mx, 13, f, False)
            kater_als_maus(bild, kx, 13, f, True, "steht")
        else:
            q = weich(f, AB, AB + 12)
            lacht = f > AB + 34
            hopp = huepft(f, 2, 9) if lacht else 0
            tritt = 12 * weich(f, AB + 34, AB + 50)
            stell(bild, "kater", kx - tritt * 0.4, 13 - (huepft(f + 4, 1, 9) if lacht else 0), "steht", 0, links=True)
            maus(bild, mx + tritt, 13 - hopp, f, schal=(255, 80, 110), zu_=lacht and (f // 9) % 2 == 1)
            # die Masken liegen daneben auf dem Boden
            maske(bild, mx + 2 + (5 - mx - 2) * q, 10 + 3 * q - 4 * math.sin(math.pi * q), KATZE)
            maske(bild, kx - 4 + (59 - kx + 4) * q, 10 + 3 * q - 4 * math.sin(math.pi * q), MAUSM)
            if AB + 12 <= f < AB + 32:
                ausruf(bild, 20, 3)
                ausruf(bild, 52, 1)
            if f >= AB + 52:
                herz(bild, 35, 9)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 236)
