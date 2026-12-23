"""Die Maus mit dem Zauberhut hat Schluckauf, und bei jedem Hicks verwandelt sich der Bär neben ihr, erst in einen Frosch, dann in einen Kaktus und dann in ein Schwein. Da erschreckt er sie mit einem lauten Quieken, der Schluckauf ist weg, doch der letzte Funke trifft sie selbst, und nun stehen da zwei kleine Schweine."""
import math

from szene import szene
from _allerlei import FROSCH, FROSCHF, schwein
from _beiwerk import BAER, BAERF, ausruf
from _buehne import huepft
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _schelme import buehne
from _stell import zu
from _zutaten import puff

NAME = "zauberschluckauf"
TITEL = "Hicks, und schon ein Frosch"
MODELL = "Opus 5.6"

WAND = (30, 44, 136)
HUT, HUT_H, STERN = (120, 60, 210), (150, 90, 240), (255, 220, 80)
KAKTUS = ["....rr....", "...gggg...", "..gggggg..", "g.gkggkg.g", "g.gggggg.g", "ggggrrgggg", ".gggggggg.", "..gggggg..", "..tttttt..", "...tttt..."]
KF = {"g": (60, 200, 90), "k": (16, 20, 44), "r": (255, 80, 140), "t": (220, 120, 70)}
MX, ZX = 14, 44
HICKS = (26, 66, 106, 176)
FLUG = 12
QUIEKT, SCHWEIN2, ENDE = 156, 206, 254


def hinten(bild, f, leer):
    buehne(bild, leer, WAND)


def hut(b, x, y):
    """Zauberhut, unterste Zeile y."""
    x, y = round(x), round(y)
    b.rechteck(x - 4, y, 8, 1, HUT)
    b.rechteck(x - 3, y - 1, 6, 1, HUT)
    b.rechteck(x - 2, y - 3, 3, 2, HUT_H)
    b.setze(x - 1, y - 4, HUT_H)
    b.setze(x - 1, y - 2, STERN)


def extra(bild, f, leer):
    hick = next((n for n, t in enumerate(HICKS) if t <= f < t + 8), None)
    # die Gestalt rechts
    stufe = sum(f >= t + FLUG for t in HICKS[:3])
    wackel = huepft(f, 1, 9) if f < HICKS[0] else 0
    schreck = any(t + FLUG + 10 <= f < t + FLUG + 26 for t in HICKS[:3])
    if stufe == 0:
        z = list(BAER)
        if zu(f, 50, 16):
            z[2] = "bbnbbbbnbb"
        mal(bild, ZX, 12 - wackel, z, BAERF)
    elif stufe == 1:
        z = list(FROSCH)
        if zu(f, 44, 6):
            z[1] = z[1].replace("wk", "gg")
        mal(bild, ZX, 12 - (huepft(f, 3, 8) if schreck else 0), z, FROSCHF)
    elif stufe == 2:
        z = list(KAKTUS)
        if zu(f, 44, 20):
            z[3] = "g.gggggg.g"
        mal(bild, ZX + ((f // 3) % 2 if schreck else 0), 12, z, KF)
    else:
        laut = QUIEKT <= f < HICKS[3] + 8
        schwein(bild, ZX, 12 - (huepft(f, 2, 6) if laut else huepft(f, 1, 9) if f > SCHWEIN2 + 10 else 0), f, links=True)
        if laut:                                        # das Quieken
            for k in range(3):
                r = 3 + (f // 3 + 2 * k) % 9
                for w in (-0.5, 0, 0.5):
                    bild.setze(ZX - 7 - r * math.cos(w), 8 + r * math.sin(w), (255, 235, 120))
    if schreck and stufe < 3:
        ausruf(bild, ZX + 8, 1)
    for t in HICKS[:3]:
        puff(bild, ZX, 7, f - t - FLUG, 12, (240, 232, 255), 8)
    # die Maus mit dem Hut
    if f < SCHWEIN2:
        hoch = 0
        if hick is not None:
            u = f - HICKS[hick]
            hoch = round(2 * math.sin(math.pi * u / 8))
        y = 12 - hoch
        if QUIEKT <= f < QUIEKT + 12:
            y = 12 - huepft(f - QUIEKT, 3, 12)
        maus(bild, MX, y, f, zu_=hick is not None)
        hut(bild, MX, y - 5)
        b = round(y)
        bild.linie(MX + 3, b - 1, MX + 6, b - 3, (240, 240, 255))
        if f < HICKS[3]:
            bild.setze(MX + 6, b - 3, STERN)
        if hick is not None and hick < 3:               # Hicks: ein Bläschen am Mund
            bild.rechteck(MX + 4, b - 6, 2, 2, (255, 255, 255))
            bild.setze(MX + 6, b - 8, (255, 255, 255))
    else:
        schwein(bild, MX + 1, 12 - (huepft(f + 5, 1, 9) if f > SCHWEIN2 + 10 else 0), f + 11)
        y = 12 - (huepft(f + 5, 1, 9) if f > SCHWEIN2 + 10 else 0)
        hut(bild, MX + 6, y - 7 + 1)
    puff(bild, MX, 7, f - SCHWEIN2, 12, (240, 232, 255), 8)
    # der Funke fliegt
    for n, t in enumerate(HICKS):
        u = f - t
        if n < 3 and 0 <= u < FLUG:
            x, y = bogen(u / FLUG, MX + 6, 8, ZX, 6, 1.5)
        elif n == 3 and 0 <= u < SCHWEIN2 - t:          # der letzte steigt hoch und fällt auf sie selbst
            x, y = bogen(u / (SCHWEIN2 - t), MX + 6, 8, MX, 5, 1.6)
        else:
            continue
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            bild.setze(x + dx, y + dy, STERN if (f // 2) % 2 else (255, 255, 255))
        for q in (2, 4):
            bild.setze(x - q * (1 if n < 3 else 0), y + (q if n == 3 and u < 14 else 0), (255, 160, 220))
    if f > SCHWEIN2 + 16:
        herzen(bild, f, SCHWEIN2 + 16, ((29, 3),))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
