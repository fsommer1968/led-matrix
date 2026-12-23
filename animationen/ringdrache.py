"""Der kleine Drache pustet bunte Rauchringe, und die Maus springt durch jeden hindurch wie im Zirkus, durch den großen, durch den kleinen und durch zwei auf einmal. Da bekommt der Drache Schluckauf, heraus kommt ein Ring in Herzform, der sich der Maus um den Hals legt, und dann ein ganzes Feuerwerk."""
import math

from drachenobst import BACKEN, DRACHE, OFFEN
from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, huepft, weich
from _form import mal
from _gestalten import maus
from _manege import funkeln, note
from _raffen import gerafft
from _stell import mischen, zu
from _strahlen import strahlen

NAME = "ringdrache"
TITEL = "Der Ringdrache"
MODELL = "Opus 5.6"

NACHT = (22, 28, 104)
DF = {"g": (70, 200, 90), "z": (255, 170, 60), "w": (255, 255, 255), "k": (20, 20, 44), "o": (30, 130, 70), "b": (220, 245, 150), "r": (230, 60, 80), "p": (150, 235, 130)}
ROT, GELB, BLAU, GRUEN, ROSA = (255, 80, 100), (255, 220, 70), (100, 200, 255), (130, 240, 140), (255, 90, 170)
MUND = (17, 6)
# (gepustet, Halt bei x, Halbmesser, Farbe, vergeht)
RINGE = ((12, 37, 5, ROT, 58), (62, 37, 4, GELB, 98), (102, 31, 4.5, BLAU, 153), (112, 44, 4.5, GRUEN, 147))
SPRUENGE = ((40, 54, 56, 24), (82, 96, 24, 52), (126, 146, 58, 19))   # (Beginn, Ende, von x, nach x)
HICKS, HERZ, UM, FEUER, ENDE = 156, 164, 188, 196, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    if f >= FEUER:
        for n in range(4):
            strahlen(bild, f, FEUER + 4 + 14 * n, (30, 59, 29, 58)[n], (5, 4, 6, 4)[n], ((255, 250, 210), (GELB, BLAU, GRUEN, ROT)[n]), 4, NACHT, 32)


def ring(b, x, y, r, farbe, haelfte, blass=0.0):
    """Rauchring als Oval: haelfte = -1 (hinten, links) oder 1 (vorn, rechts), damit die Maus hindurchspringt."""
    c = mischen(farbe, NACHT, blass)
    for k in range(48):
        w = k * math.pi / 24
        if math.cos(w) * haelfte >= -0.01:
            for d in (0, 0.9):
                b.setze(x + (r - d) * 0.62 * math.cos(w), y + (r - d) * math.sin(w), c)


def herzring(b, x, y, gross=1.0):
    z = [".xx...xx.", "xxxx.xxxx", "xx.xxx.xx", "xx..x..xx", ".xx...xx.", "..xx.xx..", "...xxx...", "....x...."]
    if gross < 0.6:
        z = ["x.x", "xxx", ".x."]
    mal(b, x + 0.5, y + 4, z, {"x": ROSA})


def ort(f, t, x1):
    p = weich(f, t, t + 22)
    return MUND[0] + 2 + (x1 - MUND[0] - 2) * p, 4.5 + 2.5 * p, p


def extra(bild, f, leer):
    # der Drache
    puste = any(t - 8 <= f < t for t, *_ in RINGE)
    offen = any(t <= f < t + 8 for t, *_ in RINGE)
    hicks = HICKS <= f < HICKS + 8 or f >= FEUER and (f - FEUER) % 14 < 5
    z = list(BACKEN if puste else OFFEN if offen or hicks else DRACHE)
    if zu(f, 50, 8) or hicks:
        z[2] = z[2].replace("wk", "gg")
    mal(bild, 9, 13 - (2 if hicks else 0), z, DF)
    if HICKS <= f < HERZ + 6:
        ausruf(bild, 20, 0)
    # hintere Hälfte der Ringe
    for haelfte in (-1, 1):
        for t, x1, r, farbe, ende in RINGE:
            if t <= f < ende:
                x, y, p = ort(f, t, x1)
                fort = weich(f, ende - 8, ende)
                ring(bild, x, y, 1.5 + (r - 1.5) * p + 2 * fort, farbe, haelfte, round(fort * 3) / 3 * 0.8)
        if haelfte < 0:                                 # dazwischen springt die Maus
            mausort(bild, f)
    # der Herzring
    if HERZ <= f < UM:
        p = weich(f, HERZ, UM)
        herzring(bild, 19 + 27 * p, 6 + 3 * p, 0.4 if p < 0.15 else 1)
    elif f >= UM:
        herzring(bild, 46, 10 - (huepft(f, 2, 9) if f > UM + 8 else 0))
        mausort(bild, f)
        if f < UM + 18:
            funkeln(bild, f, 46, 9, (255, 220, 240), 7)
    for t0, t1, _, _ in SPRUENGE:
        if t1 <= f < t1 + 10:
            for k in (0, 1):
                note(bild, 58 - 6 * k, 1 + (f // 4 + k) % 2, (GELB, BLAU)[k])


def mausort(bild, f):
    if f >= HERZ:
        x = 19 + 27 * weich(f, HICKS, UM - 6)
        h = huepft(f, 2, 9) if f > UM + 8 else 0
        maus(bild, 46 if f >= UM - 6 else x, 13 - h, f, links=f >= UM - 6)
        return
    x, links = 56, True
    for t0, t1, a, c in SPRUENGE:
        if f >= t0:
            p = min(1, (f - t0) / (t1 - t0))
            x, links = a + (c - a) * p, (c < a) if p < 1 else (c > a)
            if p < 1:
                maus(bild, x, 13 - 4.4 * (1 - (2 * p - 1) ** 4), f, links=links)
                return
    # zwischen den Sprüngen läuft sie zum nächsten Anlauf
    if 98 <= f < 126:
        x = 52 + 6 * weich(f, 98, 110)
    if HICKS <= f < HERZ:
        x = 19 + 27 * weich(f, HICKS, UM - 6)
        links = False
    maus(bild, x, 13, f, links=links)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
