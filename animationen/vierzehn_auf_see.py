"""Auf dem Türchen steht eine große 14. Die 4 springt ins Wasser, da ist sie ein kleines Segelboot und treibt davon, und die 1 setzt sich auf den Felsen und schaut ihr nach. Es wird stockdunkel, und das Boot findet nicht mehr heim, da geht der 1 oben ein Licht auf, denn sie ist ein Leuchtturm, und das Boot segelt zu ihr zurück."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import weich
from _figurinen import bogen, zittern
from _form import mal
from _fundstuecke import malfest
from _krimskrams import himmelsfarbe
from _raffen import gerafft
from _setzkasten import herzchen, tuerchen, wird
from _stell import mischen, zu
from _stoeberkiste import BOOT, BOOTF, EINS, VIERB

NAME = "vierzehn_auf_see"
TITEL = "Die Vierzehn sticht in See"
MODELL = "Opus 5.6"

HIMMEL = [(96, 164, 236), (92, 84, 176), (8, 12, 44)]
WASSER = [(24, 92, 196), (24, 60, 150), (8, 26, 84)]
GLANZ = [(130, 190, 246), (90, 110, 210), (30, 60, 140)]
TURM = [".lllll.", "lllllll", "lllllll", "..www..", "..rrr..", "..www..", "..rrr..", "..www..", ".rrrrr.", ".rrrrr."]
TF = {"y": (255, 214, 60), "l": (255, 246, 150), "w": (255, 255, 255), "r": (236, 50, 66), "k": (30, 18, 50)}
STERNE = ((41, 7), (47, 1), (62, 2))
FX = 26                                                 # linke Spalte der Eins auf dem Felsen
AB4, DA4, BOOTET, AB1, DA1, DUNKEL, NACHT, LICHT, HEIM, DA, HELL, ENDE = 20, 38, 42, 66, 80, 88, 118, 152, 172, 216, 206, 278


def dunkelheit(f):
    return weich(f, DUNKEL, NACHT) - weich(f, HELL, HELL + 30)


def kulisse(b, f, p):
    b.rechteck(0, 0, 64, 16, himmelsfarbe(HIMMEL, p))
    b.rechteck(0, 13, 64, 3, himmelsfarbe(WASSER, p))
    for k in range(4):
        x = 34 + (3 + 9 * k + f // 8) % 28
        b.rechteck(x, 14 + k % 2, 3, 1, himmelsfarbe(GLANZ, p))
    schnee = mischen((240, 244, 255), (96, 108, 170), round(p * 6) / 6)
    b.rechteck(0, 13, 22, 3, schnee)
    fels = mischen((150, 140, 176), (62, 58, 110), round(p * 6) / 6)
    b.rechteck(22, 12, 13, 4, fels)
    b.rechteck(24, 11, 10, 1, schnee)
    b.rechteck(23, 11, 1, 1, fels)
    b.rechteck(34, 14, 2, 2, fels)


def hinten(bild, f, leer):
    kulisse(leer, 0, 0)
    p = dunkelheit(f)
    kulisse(bild, f, p)
    if p > 0.7:
        for x, y in STERNE:
            bild.setze(x, y, (150, 160, 220))


def boot(b, x, y, f, links, blass, froh, bang):
    z = list(BOOT)
    if zu(f, 50, 20) or froh and (f // 9) % 2:
        z[8] = z[8].replace("k", "r")
    fb = {c: mischen(v, (8, 16, 60), blass) for c, v in BOOTF.items()}
    if bang:                                            # die Augen bleiben im Dunkeln hell
        fb["k"] = (255, 255, 255)
    mal(b, x + 0.5, y, z, fb, links)


def extra(bild, f, leer):
    p = dunkelheit(f)
    matt = round(p * 5) / 5
    # Türchen
    tuerchen(bild, 1, 20, 0, 12)
    if matt:
        for y in range(13):
            for x in range(1, 21):
                bild.px[y][x] = mischen(bild.px[y][x], (10, 14, 54), 0.62 * matt)
    # das Licht: ein Schein und kurze Strahlen
    an = LICHT <= f < HELL + 24
    lx, ly = FX + 3, 2
    if f >= LICHT:
        s = 1 if an else 0
        if s and (f >= LICHT + 14 or (f // 3) % 2):
            for r, c in ((6.2, 0.16), (4.6, 0.34)):
                for y in range(0, 10):
                    for x in range(FX - 6, FX + 13):
                        if math.hypot(x - lx, y - ly) <= r:
                            bild.px[y][x] = mischen(bild.px[y][x], (255, 230, 130), c)
            for k in range(5):                          # der Lichtweg auf dem Wasser läuft zum Boot
                u = (f * 0.7 + 7 * k) % 35
                bild.rechteck(round(36 + u), 13, 3, 1, (255, 226, 110)) if 36 + u < 62 else None
    # die Eins: am Türchen, im Sprung, auf dem Felsen, mit Licht
    if f < AB1:
        malfest(bild, 3 + (zittern(f) if f >= AB1 - 10 else 0), 11, EINS, TF)
    elif f < DA1:
        x, y = bogen((f - AB1) / (DA1 - AB1), 3, 11, FX, 10, 1)
        malfest(bild, x, max(9, y), EINS, TF)
    else:
        q = (f - LICHT) / 16
        fb = {**TF, "y": mischen(TF["y"], (60, 60, 120), 0.3 * matt)}
        wird(bild, FX + 3.5, 10, [z.ljust(7, ".") for z in EINS], TURM, fb, q, None)
        if q >= 1:
            if not (zu(f, 50, 8) or f >= DA and (f // 9) % 2):
                bild.setze(FX + 2, 2, TF["k"])
                bild.setze(FX + 4, 2, TF["k"])
        elif not zu(f, 50, 8):                          # sie schaut dem Boot nach
            bild.setze(FX + 4, 2, TF["k"])
    # die Vier wird zum Segelboot
    if f < AB4:
        malfest(bild, 8 + (zittern(f) if f >= AB4 - 10 else 0), 11, VIERB, BOOTF)
    elif f < DA4:
        x, y = bogen((f - AB4) / (DA4 - AB4), 8, 11, 40, 14, 1.5)
        malfest(bild, x, max(9, y), VIERB, BOOTF)
    else:
        treibt = weich(f, BOOTET + 14, NACHT)
        x = 45 + 10 * treibt - 10 * weich(f, HEIM, DA)
        irrt = NACHT - 6 <= f < LICHT + 8
        if irrt:
            x += 2.4 * math.sin((f - NACHT + 6) / 6) * weich(f, NACHT - 6, NACHT + 6) * (1 - weich(f, LICHT, LICHT + 8))
        y = 14 + ((f // 11) % 2 if f >= BOOTET + 14 else 0)
        links = irrt and math.cos((f - NACHT + 6) / 6) < 0 or f >= LICHT + 8
        nah = weich(f, HEIM, DA)
        blass = round(0.45 * matt * (1 - nah) * 5) / 5
        if f < BOOTET + 16:
            wird(bild, 45.5, 14, VIERB, BOOT, BOOTF, (f - BOOTET) / 16)
        else:
            boot(bild, x, y, f, links, blass, f >= DA, p > 0.6)
        if irrt and (f // 14) % 2 and f < LICHT - 2:
            frage(bild, 43, 2, (190, 200, 255))
    # vorn liegt das Wasser über dem Bootsrand
    bild.rechteck(36, 15, 28, 1, himmelsfarbe(WASSER, p))
    if f >= DA + 6:
        herzchen(bild, 37, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
