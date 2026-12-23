"""Über die Schlucht führt eine lange Hängebrücke, die Maus trippelt leicht hinüber, doch unter dem kleinen Bären sackt sie tief durch, und er sitzt unten in der Kuhle und kommt nicht mehr heraus. Da hüpft er, und die Brücke schwingt mit, hoch und höher, bis sie ihn in hohem Bogen genau neben die Maus wirft."""
import math

from szene import szene
from _beiwerk import ausruf, tropfen
from _buehne import huepft, weich
from _figurinen import bogen
from _gestalten import maus
from _raffen import gerafft
from _sammelsurium import baerchen

NAME = "haengebruecke"
TITEL = "Die Hängebrücke"
MODELL = "Opus 5.6"

HIMMEL, TIEFE = (70, 120, 214), (40, 66, 158)
SCHNEE, FELS, FELS_H = (246, 250, 255), (104, 78, 160), (140, 112, 196)
BRETT, BRETT_D, SEIL = (255, 214, 150), (190, 110, 80), (255, 240, 210)
LI, RE, OBEN = 10, 45, 8                                # Kanten der Schlucht und Zeile des Bodens
MITTE = 28
MAUS_DA, KOMMT, SACKT, KLETTERT, RUTSCHT, HUEPFT, WIRFT, LANDET, ENDE = 44, 44, 66, 82, 104, 116, 176, 192, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        b.rechteck(LI, 13, RE - LI + 1, 3, TIEFE)
        for x, w in ((0, LI), (RE + 1, 63 - RE)):
            b.rechteck(x, OBEN, w, 8, FELS)
            b.rechteck(x, OBEN, w, 2, SCHNEE)
        for x, y in ((3, 11), (6, 13), (49, 12), (54, 10), (59, 13), (62, 11)):
            b.rechteck(x, y, 2, 1, FELS_H)


def sprung(f):
    """Höhe über der tiefsten Kuhle beim Hüpfen, von Mal zu Mal höher."""
    u = f - HUEPFT
    n, t = divmod(u, 15)
    hoch = (1.5, 3, 4.5, 5.5)[min(3, n)]
    return hoch * math.sin(math.pi * t / 15), t


def baerort(f):
    if f < KOMMT:
        return -8, OBEN - 1
    if f < SACKT:
        x = -6 + 22 * (f - KOMMT) / (SACKT - KOMMT)
        return x, None
    if f < KLETTERT:
        return 16 + (MITTE - 16) * weich(f, SACKT, SACKT + 10), None
    if f < RUTSCHT:
        return MITTE + 9 * weich(f, KLETTERT, RUTSCHT - 6), None
    if f < HUEPFT:
        return MITTE + 9 * (1 - weich(f, RUTSCHT, RUTSCHT + 8)), None
    if f < WIRFT:
        return MITTE, 12 - sprung(f)[0]
    if f < LANDET:
        return bogen((f - WIRFT) / (LANDET - WIRFT), MITTE, 12, 51, OBEN - 1, 2.6)
    return 51, OBEN - 1


def extra(bild, f, leer):
    bx, by = baerort(f)
    mx = -4 + 64 * weich(f, 0, MAUS_DA) if f < MAUS_DA else 60
    # wie tief hängt die Brücke, und wo?
    last_x, last = MITTE, 1.2
    if f < MAUS_DA and LI < mx < RE:
        last_x, last = mx, 2
    if f >= KOMMT and LI < bx < RE and f < WIRFT + 1:
        p = min(1, max(0, (bx - LI) / 8)) * min(1, max(0, (RE - bx) / 8))
        last_x, last = bx, 1.5 + 3.5 * p
        if f >= HUEPFT:
            last = max(1, 5 - sprung(f)[0] * 0.7)
    elif f >= WIRFT:
        u = f - WIRFT
        last = 1.2 + 2.5 * math.exp(-u / 9) * math.cos(u * 0.6)

    def tief(x):
        q = (x - LI) / (last_x - LI) if x <= last_x else (RE + 1 - x) / (RE + 1 - last_x)
        q = min(1, max(0, q))
        return OBEN + last * math.sin(q * math.pi / 2)

    # Pfosten, Handseil und Bretter
    for x in (LI - 1, RE + 1):
        bild.rechteck(x, OBEN - 4, 1, 5, BRETT_D)
    for x in range(LI, RE + 1):
        y = round(tief(x))
        bild.setze(x, y - 4, SEIL)
        if x % 5 == 2:
            bild.rechteck(x, y - 3, 1, 3, (150, 160, 226))
        bild.setze(x, y, BRETT if x % 5 not in (1, 2) else BRETT_D)
        bild.setze(x, y + 1, BRETT_D)
    # die Maus
    my = (tief(mx) - 1 if LI <= mx <= RE else OBEN - 1) - (f // 3) % 2 * (f < MAUS_DA)
    jubelt = f > LANDET + 4
    if jubelt:
        my = OBEN - 1 - huepft(f, 1, 7)
    maus(bild, mx, round(my), f, links=f > MAUS_DA + 4, zu_=jubelt and (f // 9) % 2 == 0)
    # der kleine Bär
    if f >= KOMMT:
        if by is None:
            by = round(tief(bx)) - 1 if LI <= bx <= RE else OBEN - 1
        geht = f < SACKT or KLETTERT <= f < RUTSCHT - 6
        if jubelt:
            by = OBEN - 1 - huepft(f + 3, 1, 7)
        baerchen(bild, bx, round(by), f, geht=geht, staunt=SACKT + 2 <= f < SACKT + 12 or RUTSCHT <= f < RUTSCHT + 6 or WIRFT <= f < LANDET, froh=jubelt)
        if KLETTERT + 4 <= f < RUTSCHT:
            tropfen(bild, f, round(bx) - 5, round(by) - 5, weit=-1)
    if SACKT + 6 <= f < KLETTERT + 4:
        ausruf(bild, 55, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 255)
