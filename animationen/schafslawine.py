"""Eine weiße Lawine rollt den Hang herunter, Kind und Hund rennen davon, so schnell sie können, sie holt die beiden ein und begräbt sie. Da wackelt es, überall schauen schwarze Köpfchen heraus, denn die Lawine ist eine Herde Schafe, und mittendrin haben es Kind und Hund wunderbar warm."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import scheibe, weich
from _figurinen import KIND, KINDF, kind
from _form import mal
from _manege import herzen
from _raffen import gerafft
from _stell import zu
from _truhe import HF as HUNDF, HUNDSITZT, hund

NAME = "schafslawine"
TITEL = "Die Lawine macht mäh"
MODELL = "Opus 5.6"

HIMMEL, HANG, HANG_K, HANG_D = (40, 92, 196), (178, 202, 242), (216, 230, 252), (140, 168, 222)
WOLLE, WOLLE_D = (255, 255, 255), (206, 214, 240)
ROLLT, FAENGT, HAELT, WACKELT, KOEPFE, ENDE = 14, 92, 108, 122, 134, 254
# jedes Schaf: Versatz in der Lawine, Zeile, Halbmesser
BAELLE = ((-15, 9, 3.6), (-9, 6, 3.8), (-3, 10, 4.0), (3, 5, 4.0), (9, 9, 4.0), (15, 6, 3.6), (18, 11, 3.0), (-18, 12, 2.6), (-8, 11, 3.2), (4, 11, 3.2), (12, 12, 2.8))
KOPF = [".kkkkk.", "kkekekk", ".kkkkk.", "..kpk.."]
KF = {"w": WOLLE, "k": (74, 62, 112), "e": (255, 255, 255), "p": (240, 150, 180)}
MITTE = 33
GESICHTER = ((-15, 10), (-9, 6), (12, 6), (15, 12), (1, 13))


def boden(x):
    """Zeile der Schneefläche in der Spalte x: links ein steiler Hang."""
    return 14 if x >= 26 else 14 - (26 - x) * 0.42


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for x in range(64):
            y = round(boden(x))
            b.rechteck(x, y, 1, 16 - y, HANG)
            b.setze(x, y, HANG_K)
        b.rechteck(0, 15, 64, 1, HANG_D)


def lawine(b, f, cx, gross, unruhig):
    """Weiße Kugeln, die rollen und dabei purzeln."""
    orte = []
    for k, (dx, y, r) in enumerate(BAELLE):
        w = f * 0.35 + k * 1.7 if unruhig else k
        x = cx + dx * gross + (1.6 * math.sin(w) if unruhig else 0)
        hang = boden(x) - 14
        yy = y + hang + (1.4 * math.cos(w * 1.3) if unruhig else 0)
        orte.append((x, yy, r * (0.6 + 0.4 * gross)))
    for x, y, r in orte:
        scheibe(b, x, y + 0.7, r, WOLLE_D)
    for x, y, r in orte:
        scheibe(b, x, y - 0.3, r - 0.4, WOLLE)
    for x in range(64):                                 # nichts ragt unter den Boden
        y = round(boden(x))
        b.rechteck(x, y + 1, 1, 15 - y, HANG)
    b.rechteck(0, 15, 64, 1, HANG_D)


def extra(bild, f, leer):
    # Kind und Hund
    if f < FAENGT + 6:
        if f < ROLLT + 10:
            kx, hx, links = 34, 47, False
            schaut = f >= ROLLT
            kind(bild, kx, 13 - (1 if schaut and (f // 4) % 2 else 0), f, links=True)
            hund(bild, hx, 13, f, links=True)
            if schaut:
                ausruf(bild, 33, 0)
                ausruf(bild, 46, 0)
        else:
            t = f - ROLLT - 10
            kx = 34 + 4 * math.sin(t * 0.05) + 3 * weich(f, 30, 60)
            hx = 48 + 5 * weich(f, 30, 60) - 1
            kind(bild, kx, 13 - (f // 3) % 2, f, geht=True)
            hund(bild, hx, 13 - (f // 3 + 1) % 2, f, geht=True)
            for k in range(3):
                bild.setze(kx - 5 - 2 * k, 12 - (f // 2 + k) % 3, (255, 255, 255))
    # die Lawine
    if f >= ROLLT - 6:
        p = weich(f, ROLLT - 6, HAELT)
        cx = -22 + (MITTE + 22) * p
        lawine(bild, f, cx, 0.75 + 0.25 * p, f < HAELT)
        if f < HAELT:
            for k in range(5):                          # vorneweg stiebt der Schnee
                bild.setze(cx + 21 + k, boden(cx + 21) - 2 - (f // 2 + 2 * k) % 6, (255, 255, 255))
        if WACKELT <= f < KOEPFE:
            s = (f // 2) % 2
            for k in range(3):
                scheibe(bild, MITTE - 14 + 13 * k + s, 5, 2.5, WOLLE)
    # überall Köpfchen
    for k, (dx, y) in enumerate(GESICHTER):
        t = KOEPFE + 8 * k
        if f >= t:
            z = list(KOPF)
            if zu(f, 46, 10 + 7 * k) or f > KOEPFE + 80 and (f // 12 + k) % 3 == 0:
                z[1] = "kkkkkkk"
            h = round(3 * (1 - weich(f, t, t + 6)))
            hup = 1 if f > KOEPFE + 56 and (f // 7 + k) % 3 == 0 else 0
            x = MITTE + dx
            mal(bild, x + 0.5, y + 1 - hup, z[:4 - h], KF)
    # mittendrin Kind und Hund
    t = KOEPFE + 58
    if f >= t:
        h = round(3 * weich(f, t, t + 8))
        froh = f > t + 12
        z = KIND[:5]
        z = z[:3] + [".hhhh."] + z[4:] if froh and (f // 9) % 2 else z
        mal(bild, MITTE - 3, 11 - h, z, KINDF)
        z = HUNDSITZT[:5]
        z = z[:2] + [z[2].replace("k", "h")] + z[3:] if froh and (f // 11) % 2 else z
        mal(bild, MITTE + 4.5, 12 - h, z, HUNDF)
        for x, y, r in ((MITTE - 6, 11, 2.2), (MITTE - 1, 11, 2.4), (MITTE + 5, 12, 2.6)):
            scheibe(bild, x, y, r, WOLLE)
        mal(bild, MITTE + GESICHTER[4][0] + 0.5, 14, KOPF, KF)
        if froh:
            herzen(bild, f, t + 12, ((8, 4), (57, 3)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 194)
