"""Zwei Spatzen frieren auf dem Ast, da steht im Garten ein neues oranges Vogelhaus mit zwei runden grünen Fenstern. Neugierig setzen sie sich auf das Dach, da blinzeln die Fenster, denn es ist der große Kater, der sich ein Dach aufgesetzt hat. Sie flattern davon, doch er wollte nur Besuch und schaut traurig, da kommen sie zurück und bleiben bei ihm."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import scheibe, weich
from _figurinen import zittern
from _raffen import gerafft
from _setzkasten import herzchen, nacht
from _wunderkammer import spatz

NAME = "falsches_vogelhaus"
TITEL = "Das Vogelhaus blinzelt"
MODELL = "Opus 5.6"

HIMMEL = (40, 96, 196)
FELL, STREIF, DACH, DACH_H = (255, 140, 40), (206, 92, 24), (190, 36, 70), (240, 80, 100)
AUGE, K, ROSA, CREME = (170, 255, 140), (24, 14, 36), (255, 90, 130), (255, 245, 230)
HX = 43
AST = ((9, 6), (16, 6))                                 # hier sitzen die Spatzen (Mitte, Zeile der Füße)
DACHPLATZ = ((39, 4), (47, 4))
FLUG, SITZT, BLINZELT, WACH, FORT, WEG, TRAURIG, WIEDER, DA, ENDE = 36, 60, 88, 104, 112, 134, 142, 178, 204, 264


def hinten(bild, f, leer):
    nacht(bild, leer, (), himmel=HIMMEL)


def haus(b, f):
    kater = f >= WACH                                   # jetzt sieht man, wer es ist
    b.rechteck(HX - 8, 7, 17, 7, FELL)
    if kater:                                           # der Schwanz wedelt hinter ihm
        w = (f // 7) % 2
        b.rechteck(HX + 9, 12, 5, 2, FELL)
        b.rechteck(HX + 13, 9 - w, 2, 4 + w, FELL)
        b.rechteck(HX + 13 + (1 if w else 0), 8 - w, 2, 1, CREME)
        for s in (-1, 1):                               # die Ohren schauen unter dem Dach hervor
            b.rechteck(HX + s * 9 - 1, 4, 3, 2, FELL)
            b.setze(HX + s * 9, 3, FELL)
            b.setze(HX + s * 9, 4, (255, 150, 160))
    lid = 0
    if BLINZELT <= f < WACH:
        u = (f - BLINZELT) % 8
        lid = 3 if u in (0, 1, 2) else 0
    froh = f >= DA
    traurig = TRAURIG <= f < WIEDER + 12
    zu_ = froh and (f // 16) % 3 != 2 or kater and not froh and f % 46 in (3, 4, 5)
    for s in (-1, 1):
        ex = HX + s * 4
        if zu_:
            b.rechteck(ex - 1, 9, 3, 1, K)
            if froh:
                b.setze(ex - 2, 10, K)
                b.setze(ex + 2, 10, K)
            continue
        scheibe(b, ex, 10, 2.3, AUGE)
        if lid:
            b.rechteck(ex - 2, 8, 5, 2, STREIF)
            b.rechteck(ex - 2, 10, 5, 3, FELL)
        elif not kater:                                 # Fensterkreuz
            b.rechteck(ex, 8, 1, 5, (90, 176, 80))
            b.rechteck(ex - 2, 10, 5, 1, (90, 176, 80))
        else:                                           # Pupillen schauen nach oben, geradeaus oder den Spatzen nach
            dx = -1 if FORT <= f < DA else 0
            b.rechteck(ex + dx, 8 if f < FORT + 6 else 9, 2 if dx else 1, 3, K)
            if traurig:
                b.rechteck(ex - 2 if s < 0 else ex + 1, 8, 2, 1, FELL)
    if kater:
        b.rechteck(HX - 1, 11, 3, 1, ROSA)
        b.rechteck(HX, 12, 1, 1, K)
        if traurig:
            b.rechteck(HX - 1, 12, 3, 1, K)
            b.setze(HX - 2, 13, K)
            b.setze(HX + 2, 13, K)
        else:
            b.setze(HX - 1, 13, K)
            b.setze(HX + 1, 13, K)
            b.setze(HX - 2, 12, K)
            b.setze(HX + 2, 12, K)
        for y in (11, 13):                              # Schnurrhaare
            b.rechteck(HX - 11, y, 3, 1, CREME)
            b.rechteck(HX + 9, y, 3 if y == 11 else 0, 1, CREME)
        if traurig:
            u = (f - TRAURIG) % 14
            b.rechteck(HX - 6, 10 + u // 4, 1, 1 + (u < 10), (190, 236, 255))
    b.rechteck(HX - 7, 5, 15, 1, DACH_H)                # das Dach
    b.rechteck(HX - 10, 6, 21, 1, DACH)


def extra(bild, f, leer):
    bild.rechteck(0, 2, 2, 12, (120, 74, 60))           # der Baumstamm mit dem Ast
    bild.rechteck(0, 7, 21, 1, (120, 74, 60))
    bild.rechteck(20, 6, 2, 1, (120, 74, 60))
    haus(bild, f)
    for n in (0, 1):
        (ax, ay), (dx, dy) = AST[n], DACHPLATZ[n]
        t = 4 * (1 - n)
        if f < FLUG:
            p = 0
        elif FORT <= f < WEG + 12:                      # der linke flattert zuerst davon
            p = 1 - weich(f, FORT + 8 * n, WEG + 8 * n)
        elif f >= WIEDER:
            p = weich(f, WIEDER + t, DA + t)
        else:
            p = weich(f, FLUG + t, SITZT + t) if f < FORT else 0
        fliegt = 0.02 < p < 0.98
        x = ax + (dx - ax) * p
        y = ay + (dy - ay) * p - 1.5 * math.sin(math.pi * p) * (1 if p > 0 else 0)
        x += zittern(f + n) if f < FLUG - 4 else 0
        links = 0.02 < p < 1 and FORT <= f < WEG + 12 or n == 1 and SITZT + 4 <= f < FORT or n == 1 and f >= DA + 6
        if f >= DA + 6:                                 # sie rücken zusammen
            x += (1 if n == 0 else -1) * min(1, (f - DA - 6) // 4)
        spatz(bild, x, max(4, y), f, versatz=20 * n, links=links, fliegt=fliegt, froh=f >= DA + 6)
    if WACH + 1 <= f < FORT + 2:
        ausruf(bild, HX, 0, (255, 236, 90))
    if f >= DA + 8:
        herzchen(bild, 26, 2 + (f // 10) % 2)
        herzchen(bild, 58, 1 + (f // 10 + 1) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
