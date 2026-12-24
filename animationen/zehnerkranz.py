"""Auf dem Türchen steht eine große 10. Die 0 hüpft herunter, plumpst um, wird grün und ist ein Adventskranz mit roten Beeren, und die 1 springt hinterher, wird rot, bekommt ein Flämmchen und ist eine Kerze. Da springt die Kerze mitten hinein, und die Maus wärmt sich daran."""
import math

from szene import szene
from _buehne import weich
from _figurinen import bogen
from _gestalten import huepft, maus
from _krimskrams import schneestaub
from _raffen import gerafft
from _setzkasten import herzchen, nacht, tuerchen, wird
from _stell import mischen

NAME = "zehnerkranz"
TITEL = "Aus der Zehn wird Advent"
MODELL = "Opus 5.6"

GELB, ROT, GRUEN, HELL, ABDRUCK = (255, 214, 60), (236, 36, 56), (0, 160, 76), (100, 226, 130), (142, 20, 48)
EINS = ["..yyy", ".yyyy", "yyyyy"] + ["..yyy"] * 8
KERZE = ["....."] * 3 + ["..www"] + ["..rrr"] * 7
FB = {"y": GELB, "r": ROT, "w": (255, 214, 190), "d": ABDRUCK}
STERNE = ((26, 1), (40, 1), (60, 1), (62, 6))
EX, NX = 7.5, 17                                        # Mitte der 1 und der 0 auf dem Türchen
KX, RX = 32.5, 49                                       # hier landen sie: Kerze und Kranz
AB0, DA0, KIPPT, LIEGT, GRUENT, BEEREN, AB1, DA1, ROTT, FLAMME, SPRUNG, DRIN, ENDE = 14, 34, 42, 60, 62, 78, 92, 110, 116, 136, 154, 170, 254


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def feuer(b, f, x, y):
    """Kerzenflamme, 3 breit und 3 hoch, die unterste Zeile auf y."""
    b.rechteck(x - 1, y - 1, 3, 2, (255, 170, 40))
    b.rechteck(x, y - 1, 1, 2, (255, 244, 150))
    b.setze(x + ((f // 5) % 3 == 1) - ((f // 5) % 3 == 2), y - 2, (255, 120, 30))


def kranz(b, x, y, rx, ry, farbe, teil="ganz", beeren=0, zweige=False):
    """Hohler Ring, zwei Pixel dick; teil: ganz, vorn oder hinten (untere oder obere Hälfte)."""
    for py in range(math.floor(y - ry - 1), math.ceil(y + ry + 2)):
        if teil == "vorn" and py < y or teil == "hinten" and py >= y:
            continue
        for px in range(math.floor(x - rx - 1), math.ceil(x + rx + 2)):
            dx, dy = px - x, py - y
            aussen = (dx / (rx + 0.3)) ** 2 + (dy / (ry + 0.3)) ** 2
            innen = (dx / (rx - 1.8)) ** 2 + (dy / (ry - 1.4)) ** 2
            if aussen <= 1 < innen:
                b.setze(px, py, HELL if zweige and (px * 2 + py * 3) % 5 == 0 else farbe)
    if teil != "hinten":
        for k, (dx, dy) in enumerate(((-7, 0), (-3, 2), (2, 2), (6, 1))):
            if k < beeren:
                b.rechteck(round(x) + dx, round(y) + dy - 1, 2, 2, ROT)
                b.setze(round(x) + dx, round(y) + dy - 1, (255, 170, 170))


def extra(bild, f, leer):
    tuerchen(bild, 3, 23)
    if f >= AB1:
        wird(bild, EX, 12, [z.replace("y", "d") for z in EINS], EINS, FB, 0)
    if f >= AB0:
        kranz(bild, NX, 7, 4, 5, ABDRUCK)
    # die Kerze funkelt
    kx, ky = KX, 13
    if DA1 <= f < DRIN and f >= SPRUNG:
        kx, ky = bogen((f - SPRUNG) / (DRIN - SPRUNG), KX, 13, RX + 0.5 - 1, 12, 0.6)
    elif f >= DRIN:
        kx, ky = RX - 0.5, 12
    fx = math.floor(kx + 1.5)                           # Spalte des Dochts
    if f >= FLAMME:
        for k in range(8):
            w = k * math.pi / 4
            if (f // 6 + k) % 2 and f >= FLAMME + 6:
                bild.setze(fx + 4.4 * math.cos(w), round(ky) - 9 + 4.4 * math.sin(w), (255, 200, 110))
    # die 0: hüpft herunter, wackelt, plumpst um und wird grün
    if f < AB0:
        kranz(bild, NX, 7, 4, 5, GELB)
    else:
        x, y = bogen((f - AB0) / (DA0 - AB0), NX, 7, RX, 8, 0.8)
        q = weich(f, KIPPT, LIEGT)
        rx, ry = 4 + 4.6 * q, 5 - 2.2 * q
        if DA0 <= f < KIPPT:
            x += (f // 2) % 2
        c = mischen(GELB, GRUEN, round(min(1, max(0, (f - GRUENT) / 12)) * 5) / 5)
        beeren = max(0, (f - BEEREN) // 4 + 1) if f >= BEEREN else 0
        y = max(1, y) + (13 - ry - 8) * q if f >= DA0 else max(5, y)
        dahinter = f >= DRIN - 6
        kranz(bild, round(x), round(y * 2) / 2, rx, ry, c, "hinten" if dahinter else "ganz", beeren, f >= GRUENT + 12)
        if not dahinter:
            schneestaub(bild, RX, 13, f - LIEGT, 8)
    # die 1: hüpft herunter, wird rot und bekommt ein Flämmchen
    if f < AB1:
        wird(bild, EX, 12, EINS, EINS, FB, 0)
    elif f < DA1:
        x, y = bogen((f - AB1) / (DA1 - AB1), EX, 12, KX, 13, 1)
        wird(bild, x, max(11, y), EINS, EINS, FB, 0)
    else:
        wird(bild, kx, ky, EINS, KERZE, FB, (f - ROTT) / (FLAMME - ROTT), None, von_unten=True)
        if f >= FLAMME:
            feuer(bild, f, fx, round(ky) - 8)
    if f >= DRIN - 6:
        kranz(bild, RX, 10.0, 8.6, 2.8, GRUEN, "vorn", 4, True)
    # die Maus kommt und wärmt sich
    froh = f >= DRIN + 30
    x = -8 + 38 * weich(f, SPRUNG + 4, DRIN + 24) if f >= SPRUNG + 4 else -8
    if x > -6:
        maus(bild, x + 2, 13 - (huepft(f, 1, 10) if froh else 0), f, zu_=froh and (f // 12) % 2 == 0, schal=(90, 200, 255))
        if froh:
            herzchen(bild, 30, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
