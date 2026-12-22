"""Die Maus pumpt den großen bunten Kreisel an, er dreht sich schneller und schneller, seine Farben sprühen als Funken davon, und dem Kater wird vom Zuschauen ganz schwindelig. Um Mitternacht hebt der Kreisel mit der Maus ab wie eine Untertasse."""
import math

from szene import eff, sternchen, szene
from _buehne import huepft, weich
from _gestalten import maus
from _raffen import gerafft
from _stell import stell, zimmer
from _strahlen import strahlen

NAME = "brummkreisel"
TITEL = "Der Brummkreisel"
MODELL = "Opus 5.6"

WAND = (22, 30, 100)
FARBEN = ((240, 45, 70), (255, 215, 60), (50, 150, 250), (70, 205, 100))
METALL, METALL_D, KNAUF = (220, 226, 245), (120, 130, 176), (255, 90, 120)
CX, KATER = 25, 55
BREITEN = (4, 9, 12, 12, 10, 7, 4)                      # halbe Breite des Kreisels, Zeile für Zeile
PUMPT, TAKT, HUEBE, VOLL, KIPPT, HEBT, OBEN, ENDE = 24, 16, 5, 104, 128, 160, 184, 254


def tempo(f):
    return min(1, max(0, (f - PUMPT) / (VOLL - PUMPT)))


WINKEL = [0.0]
for _f in range(ENDE + 1):
    WINKEL.append(WINKEL[-1] + 0.05 * (_f >= PUMPT) + 0.3 * tempo(_f))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(150, 84, 44), dunkel=(90, 46, 26))


def kreisel(bild, f, x, unten, druck):
    """Bunter Blechkreisel; druck 0 bis 1 schiebt den Griff hinein. Liefert die Zeile des Griffs."""
    w = WINKEL[f]
    v = tempo(f)
    x, unten = round(x), round(unten)
    oben = unten - 1 - len(BREITEN)
    bild.rechteck(x, unten, 1, 1, METALL)
    bild.rechteck(x - 1, unten - 1, 3, 1, METALL_D)
    for k, h in enumerate(BREITEN):
        y = oben + k
        for dx in range(-h, h + 1):
            a = math.asin(max(-1, min(1, dx / (h + 0.5)))) + w
            n = int(a / (math.pi / 4)) % 4 if k not in (0, 6) else 0
            c = METALL if k in (0, 6) else FARBEN[n]
            if k == 3 and v > 0.05:                     # helles Band in der Mitte
                c = (255, 255, 255) if int(a / (math.pi / 8)) % 2 else FARBEN[n]
            bild.setze(x + dx, y, c)
    griff = oben - 3 + round(2 * druck)
    bild.rechteck(x, griff, 1, oben - griff, METALL)
    bild.rechteck(x - 2, griff, 5, 1, KNAUF)
    return griff


def extra(bild, f, leer):
    v = tempo(f)
    # Ort des Kreisels: steht, dann schwebt er durchs Zimmer
    x, unten = CX, 13
    if f >= HEBT:
        p = weich(f, HEBT, OBEN)
        q = max(0, f - OBEN)
        unten = 13 - 1.6 * p - 0.6 * math.sin(q * 0.16) * p
        x = CX + 9 * math.sin(q * 0.075) * p
    elif v > 0.5:
        x += (f // 2) % 2
    u = f - PUMPT
    pumpt = 0 <= u < TAKT * HUEBE
    druck = 0
    if pumpt:
        q = u % TAKT
        druck = 1 if 6 <= q < 11 else 0
    # hebt ab: Lichtkegel darunter
    if f >= HEBT + 6:
        for k in range(3):
            c = FARBEN[(f // 4 + k) % 4]
            bild.rechteck(round(x) - 6 + 5 * k, 13, 3, 1, c)
    griff = kreisel(bild, f, x, unten, druck)
    # die Maus: springt auf den Griff und pumpt
    if f < PUMPT - 4:
        p = weich(f, 2, 12)
        q = weich(f, 12, PUMPT - 4)
        if q == 0:
            maus(bild, -5 + 12 * p, 13 - (f // 3) % 2, f)
        else:
            maus(bild, 7 + (CX - 7) * q, 13 + (griff - 1 - 13) * q - 1.5 * math.sin(math.pi * q), f)
    else:
        hoch = 0
        if pumpt and u % TAKT < 6:
            hoch = round(1.4 * math.sin(math.pi * (u % TAKT) / 6))
        maus(bild, x, max(4, griff - 1 - hoch), f, (f // 24) % 2 == 1 and f > VOLL)
    # Funken fliegen nach beiden Seiten weg
    if v > 0.3:
        for k in range(8):
            q = ((f * 1.0 + k * 5) % 20) / 20
            s = 1 if k % 2 else -1
            if q < v:
                fx, fy = x + s * (13 + 9 * q), unten - 5 - 5 * math.sin(math.pi * q * 0.9) + k % 3
                if not (f < HEBT and abs(fx - KATER) < 7):
                    bild.setze(fx, fy, FARBEN[k % 4])
    for t, sx, sy, c in ((10, 55, 4, 0), (30, 6, 4, 1), (48, 57, 4, 2)):
        strahlen(bild, f, HEBT + t, sx, sy, ((FARBEN[1], FARBEN[0]), (FARBEN[2], FARBEN[1]), (FARBEN[1], FARBEN[3]))[c], 4, WAND, 26)
    # der Kater dreht den Kopf mit, immer schneller, und kippt um
    if f < KIPPT:
        links = True if f < PUMPT + 20 else int(WINKEL[f] / 1.6) % 2 == 0
        stell(bild, "kater", KATER + ((f // 2) % 2 if f > KIPPT - 16 else 0), 13, "sitzt", (f // 9) % 2, links=links)
    else:
        stell(bild, "kater", KATER, 13, "lauert", (f // 16) % 2, links=True)
        if f < HEBT + 20:
            for k in range(3):
                a = f * 0.22 + k * 2.09
                sternchen(bild, round(KATER - 3 + 5 * math.cos(a)), round(6 + 1.6 * math.sin(a)), farbe=(255, 235, 90))


bilder = gerafft(szene("kammer", [], [eff("note", PUMPT + 40, 20, 42, 6), eff("ausruf", HEBT, 14, 43, 2)], ende=ENDE, hinten=hinten, extra=extra), 238)
