"""Der Affe sieht am Silvesterhimmel die gelbe Mondsichel, hält sie für eine Banane, steigt auf die Leiter und isst sie auf, da ist es stockdunkel, und man sieht nur noch seine Augen. Erschrocken hängt er seine eigene Banane an den Himmel, und die leuchtet genauso schön, und das Feuerwerk geht los."""
import math

from basis import mischen
from szene import szene
from _beiwerk import ausruf, herz
from _buehne import huepft, weich
from _form import mal
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen

NAME = "bananenmond"
TITEL = "Der Affe und die größte Banane der Welt"
MODELL = "Opus 5.6"

NACHT, FINSTER = (28, 40, 122), (3, 4, 14)
SCHNEE, SCHATTEN = (214, 224, 250), (116, 134, 196)
AFFE = [".bbbbb.", "bbbbbbb", "hbkhkbh", "hhhhhhh", ".hhmhh.", "..bbb..", ".bhhbb.", "bbhhbbb", ".bbbbb.", ".b...b."]
AF = {"b": (196, 104, 60), "h": (250, 204, 156), "k": (24, 14, 34), "m": (170, 60, 70)}
GELB, GELB_H, BRAUN_ = (255, 220, 50), (255, 248, 170), (150, 96, 40)
LX = 33                                                 # die Leiter
MOND = (42, 5)
SIEHT, HOLT, RAUF, OBEN, BISS, DUNKEL, SCHRECK, IDEE, HAENGT, HELL, FEUER, ENDE = 14, 30, 44, 72, 78, 118, 128, 148, 160, 172, 182, 254


def licht(f):
    if f < BISS:
        return 1
    if f < DUNKEL:
        return 1 - round(3 * (f - BISS) / (DUNKEL - BISS)) / 3 * 1
    if f < HAENGT + 4:
        return 0
    return round(4 * weich(f, HAENGT + 4, HELL)) / 4


def ton(f, c):
    h = licht(f)
    return c if h >= 1 else mischen(FINSTER, c, h)


def hinten(bild, f, leer):
    for b, g in ((bild, f), (leer, 0)):
        b.rechteck(0, 0, 64, 14, ton(g, NACHT))
        b.rechteck(0, 14, 64, 1, ton(g, SCHNEE))
        b.rechteck(0, 15, 64, 1, ton(g, SCHATTEN))
    for n in range(6):                                  # das Feuerwerk
        strahlen(bild, f, FEUER + 11 * n, (10, 56, 20, 7, 58, 24)[n], (5, 6, 4, 7, 5, 6)[n],
                 ((255, 250, 210), ((255, 90, 120), (110, 190, 255), (120, 240, 140), (255, 205, 60), (225, 120, 255), (255, 140, 60))[n]), 4, NACHT, 28)


def sichel(b, cx, cy, bisse=0, banane=False):
    """Liegende Mondsichel (Schale nach oben offen) – sie sieht wirklich aus wie eine Banane."""
    for y in range(cy - 4, cy + 5):
        for x in range(cx - 7, cx + 8):
            innen = math.hypot((x - cx) / 6.6, (y - cy + 0.5) / 4.4) <= 1
            weg = math.hypot((x - cx) / 6.2, (y - cy + 4.2) / 4.8) <= 1
            if innen and not weg:
                if x < cx - 7 + bisse * 3.6:
                    continue
                b.setze(x, y, GELB_H if y == cy + 1 and abs(x - cx) < 4 and not banane else GELB)
    if banane:                                          # Stiel und Spitze sind braun
        b.setze(cx + 6, cy - 2, BRAUN_)
        b.setze(cx + 6, cy - 3, BRAUN_)
        b.setze(cx - 6, cy - 2, BRAUN_)


def leiter(b, f, x, unten=13):
    for y in range(5, unten + 1):
        c = ton(f, (240, 180, 110))
        b.setze(x, y, c)
        b.setze(x + 4, y, c)
        if y % 3 == 0:
            b.rechteck(x + 1, y, 3, 1, c)


def affe(b, x, y, f, links=False, froh=False, kaut=False, arme=0):
    z = list(AFFE)
    if zu(f, 48, 12) or froh and (f // 9) % 2:
        z[2] = "hbhhhbh"
    if kaut:
        z[4] = ".hmmmh." if (f // 4) % 2 else ".hhhhh."
    if froh:
        z[4] = ".hmmmh."
    if arme:
        z[5] = "b.bbb.b"
        z[4] = "b" + z[4][1:-1] + "b"
        z[7] = ".bhhbb."
    farben = {k: ton(f, c) for k, c in AF.items()}
    mal(b, x, y, z, farben, links)
    s = -1 if links else 1                              # der geringelte Schwanz
    for dx, dy in ((-4, -1), (-5, -2), (-5, -3), (-4, -4) if (f // 8) % 2 else (-6, -4)):
        b.setze(round(x) + s * dx, round(y) + dy, farben["b"])


def kleine_banane(b, x, y, f=0):
    x, y = round(x), round(y)
    for dx, dy in ((0, 0), (0, 1), (1, 2), (2, 2), (3, 2), (1, 1)):
        b.setze(x + dx, y + dy, GELB)
    b.setze(x, y - 1, BRAUN_)


def extra(bild, f, leer):
    dunkel = licht(f) == 0
    # der Mond, Biss für Biss kleiner
    bisse = 0 if f < BISS else min(4, 1 + (f - BISS) // 10)
    if bisse < 4:
        sichel(bild, MOND[0], MOND[1], bisse)
        if f < SIEHT + 10:
            for k, (x, y) in enumerate(((31, 2), (52, 2), (54, 8))):
                if (f // 6 + k) % 2:
                    bild.setze(x, y, GELB_H)
    if f < HOLT:
        x = 14
        affe(bild, x, 13 - (huepft(f, 2, 7) if f > SIEHT else 0), f, arme=f > SIEHT)
        kleine_banane(bild, x - 8, 11)
        if f > SIEHT:
            ausruf(bild, x + 6, 1)
    elif f < RAUF:                                      # er holt die Leiter
        p = weich(f, HOLT, RAUF - 2)
        x = 14 + (LX - 4 - 14) * p
        leiter(bild, f, round(x) + 5)
        affe(bild, x, 13, f)
        kleine_banane(bild, 6, 11)
    else:
        if not dunkel:
            leiter(bild, f, LX)
            if f < HAENGT:
                kleine_banane(bild, 6, 11)
        if f < OBEN:
            y = 13 - 2.6 * weich(f, RAUF, OBEN)
            affe(bild, LX + 2, y - (f // 5) % 2, f)
        elif f < DUNKEL and not dunkel:
            affe(bild, LX + 2, 10, f, kaut=f > BISS)
            if f >= BISS and (f - BISS) % 10 < 6:       # es krümelt
                for k in range(3):
                    bild.setze(LX + 5 + 2 * k, 9 + (f - BISS) % 10 // 2 + k % 2, GELB)
        elif f < HAENGT + 2:                            # stockdunkel: nur die Augen
            if not zu(f, 26, 5):
                gross = f > SCHRECK
                ax = LX if f < IDEE else LX - 27 * weich(f, IDEE, HAENGT - 4) if f < HAENGT - 4 else 6
                ax = LX + 1 if f < SCHRECK + 8 else ax
                for dx in (0, 4):
                    bild.rechteck(round(ax) + dx - 1, 4, 3, 2 + gross, (255, 255, 255))
                    bild.setze(round(ax) + dx + (1 if (f // 9) % 2 else -1 if gross else 0), 5, (20, 16, 50))
                if SCHRECK <= f < SCHRECK + 14:
                    ausruf(bild, LX + 12, 1)
        else:                                           # die eigene Banane leuchtet am Himmel
            sichel(bild, MOND[0], MOND[1], 0, banane=True)
            for k, (dx, dy) in enumerate(((-10, -3), (10, -3), (-9, 3), (9, 4), (0, -5))):
                if (f // 7 + k) % 3 == 0:
                    bild.setze(MOND[0] + dx, MOND[1] + dy, GELB_H)
            froh = f > HELL + 4
            y = 10 if f < HELL + 4 else 10 + 3 * weich(f, HELL + 4, HELL + 14)
            x = LX + 2 if f < HELL + 4 else LX + 2 - 12 * weich(f, HELL + 4, HELL + 14)
            affe(bild, x, y - (huepft(f, 2, 8) if f > HELL + 14 else 0), f, froh=froh, arme=1)
            if f > FEUER + 6:
                herz(bild, 31, 7 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
