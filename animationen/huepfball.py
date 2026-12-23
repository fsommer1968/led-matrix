"""Zwei Mäuse hopsen auf ihren Hüpfbällen durch den Schnee, und der Igel will auch, doch kaum sitzt er, macht es pfft, und der Ball saust mit ihm kreuz und quer durch die Luft. Da rollt ihm die eine Maus einen dicken Schneeball hin, der platzt nicht, und nun hopst der Igel mit."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, weich
from _figurinen import bogen
from _form import mal
from _fundgrube import IGELF, huepfball
from _gestalten import maus
from _manege import IGEL
from _pfad import pfad
from _raffen import gerafft
from _werkbank import gedreht

NAME = "huepfball"
TITEL = "Der Igel auf dem Hüpfball"
MODELL = "Opus 5.6"

HIMMEL = (48, 88, 196)
ROT, BLAU, GRUEN, WEISS, KANTE = (255, 70, 90), (90, 210, 255), (90, 220, 110), (250, 252, 255), (180, 198, 246)
SPRINGT, PFFT, FLUG, LIEGT, HOLT, ROLLT, STEIGT, HOPST, ENDE = 40, 56, 62, 118, 130, 164, 176, 190, 254
IX = 38
IF = {"s": IGELF["s"], "S": IGELF["h"], "g": IGELF["g"], "k": IGELF["k"], "n": IGELF["n"]}
WEG = [(FLUG, IX, 7), (FLUG + 8, 55, 4), (FLUG + 16, 58, 10), (FLUG + 23, 44, 9), (FLUG + 30, 34, 4), (FLUG + 38, 48, 3), (FLUG + 46, 58, 6), (LIEGT, 46, 11)]


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def hops(f, versatz=0, takt=14):
    """(Höhe über dem Boden, wie platt der Ball ist)"""
    t = ((f + versatz) % takt) / takt
    h = 2 * math.sin(math.pi * t)
    return h, max(0, 1 - h) if t < 0.12 or t > 0.88 else 0


def igel(b, x, y, f, links=True, zu_=False, froh=False):
    z = list(IGEL)
    if zu_ or f % 50 in (10, 11, 12) or froh and (f // 9) % 2:
        z = [r.replace("k", "g") for r in z]
    mal(b, x, y, z, IF, links)


def extra(bild, f, leer):
    # die beiden Mäuse auf ihren Bällen
    holt = HOLT <= f < ROLLT + 8
    for n, (x, farbe) in enumerate(((6, ROT), (19, BLAU))):
        if n == 1 and holt:                             # sie steigt ab und rollt den Schneeball herbei
            huepfball(bild, 19, 13, farbe)
            continue
        hebt, platt = hops(f, 6 * n)
        sitz = huepfball(bild, x, 13 - round(hebt), farbe, platt=platt)
        maus(bild, x - 1, sitz - 1, f, zu_=f > HOPST and (f // 9) % 2 == n, versatz=6 * n)
    if holt:
        u = weich(f, HOLT + 4, ROLLT)
        mx = 19 + 8 * weich(f, HOLT, HOLT + 6) + 9 * u - 17 * weich(f, ROLLT + 1, ROLLT + 8)
        maus(bild, mx, 13 - (f // 3) % 2, f, links=f > ROLLT)
    # der grüne Ball und der Igel
    if f < SPRINGT:
        huepfball(bild, IX, 13, GRUEN)
        igel(bild, 54, 13 - (1 if f > 20 and (f // 5) % 2 else 0), f)
    elif f < PFFT:
        u = (f - SPRINGT) / (PFFT - SPRINGT)
        huepfball(bild, IX, 13, GRUEN)
        x, y = bogen(u, 54, 13, IX, 7, 1.4)
        igel(bild, x, y, f)
    elif f < FLUG:                                      # pfft, der Ball zittert und wird schlaff
        huepfball(bild, IX + (f % 2), 13, GRUEN, platt=f % 2)
        igel(bild, IX + (f % 2), 7, f)
    elif f < LIEGT:
        x, y = pfad(f, WEG)
        w = 2 * math.pi * weich(f, FLUG + 6, FLUG + 30) + math.pi * 2 * weich(f, FLUG + 32, LIEGT - 4)
        r = 2.4 - 1.6 * weich(f, FLUG, LIEGT)
        for k in range(4):                              # die Luft pfeift hinten hinaus
            q = pfad(f - 4 - 2 * k, WEG)
            if (f + k) % 3 and f - 4 - 2 * k > FLUG:
                bild.setze(q[0], q[1] + 3, (220, 235, 255))
        for q in range(-3, 4):
            for v in range(-3, 4):
                bx, by = round(x - 4.2 * math.sin(w)) + q, round(y + 4.2 * math.cos(w)) + v
                if math.hypot(q, v) <= r + 0.3 and by <= 13:
                    bild.setze(bx, by, GRUEN)
        gedreht(bild, x, y, IGEL, IF, w, links=True)
    else:
        lappen = f < STEIGT
        x, y = 46, 13
        if ROLLT <= f:
            u = min(1, max(0, (f - STEIGT) / 12))
            x, y = bogen(u, 46, 13, 38, 7, 2.4) if f >= STEIGT else (46, 13)
        hebt, platt = hops(f, 0) if f >= HOPST else (0, 0)
        if f >= HOLT + 4:                               # der Schneeball
            sx = 30 + 8 * weich(f, HOLT + 4, ROLLT)
            sy = 13 - round(min(1.6, hebt * 0.55))
            for yy, w in ((0, 2), (1, 3), (2, 3), (3, 3), (4, 2)):
                bild.rechteck(round(sx) - w, sy - yy, 2 * w + 1, 1, WEISS)
            a = (sx - 30) * 0.6
            bild.setze(sx + 1.6 * math.cos(a), sy - 2 + 1.6 * math.sin(a), KANTE)
            bild.setze(sx - 1.6 * math.cos(a), sy - 2 - 1.6 * math.sin(a), KANTE)
            if f >= HOPST:
                y = sy - 5
        igel(bild, x, y, f, zu_=LIEGT <= f < LIEGT + 10, froh=f > HOPST)
        if lappen:                                      # der leere Ball liegt daneben
            bild.rechteck(54, 13, 5, 1, GRUEN)
            bild.setze(55, 12, GRUEN)
        u = f - LIEGT
        if 0 <= u < 12:
            for s in (-1, 1):
                for k in range(3):
                    bild.setze(46 + s * (6 + u * (0.2 + 0.12 * k)), 13 - (2 + k) * math.sin(math.pi * u / 12), WEISS)
        if ROLLT <= f < STEIGT + 2:
            ausruf(bild, 46, 1)
    if PFFT <= f < FLUG + 4:
        ausruf(bild, 28, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 240)
