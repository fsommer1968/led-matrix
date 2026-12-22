"""Eine einzelne rot-weiß geringelte Socke hüpft traurig an der Wäscheleine entlang, doch die gepunktete passt nicht zu ihr und die blaue auch nicht. Da schaut unter einer Bettdecke ein Bärenfuß in genau der gleichen Socke hervor, und sie schlüpft überglücklich auf den anderen."""
import math

from szene import szene
from _beiwerk import herz, zzz
from _buehne import weich
from _figurinen import bogen
from _form import mal
from _raffen import gerafft
from _schwenk import Blick
from _stell import zu

NAME = "einsame_socke"
TITEL = "Die einsame Socke"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (46, 52, 130), (190, 112, 60), (112, 62, 34)
ROT, WEISS, HOLZ = (240, 40, 60), (255, 255, 255), (214, 138, 78)
DECKE, DECKE_H, KISSEN = (60, 175, 165), (120, 215, 205), (250, 250, 255)
SOCKE = ["ssss..", "ssss..", "ssss..", "ssss..", "ssssss", "ssssss", ".sssss"]
KOPF = [".bb....bb.", "bbbbbbbbbb", "bbbbbbbbbb", "bkkbbbbkkb", "bbbbnnbbbb", "bbbnkknbbb", ".bbbnnbbb."]
KF = {"b": (190, 114, 54), "n": (245, 208, 155), "k": (24, 14, 34)}
H1, H2 = 18, 38                                         # die beiden Socken an der Leine
FUSS1, FUSS2 = 71, 78                                   # die Bärenfüße am Fußende
BETT = 68
ZU1, ZU2, WEITER, SIEHT, SPRINGT, SITZT, ENDE = 34, 78, 118, 150, 168, 182, 254


def muster(art, r, c):
    if art == "ringel":
        return ROT if (r // 1) % 2 == 0 else WEISS
    if art == "punkte":
        return (255, 235, 90) if (r % 2 == 1 and c % 2 == 1) else (150, 70, 220)
    return (60, 130, 245) if r > 1 else (150, 205, 255)


def socke(b, x, y, art, augen=None, links=False, zeilen=SOCKE):
    """Socke mit der Mitte bei x, unterste Zeile y; augen: auf, zu, traurig."""
    x0, y0 = round(x) - 3, round(y) - len(zeilen) + 1
    for r, z in enumerate(zeilen):
        for c, ch in enumerate(z):
            if ch != ".":
                b.setze(x0 + (5 - c if links else c), y0 + r, muster(art, r, c))
    if augen:
        for c in (1, 3) if not links else (2, 4):
            if augen == "zu":
                b.setze(x0 + c, y0 + 2, (60, 20, 60))
            else:
                b.setze(x0 + c, y0 + 1, (20, 12, 36))
                b.setze(x0 + c, y0 + 2, (20, 12, 36))


def fuss(b, x, art, wackelt=0, froh=None):
    """Bärenfuß unter der Decke, Zehen nach oben: 5 breit, 6 hoch."""
    x = round(x)
    for r, z in enumerate((".sss.", "sssss", "sssss", "sssss", "sssss", ".sss.")):
        for c, ch in enumerate(z):
            if ch == ".":
                continue
            if art == "nackt":
                f = KF["n"] if (r == 0 or 2 <= r <= 4 and 1 <= c <= 3) else KF["b"]
            else:
                f = ROT if r % 2 == 0 else WEISS
            b.setze(x - 2 + c + (wackelt if r < 3 else 0), 4 + r, f)
    if froh:
        for c in (1, 3):
            b.setze(x - 2 + c + wackelt, 6, (20, 12, 36))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, BODEN)
        b.rechteck(0, 15, 64, 1, BODEN_D)


def extra(bild, f, leer):
    b = Blick(bild, 48 * weich(f, WEITER, SIEHT + 4))
    for x in range(-2, 56):                             # Wäscheleine
        b.setze(x, 0, (190, 200, 245))
    b.rechteck(56, 0, 1, 14, HOLZ)
    for x, art in ((H1, "punkte"), (H2, "blau")):
        w = round(0.8 * math.sin(f * 0.09 + x))
        socke(b, x + w, 7, art)
        b.setze(x - 2, 0, (255, 215, 60))
        b.setze(x, 0, (255, 215, 60))
    # das Bett mit dem schlafenden Bären
    b.rechteck(BETT - 2, 6, 2, 8, HOLZ)
    b.rechteck(BETT, 11, 44, 2, HOLZ)
    b.rechteck(BETT + 42, 3, 2, 11, HOLZ)
    b.rechteck(BETT, 10, 42, 1, WEISS)
    b.rechteck(BETT + 29, 8, 13, 2, KISSEN)
    mal(b, BETT + 36, 9, KOPF, KF)
    wach = f >= SITZT
    zehen = (f // 6) % 2 if wach and f % 40 < 24 else 0
    fuss(b, FUSS1, "ringel", zehen, wach)
    if wach:
        fuss(b, FUSS2, "ringel", zehen, True)
    else:
        fuss(b, FUSS2, "nackt", 1 if f % 40 < 6 and (f // 2) % 2 else 0)
    for x in range(BETT + 13, BETT + 31):               # die Decke
        h = 4 + round(1.6 * math.sin((x - BETT - 12) / 19 * math.pi)) + ((f // 16) % 2 if x < BETT + 28 else 0)
        b.rechteck(x, 10 - h, 1, h + 1, DECKE_H if (x // 2) % 3 == 0 else DECKE)
    zzz(b, f, BETT + 27, 2)
    # die einsame Socke
    if f < SITZT:
        weg = ((0, -6), (26, 10), (ZU1 + 34, 10), (ZU2 - 8, 29), (WEITER, 29), (SIEHT, 58), (SPRINGT, 60))
        x = weg[-1][1]
        laeuft = False
        for (t0, a), (t1, c) in zip(weg, weg[1:]):
            if t0 <= f < t1:
                x, laeuft = a + (c - a) * (f - t0) / (t1 - t0), a != c
                break
        y = 13 - (round(2.4 * abs(math.sin(f * math.pi / 9))) if laeuft else 0)
        augen = "zu" if zu(f, 44, 12) else "auf"
        for t in (ZU1, ZU2):                            # misst sich mit der anderen und schüttelt den Kopf
            if t <= f < t + 34:
                u = f - t
                if u < 14:
                    y = 13 - 6 * math.sin(math.pi * u / 14)
                elif u < 28:
                    x += (0, 1, 0, -1)[(u // 2) % 4]
                    augen = "zu"
        if SIEHT <= f < SPRINGT:                        # da, der gleiche Ringel!
            y = 13 - round(3 * abs(math.sin((f - SIEHT) * math.pi / 7)))
        if f < SPRINGT:
            socke(b, x, y, "ringel", augen)
        else:                                           # hinein
            p = (f - SPRINGT) / (SITZT - SPRINGT)
            sx, sy = bogen(p, 60, 13, FUSS2, 9, 5)
            socke(b, sx, max(6, sy), "ringel", "auf", zeilen=SOCKE if p < 0.5 else ["......", ".ssss.", "ssssss", "ssssss", "ssssss", ".ssss."])
    else:
        for t, hx in ((SITZT + 4, FUSS1 + 4), (SITZT + 32, FUSS1 + 4)):
            u = f - t
            if 0 <= u < 26:
                herz(b, hx, max(0, 2 - u // 8))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 230)
