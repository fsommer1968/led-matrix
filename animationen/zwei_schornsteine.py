"""Auf dem Dach stehen zwei Schornsteine, der Weihnachtsmann springt in den linken und kommt aus dem rechten wieder heraus, er springt in den rechten und kommt aus dem linken heraus, und beim dritten Mal kratzt er sich am Kopf. Da stülpt die Maus einen Topfdeckel auf den rechten Schornstein, er springt noch einmal, es rumpelt, und endlich sitzt er drinnen am hellen Fenster."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import NACHT, weich
from _figurinen import bogen, wichtel
from _gestalten import huepft, maus
from _pfad import pfad
from _raffen import gerafft
from _truhe import Ausschnitt

NAME = "zwei_schornsteine"
TITEL = "Die zwei Schornsteine"
MODELL = "Opus 5.6"

LX, RX = 12, 50                                         # Mitte der beiden Schornsteine
DACH, DACH_D, SCHNEE = (190, 60, 80), (140, 40, 70), (236, 242, 255)
ZIEGEL, ZIEGEL_D = (226, 110, 90), (170, 70, 80)
# (springt ab, von welchem Schornstein, kommt drüben heraus)
SPRUENGE = ((14, "l"), (62, "r"), (110, "l"), (184, "l"))
DECKEL, RUMPELT, LICHT, ENDE = 160, 202, 214, 254
AN = {"g": (235, 45, 60)}


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)
        for x, y in ((2, 3), (24, 3), (61, 2)):
            b.setze(x, y, (255, 230, 140))
        b.rechteck(0, 11, 64, 1, SCHNEE)
        b.rechteck(0, 12, 64, 4, DACH)
        for x in range(0, 64, 4):
            b.setze(x, 13, DACH_D)
            b.setze(x + 2, 15, DACH_D)


def schornstein(b, x, dx=0):
    b.rechteck(x - 5 + dx, 7, 11, 4, ZIEGEL)
    for k in range(4):
        b.rechteck(x - 5 + dx + (k % 2) * 3 + 1, 7 + k, 1, 1, ZIEGEL_D)
        b.rechteck(x + 1 + dx + (k % 2) * 3, 7 + k, 1, 1, ZIEGEL_D)
    b.rechteck(x - 6 + dx, 7, 13, 1, SCHNEE)


def fenster(b, f):
    hell = f >= LICHT
    b.rechteck(24, 11, 16, 5, (255, 236, 200))
    b.rechteck(25, 12, 14, 4, (255, 200, 90) if hell else (30, 34, 100))
    if hell:                                            # der Weihnachtsmann schaut heraus
        z = round(2 * (1 - weich(f, LICHT, LICHT + 8)))
        for dy, r in enumerate(("..wwwwww..", "..hkhhkh..", "..hhnnhh..", "..wwwwww..")):
            for dx, c in enumerate(r):
                farbe = {"w": (255, 255, 255), "h": (245, 200, 165), "k": (24, 16, 40), "n": (250, 130, 110)}.get(c)
                if c == "k" and f % 44 in (20, 21, 22):
                    farbe = (245, 200, 165)
                if farbe and 12 + dy + z < 16:
                    b.setze(27 + dx, 12 + dy + z, farbe)
    else:
        b.rechteck(31, 12, 1, 4, (255, 236, 200))


def santa(b, x, y, f, links=False, geht=False):
    wichtel(b, x, y, f, links=links, geht=geht, farben=AN)
    x, y = round(x), round(y)
    b.rechteck(x - 2, y - 6, 4, 1, (255, 255, 255))      # Pelzrand und Bommel
    b.setze(x - 1 if links else x, y - 8, (255, 255, 255))


def extra(bild, f, leer):
    dx = {"l": 0, "r": 0}
    oben = Ausschnitt(bild, 0, 0, 63, 6)
    gezeichnet = False
    for n, (t, seite) in enumerate(SPRUENGE):
        rein, raus = (LX, RX) if seite == "l" else (RX, LX)
        s = 1 if seite == "l" else -1                   # er steht zwischen den Schornsteinen
        if t <= f < t + 10:                             # Absprung
            x, y = bogen((f - t) / 10, rein + s * 11, 10, rein, 8, 1)
            santa(bild, x, max(8, y), f, links=s > 0)
            gezeichnet = True
        elif t + 10 <= f < t + 18:                      # rutscht hinein
            santa(oben, rein, 8 + 9 * (f - t - 10) / 8, f, links=s > 0)
            gezeichnet = True
        elif t + 18 <= f < t + 24:                      # es rumpelt
            dx[seite] = dx["r" if seite == "l" else "l"] = 1 if f % 4 < 2 else 0
            gezeichnet = True
        elif n < 3 and t + 24 <= f < t + 32:            # und taucht drüben auf
            santa(oben, raus, 17 - 9 * weich(f, t + 24, t + 32), f, links=s > 0)
            gezeichnet = True
        elif n < 3 and t + 32 <= f < t + 40:
            x, y = bogen((f - t - 32) / 8, raus, 8, raus - s * 11, 10, 1)
            santa(bild, x, max(8, y), f, links=s > 0)
            gezeichnet = True
    if RUMPELT <= f < LICHT:
        dx["r"] = 1 if f % 4 < 2 else 0
        gezeichnet = True
    if not gezeichnet and f < SPRUENGE[-1][0]:          # auf dem Dach
        x, y = pfad(f, [(0, LX + 11, 10), (54, RX - 11, 10), (102, RX - 11, 10), (102.1, LX + 11, 10), (150, RX - 11, 10), (156, RX - 11, 10), (178, LX + 11, 10)]) if f >= 54 else (LX + 11, 10)
        if 54 <= f < 62:
            x = RX - 11
        geht = 156 <= f < 178
        links = f < 14 or f >= 104
        if 54 <= f < 58 or 150 <= f < 154:
            links = True
        santa(bild, x, 10, f, links=links, geht=geht)
        if 54 <= f < 62 or 102 <= f < 110 or 150 <= f < 160:
            frage(bild, round(x) + (-7 if x > 32 else 5), 0)
    schornstein(bild, LX, dx["l"])
    schornstein(bild, RX, dx["r"])
    fenster(bild, f)
    # die Maus mit dem Topfdeckel
    if f >= 136:
        mx = 70 - 10 * weich(f, 136, DECKEL - 6)
        hebt = huepft(f, 1, 8) if f > LICHT else 0
        maus(bild, mx, 10 - hebt, f, links=True, zu_=f > LICHT and (f // 9) % 2)
        if f < DECKEL:
            x, y = (mx, 4) if f < DECKEL - 8 else bogen((f - DECKEL + 8) / 8, mx, 4, RX, 6, 1)
        else:
            stoss = 2 * abs(math.sin((f - RUMPELT) * 0.52)) if RUMPELT <= f < LICHT else 0
            x, y = RX, 6 - stoss
        x, y = round(x), round(y)
        bild.rechteck(x - 6, y, 13, 1, (120, 200, 255))
        bild.rechteck(x - 4, y - 1, 9, 1, (190, 230, 255))
        bild.rechteck(x - 1, y - 2, 3, 1, (255, 90, 120))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
