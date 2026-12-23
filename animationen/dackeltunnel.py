"""Ein Dackel im Ringelpulli kriecht links in den Schneehügel hinein und kommt rechts wieder heraus, doch er kommt und kommt und hört gar nicht mehr auf, und der Maus oben auf dem Hügel fallen fast die Augen aus dem Kopf. Da zieht sie am losen Faden, der lange Pulli saust davon, und darunter stehen vier kleine Dackel hintereinander und wedeln."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import draussen, huepft, scheibe, weich
from _figurinen import bogen
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _stell import zu

NAME = "dackeltunnel"
TITEL = "Der längste Dackel der Welt"
MODELL = "Opus 5.6"

HIMMEL, HUEGEL, HUEGEL_D = (96, 168, 246), (255, 255, 255), (196, 212, 246)
FELL, OHR, NASE = (236, 142, 60), (140, 66, 44), (40, 20, 40)
STREIF = ((235, 45, 80), (255, 230, 120), (40, 90, 210))
KRIECHT, DA, STEHT, STAUNT, ZIEHT, LOS, FREI, ENDE = 4, 34, 128, 136, 158, 172, 190, 254
HX, HR = 17, 9                                          # Mitte und Halbmesser des Hügels
TEIL = 9                                                # Länge eines Dackels


def huegelzeile(x):
    d = (x - HX) / HR
    return 14 - round(9 * math.sqrt(1 - d * d)) if abs(d) < 1 else 14


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (leer,):
        huegel(b)


def huegel(b):
    for x in range(HX - HR, HX + HR + 1):
        y = huegelzeile(x)
        b.rechteck(x, y, 1, 14 - y, HUEGEL if x < HX + 5 else HUEGEL_D)


def stirn(b, x, f, hoch=0, versatz=0, froh=False):
    """Dackelkopf mit Hals: x = Spalte der Nase."""
    y = 13 - hoch
    x = round(x)
    auge = NASE if not (zu(f, 44, 9 + versatz) or froh and (f // 8 + versatz) % 2) else OHR
    b.rechteck(x - 4, y - 5, 4, 3, FELL)
    b.rechteck(x - 4, y - 5, 1, 4, OHR)
    b.setze(x - 2, y - 4, auge)
    b.rechteck(x - 1, y - 3, 2, 1, FELL)
    b.setze(x + 1, y - 3, NASE)


def leib(b, x0, x1, y, farbe):
    """Rumpf von Spalte x0 bis x1; farbe = Funktion der Spalte."""
    for x in range(round(x0), round(x1) + 1):
        b.rechteck(x, y - 2, 1, 2, farbe(x))


def beine(b, x, f, geht, y=13):
    s = 1 if geht and (f // 4) % 2 else 0
    b.setze(x - 7 + s, y, OHR)
    b.setze(x - 3 - s, y, OHR)


def extra(bild, f, leer):
    if f < STEHT:
        nase = -4 + 64 * ((f - KRIECHT) / (STEHT - KRIECHT)) if f > KRIECHT else -4
    else:
        nase = 60
    geht = KRIECHT < f < STEHT
    ende = nase - 4 * TEIL - 1                          # die Schwanzspitze
    if f < LOS:
        # ein einziger langer Dackel im Ringelpulli
        leib(bild, ende + 1, nase - 3, 13, lambda x: STREIF[((x - round(nase)) // 2) % 3])
        for n in range(4):
            beine(bild, round(nase) - 1 - TEIL * n, f + 3 * n, geht)
        w = (f // 4) % 2
        for k in range(3):
            bild.setze(round(ende) - k + (0 if k < 2 else w), 11 - k, FELL)
        stirn(bild, nase, f)
        if f >= STEHT:                                  # der lose Faden
            bild.setze(round(ende) - 1, 13, STREIF[0])
    else:
        p = weich(f, LOS, FREI)
        kante = nase - 2 - (nase - 2 - ende) * p        # bis hierhin ist der Pulli schon weg
        for n in range(4):
            nx = nase - TEIL * n
            frei = kante <= nx - 2 or p == 1
            hoch = huepft(f + 5 * n, 2, 9) if f > FREI + 4 else 0
            if frei or n == 0:
                leib(bild, nx - 8, nx - 3, 13 - hoch, lambda x: FELL)
                beine(bild, round(nx) - 1, f, False, 13 - hoch)
                bild.setze(nx - 9 + (f // 3 + n) % 2, 10 - hoch, FELL)
                stirn(bild, nx, f, hoch, 6 * n, froh=f > FREI)
        if p < 1:
            leib(bild, ende + 1, kante, 13, lambda x: STREIF[((x - round(nase)) // 2) % 3])
            for n in range(4):
                if nase - TEIL * n - 3 < kante:
                    beine(bild, round(nase) - 1 - TEIL * n, f, False)
    # der Hügel deckt zu, was im Tunnel steckt
    huegel(bild)
    if f < STEHT + 6:                                   # Schnee rieselt am Eingang
        for s, da in ((-1, 14 < f < STEHT - 30), (1, f > DA + 6)):
            if da and geht:
                for k in range(2):
                    u = (f + 6 * k) % 12
                    bild.setze(HX + s * (HR - 1 + k), 7 + u * 0.5, HUEGEL)
    # die Maus oben auf dem Hügel
    if f < ZIEHT - 12:
        links = f < DA + 4 or f > DA + 24 and (f // 18) % 2 == 0
        hop = huepft(f, 1, 5) if f > DA + 10 and (f // 20) % 2 else 0
        maus(bild, HX, 4 - hop if hop < 1 else 4, f, links=links)
        if DA + 6 <= f < DA + 26 or STEHT - 34 <= f < STEHT - 14:
            ausruf(bild, 25, 0)
        elif STAUNT <= f:
            frage(bild, 24, 0)
    elif f < LOS:                                       # sie springt hinunter und packt den Faden
        x, y = bogen((f - ZIEHT + 12) / 12, HX, 4, 21.5, 7.5, 1)
        maus(bild, x, y, f)
        if f >= ZIEHT:
            bild.linie(24, 7, round(ende) - 1 + 2, 11, STREIF[0])
    else:                                               # der Pulli saust als Knäuel zu ihr
        p = weich(f, LOS, FREI)
        maus(bild, HX, 4, f)
        r = 1 + 1.6 * p
        kx, ky = 24 + 0.5 * p, 7 - 3 * p
        if p < 1:
            bild.linie(round(kx), round(ky), round(nase - 2 - (nase - 2 - ende) * p), 11, STREIF[(f // 2) % 3])
        scheibe(bild, 24, 4, r, STREIF[0])
        for k in range(3):
            bild.setze(23 + k, 3 + k, STREIF[1])
            bild.setze(25 - k, 5 - k if k < 2 else 5, STREIF[2])
    if f >= FREI + 10:
        herzen(bild, f, FREI + 10, ((34, 5), (51, 5)), farbe=(240, 40, 100))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
