"""Vom Christbaum rieseln die Nadeln, und die Maus fegt sie einfach unter den roten Teppich, und die heruntergefallenen Kugeln gleich hinterher, bis er eine dicke Beule hat. Da fängt die Beule an zu wackeln, der Teppich hebt sich, und darunter sitzt der Kater, der dort geschlafen hat, grün benadelt und behängt wie ein kleiner Christbaum."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _figurinen import bogen, kugel, stern
from _form import mal
from _fundus import faden
from _gestalten import huepft, maus
from _raffen import gerafft
from _stell import zimmer
from _requisiten import KATER, KATERF
from _truhe import _gesicht, baumlicht

NAME = "unter_dem_teppich"
TITEL = "Unter den Teppich gekehrt"
MODELL = "Opus 5.6"

WAND = (52, 46, 110)
ROT, ROT_H, GELB, GRUEN = (226, 40, 64), (255, 110, 120), (255, 210, 80), (60, 200, 100)
RUNDE, WACKELT, HOCH, FREI, ENDE = 42, 142, 170, 182, 254
T0, T1, BX = 31, 59, 48                                 # Teppich von T0 bis T1, die Beule um BX
FUND = (((255, 60, 80),), ((255, 60, 80), (90, 170, 255)), ((255, 205, 60),))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (150, 92, 70), (92, 52, 60))
    baumlicht(bild, 7, 3, 12, f)
    stern(bild, 7, 2)


def teppich(b, hoehe, breit, dx=0):
    """Roter Läufer mit gelben Streifen; über der Beule wölbt er sich."""
    for x in range(T0, T1 + 1):
        d = (x - BX - dx) / breit
        h = round(hoehe * math.cos(d * math.pi / 2) ** 0.8) if abs(d) < 1 else 0
        farbe = GELB if x % 6 == 2 else ROT
        b.rechteck(x, 13 - h, 1, h + 1, farbe)
        if h:
            b.setze(x, 13 - h, ROT_H if farbe == ROT else GELB)
    for x in (T0 - 1, T1 + 1):
        b.setze(x, 13, (255, 236, 170))


def extra(bild, f, leer):
    n = min(3, f // RUNDE)
    u = f - n * RUNDE
    # was vom Baum fällt und unter den Teppich wandert
    mx, fegt = 18, False
    hoehe, breit = 1.6, 7
    for k in range(3):
        s = weich(f, k * RUNDE + 34, k * RUNDE + 42)
        hoehe, breit = hoehe + 1.7 * s, breit + 1.3 * s
    if n < 3:
        schub = weich(u, 20, 34)
        mx, fegt = 18 + 8 * schub - 8 * weich(u, 36, 42), 18 <= u < 36
        weg = 11 * schub + 8 * weich(u, 34, 41)
        for j in range(5 + n):                          # Nadeln
            p = min(1, max(0, (u - 2 - j) / 10))
            x, y = bogen(p, 12, 4 + j % 3, 24 + j, 13 - j % 2, 6)
            x += weg
            if p > 0 and x < T0 + 2:
                bild.setze(x, y, GRUEN)
        if n:                                           # Kugeln hüpfen herunter
            for j, c in enumerate(FUND[n]):
                p = min(1, max(0, (u - 1 - 3 * j) / 12))
                x, y = bogen(p, 12, 4, 25 + 3 * j, 12, 6.4)     # in hohem Bogen über die Maus hinweg
                x += weg
                if p > 0 and x < T0 + 1:
                    kugel(bild, x, y, c, kappe=False)
    wackel = 0
    if WACKELT <= f < HOCH:
        wackel = round(1.4 * math.sin((f - WACKELT) * 0.7))
        hoehe += 1
    if f < FREI:
        auf = weich(f, HOCH, FREI - 2)
        if 34 <= u < 42 and n < 3:                      # ein kleiner Buckel wandert zur großen Beule
            bild.rechteck(round(T0 + 2 + 9 * weich(u, 33, 42)), 11, 4, 2, ROT_H)
        teppich(bild, hoehe + 4 * auf, breit - 4 * auf, wackel)
        s = (f // 8) % 2                                # die Schwanzspitze schaut heraus
        bild.setze(61, 13, (255, 140, 40))
        bild.rechteck(62, 12 - s, 1, 2, (255, 140, 40))
    else:                                               # der Kater, geschmückt wie ein Christbaum
        teppich(bild, 0, 1)
        for k, halb in enumerate((3, 4, 5, 4, 6, 7)):    # vom Hals an steckt er im Nadelkleid
            bild.rechteck(BX - halb, 7 + k, 2 * halb + 1, 1, (0, 140, 56))
            if halb > 3:
                bild.setze(BX - halb, 7 + k, (90, 220, 120))
                bild.setze(BX + halb, 7 + k, (90, 220, 120))
        for dx, y, c in ((-2, 10, (255, 60, 80)), (2, 9, (90, 170, 255)), (4, 12, (255, 214, 70)), (-4, 12, (255, 120, 220)), (0, 12, (255, 60, 80))):
            bild.setze(BX + dx, y, c if (f // 12 + dx) % 3 else (255, 255, 255))
        s = (f // 9) % 2
        bild.setze(BX + 8, 12, (255, 140, 40))
        bild.setze(BX + 9, 12 - s, (255, 140, 40))
        augen = "weit" if f < FREI + 16 else "zu" if f % 52 in (14, 15, 16) else "auf"
        mal(bild, BX + 0.5, 8, _gesicht(list(KATER), augen, "zu"), KATERF)
        stern(bild, BX, 2, gross=False)
    # die Maus mit dem Besen
    hebt = huepft(f, 2, 8) if f > FREI + 24 else 0
    schreck = WACKELT <= f < FREI + 20
    maus(bild, mx, 13 - hebt, f, zu_=f > FREI + 24 and (f // 8) % 2 or 128 < f < WACKELT and (f // 5) % 2)
    if f < HOCH - 8:
        wisch = (f // 3) % 2 if fegt else 0
        x = round(mx) + 4 + wisch
        faden(bild, x - 1, 8, x + 1, 12, (255, 200, 120))
        bild.rechteck(x + 1, 12, 2, 1, (255, 236, 150))
        bild.rechteck(x + 1, 13, 3, 1, (255, 214, 100))
    else:                                               # der Besen liegt vor Schreck am Boden
        bild.rechteck(22, 13, 6, 1, (255, 200, 120))
        bild.rechteck(27, 12, 2, 2, (255, 214, 100))
    if schreck and f >= WACKELT + 8:
        ausruf(bild, 18, 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
