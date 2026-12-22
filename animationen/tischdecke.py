"""Die Maus zieht mit einem Ruck die Decke unter dem gedeckten Tisch weg, und alles bleibt stehen, der Kater macht es ihr nach und zieht noch viel kräftiger. Da fliegt alles hoch und landet auf ihm, auf seinem Kopf sitzt die Torte, und die Maus nascht ihm die Kirsche herunter."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import huepft, weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _requisiten import katerkopf
from _schwenk import Blick
from _stell import zu

NAME = "tischdecke"
TITEL = "Der Trick mit der Tischdecke"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D, TISCH, TISCH_D = (44, 34, 104), (190, 112, 60), (112, 62, 34), (214, 142, 84), (150, 92, 56)
ROT, WEISS = (235, 50, 80), (250, 250, 255)
TORTE = ["...rr...", "...rr...", ".wwwwww.", "pwpwwpwp", "pppppppp", "eeeeeeee"]
TASSE = ["ccccc", "ccccc.", ".ccc."]
APFEL = [".g.", "aaa", "aaa"]
TF = {"r": (230, 20, 50), "w": (255, 250, 245), "p": (255, 150, 200), "e": (230, 170, 100), "c": (90, 190, 255), "g": (90, 210, 90), "a": (120, 220, 80)}
LEIB = ["oooooo..", "oooooooo", "oooooooo", "oooooooo", ".oo..oo."]
OF = {"o": (255, 140, 40)}
T1, T2 = 20, 88                                         # Mitte der beiden Tische auf der Bühne
PLATTE = 8                                              # Zeile der Tischplatte
SACHEN = ((TORTE, 0), (TASSE, -8), (APFEL, 7))          # was auf dem Tisch steht, Abstand von der Mitte
FASST, RUCK, STEHT, SCHWENK, NIMMT, REISST, FLIEGT, LIEGT, KOMMT, NASCHT, ENDE = 24, 40, 50, 86, 112, 136, 142, 166, 182, 204, 254


def blick_x(f):
    return round(66 * weich(f, SCHWENK, SCHWENK + 18))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, BODEN)
        b.rechteck(0, 15, 64, 1, BODEN_D)
    tisch(leer, T1)


def tisch(b, cx, schief=0):
    b.rechteck(cx - 12, PLATTE, 25, 1, TISCH)
    for x in (cx - 10, cx + 9):
        b.rechteck(x, PLATTE + 1, 2, 5, TISCH_D)


def decke(b, x0, x1, faellt=3):
    """Rot-weiß karierte Decke auf der Platte, hängt vorn herunter."""
    for x in range(round(x0), round(x1) + 1):
        for k in range(faellt + 1):
            b.setze(x, PLATTE + k, ROT if (x // 2 + k // 2) % 2 else WEISS)


def tuch(b, x, y, f):
    """Die herausgezogene Decke als wehendes Tuch von der Hand bei (x, y)."""
    for k in range(9):
        w = round(1.3 * math.sin(f * 0.5 + k * 0.7))
        for j in range(3):
            b.setze(x + k, y + w + j, ROT if (k // 2 + j // 2) % 2 else WEISS)


def geschirr(b, cx, f, wackelt=False):
    for n, (z, dx) in enumerate(SACHEN):
        w = (0, 1, 0, -1)[(f + n) % 4] if wackelt else 0
        mal(b, cx + dx + w + 0.5, PLATTE - 1, z, TF)


def kater(b, x, y, f, links=True, zu_=False, platt=False, zieht=False):
    x, y = round(x), round(y)
    s = -1 if links else 1
    z = list(LEIB)
    if zieht and (f // 3) % 2:
        z[-1] = "oo..oo.."
    mal(b, x - 3 * s, y, z, OF)
    for k in range(4):
        b.setze(x - s * (8 + (1 if k > 1 and (f // 6) % 2 else 0)), y - 2 - k, OF["o"])
    katerkopf(b, x + 2 * s + 0.5, y - 3, blick=s, zu_=zu_ or zu(f, 46, 12))


def extra(bild, f, leer):
    b = Blick(bild, blick_x(f), 0)
    # erster Tisch: die Maus kann es
    if f < SCHWENK + 18:
        tisch(b, T1)
        weg = weich(f, RUCK, RUCK + 5)
        if weg < 1:
            decke(b, T1 - 12 + 24 * weg, T1 + 12, 3)
        geschirr(b, T1, f, RUCK <= f < RUCK + 10)
        mx = 72 - 34 * weich(f, 2, FASST) if f < FASST else 38
        my = 13
        if RUCK <= f:
            mx = 38 + 8 * weich(f, RUCK, RUCK + 5)
        if f < FASST:
            my -= (f // 3) % 2
        verbeugt = STEHT + 6 <= f < STEHT + 14 or STEHT + 20 <= f < STEHT + 28
        maus(b, mx, my, f, links=True, schal=(255, 210, 60), zu_=verbeugt)
        if FASST <= f < RUCK:                           # sie packt den Zipfel
            b.rechteck(33, PLATTE + 2, 3, 2, ROT)
            b.setze(35, 11, (255, 120, 160))
        elif RUCK <= f:
            tuch(b, mx + 3, 9 - (2 if f < STEHT + 4 else 0), f if f < STEHT + 12 else 0)
        if STEHT + 2 <= f < SCHWENK:                    # nichts ist umgefallen
            for k in range(4):
                if (f // 4 + k) % 3 == 0:
                    b.setze(T1 - 12 + 8 * k, 1 + k % 2, (255, 240, 130))
                    b.setze(T1 - 11 + 8 * k, 1 + k % 2, (255, 240, 130))
    # zweiter Tisch: der Kater auch?
    if f >= SCHWENK:
        kx = T2 + 24
        if f < REISST:
            tisch(b, T2)
            decke(b, T2 - 12, T2 + 12, 3)
            geschirr(b, T2, f, f >= NIMMT + 8 and (f // 4) % 2)
            zieht = f >= NIMMT
            x = kx - 2 + (weich(f, NIMMT + 6, REISST) * 2)
            kater(b, x, 13, f, zieht=zieht)
            if zieht:                                   # er packt den Zipfel mit den Zähnen
                b.rechteck(T2 + 12, PLATTE + 1, round(x) - 5 - T2 - 12, 2, ROT)
                b.rechteck(T2 + 14, PLATTE + 1, 2, 1, WEISS)
        else:
            x = kx + 2
            tisch(b, T2)
            kater(b, x, 13, f, zu_=REISST <= f < LIEGT + 4)
            # die Decke liegt über seinem Rücken
            if f >= REISST + 4:
                for k in range(7):
                    for j in range(3 if k % 2 else 2):
                        b.setze(x + 1 + k, 9 + j, ROT if (k // 2 + j // 2) % 2 else WEISS)
            # alles fliegt in hohem Bogen und landet auf ihm
            ziele = ((x - 1.5, 5), (x + 12, 13), (x - 10, 13))
            for n, (z, dx) in enumerate(SACHEN):
                t = REISST + 2 + 3 * n
                u = min(1, max(0, (f - t) / 20))
                gx, gy = bogen(u, T2 + dx, PLATTE - 1, ziele[n][0], ziele[n][1], 7 if n else 5)
                zz = list(z)
                if 0.15 < u < 0.85 and n and (f // 3) % 2:
                    zz = zz[::-1]
                if n == 0 and f >= NASCHT:
                    zz = zz[2:]
                if n == 0:
                    gy = max(5, gy) if u == 1 else max(4, gy)
                mal(b, gx, gy, zz, TF)
            if FLIEGT <= f < LIEGT:
                ausruf(b, round(x) + 7, 0)
    # die Maus holt sich die Kirsche
    if f >= KOMMT:
        x = T2 + 26
        start, ziel = 66 + 4, x - 10
        p = weich(f, KOMMT, NASCHT - 8)
        if f < NASCHT - 8:
            mx, my = start + (ziel - 8 - start) * p, 13 - (f // 3) % 2
        elif f < NASCHT + 6:                            # hüpft hoch und schnappt zu
            q = (f - NASCHT + 8) / 14
            mx, my = ziel - 8 + 4 * math.sin(math.pi * q), 13 - 8 * math.sin(math.pi * q)
        else:
            mx, my = ziel - 8, 13 - (huepft(f, 2, 8) if f > NASCHT + 14 else 0)
        maus(b, mx, my, f, schal=(255, 210, 60), zu_=f > NASCHT + 14 and (f // 9) % 2 == 1)
        if f >= NASCHT:
            b.rechteck(round(mx) + 3, round(my) - 2, 2, 2, (230, 20, 50))
        if f >= NASCHT + 12:
            herz(b, 96, 2 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 226)
