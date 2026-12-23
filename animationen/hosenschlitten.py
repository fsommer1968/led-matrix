"""Auf der Leine ist die nasse Hose steif gefroren, die Maus klopft daran, und es klingt wie ein Brett. Da fällt sie stocksteif in den Schnee, die Maus springt darauf und saust den Hang hinunter, die beiden Hosenbeine voran wie Kufen, und unten in der Sonne wird die Hose wieder weich."""
import math

from szene import szene
from _allerlei import sonne
from _beiwerk import ausruf, herz
from _buehne import weich
from _figurinen import zittern
from _flohmarkt import tanne
from _form import mal
from _gestalten import MAUS, MF
from _raffen import gerafft
from _schwenk import Blick
from _stell import zu
from _werkbank import gedreht

NAME = "hosenschlitten"
TITEL = "Der Hosenschlitten"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (70, 140, 236), (240, 245, 255), (176, 196, 240)
HOSE = ["yyyyyyy", "bbbbbbb", "bbbbbbb", "bbb.bbb", "bbb.bbb", "bbb.bbb", "bbb.bbb", "ccc.ccc"]
HF = {"y": (255, 200, 70), "b": (36, 70, 210), "c": (120, 160, 255)}
LEINE, HX = 2, 16                                       # Zeile der Wäscheleine, Mitte der Hose
KANTE, FUSS, TIEF = 38, 104, 26                         # Hang von Spalte 38 bis 104, 26 Zeilen tief
KLOPFT, FAELLT, LIEGT, SPRINGT, FAEHRT, UNTEN, TAUT, ENDE = 34, 66, 80, 90, 100, 176, 194, 254


def boden(x):
    """Zeile der Schneeoberfläche in Bühnenspalte x."""
    if x <= KANTE:
        return 14
    if x >= FUSS:
        return 14 + TIEF
    p = (x - KANTE) / (FUSS - KANTE)
    return 14 + TIEF * (p * p * (3 - 2 * p))


def fahrt(f):
    """Bühnenspalte der Hosenmitte."""
    p = min(1, max(0, (f - FAEHRT) / (UNTEN - FAEHRT)))
    return HX + 9 + (118 - HX - 9) * (p * p * (3 - 2 * p))


def kamera(f):
    if f < FAEHRT:
        return 0, 0
    x = fahrt(f)
    q = weich(f, FAEHRT, FAEHRT + 34)
    dx = (x - 24) * q
    dy = max(0, boden(x) - 12) * q if x < FUSS + 6 else TIEF
    return dx, min(TIEF, max(0, boden(x) - 14 + 1.5 * math.sin(math.pi * min(1, max(0, (x - KANTE) / (FUSS - KANTE))))))


def hinten(bild, f, leer):
    dx, dy = kamera(f)
    for b, sx, sy in ((bild, round(dx), round(dy)), (leer, 0, 0)):
        for px in range(64):
            y = round(boden(px + sx)) - sy
            b.rechteck(px, 0, 1, 16, HIMMEL)
            b.rechteck(px, y, 1, 16, SCHNEE)
            b.rechteck(px, y + 1, 1, 16, SCHATTEN)
            for k in range(2, 14):                      # helle Flecken im Schnee zeigen die Fahrt
                if ((px + sx) * 7 + (y + sy + k) * 11) % 53 == 0:
                    b.setze(px, y + k, SCHNEE)


def maus(b, x, y, f, links=False, froh=False):
    z = list(MAUS)
    if zu(f, 44) or froh and (f // 8) % 2:
        z[2] = z[2].replace("k", "b")
    mal(b, x, y, z, MF, links)


def extra(bild, f, leer):
    dx, dy = kamera(f)
    v = Blick(bild, dx, dy)
    # Tannen unten im Tal
    for x in (137,):
        tanne(v, x, boden(x) - 1, (30, 130, 90), (120, 80, 90))
    # Wäscheleine mit Hose und Socke
    v.rechteck(3, 1, 1, 13, (214, 140, 80))
    v.rechteck(33, 1, 1, 13, (214, 140, 80))
    v.rechteck(3, LEINE, 31, 1, (196, 214, 250))
    for dx, dy, h in ((0, 0, 2), (0, 2, 1)):            # eine Socke hängt noch daneben
        v.rechteck(6, 3 + dy, 3 if dy else 2, h, (250, 70, 90))
    v.rechteck(6, 3, 2, 1, (255, 255, 255))
    v.setze(6, LEINE - 1, (255, 214, 90))
    klopft = KLOPFT <= f < KLOPFT + 22
    if f < FAELLT:
        r = zittern(f) if klopft and (f // 4) % 2 else 0
        mal(v, HX + 0.5 + r, LEINE + 8, HOSE, HF)
        v.setze(HX - 2 + r, LEINE - 1, (255, 90, 110))
        v.setze(HX + 2 + r, LEINE - 1, (255, 90, 110))
        for k, (x, y) in enumerate(((12, 11), (15, 12), (18, 11))):     # winzige Eiszapfen am Saum
            v.setze(x + 1 + r, y, (220, 244, 255))
    elif f < LIEGT:                                     # fällt steif herunter und kippt nach rechts
        p = (f - FAELLT) / (LIEGT - FAELLT)
        fall = min(1, p / 0.35)
        dreh = max(0, (p - 0.35) / 0.65)
        gedreht(v, HX + 9 * dreh, LEINE + 4.5 + 3 * fall * (1 if dreh == 0 else 1) + 1.0 * dreh, HOSE, HF, -math.pi / 2 * dreh)
    # die liegende Hose: Bund hinten, zwei Beine nach vorn
    if f >= LIEGT:
        x = round(fahrt(f))
        weichheit = weich(f, TAUT, TAUT + 20)
        for q in range(-5, 6):
            xx = x + q
            y = boden(xx) - 1
            if weichheit > 0:                           # aufgetaut liegt sie in Falten
                y += 0.9 * weichheit * (math.sin(q * 1.4) > 0.2)
            c = HF["y"] if q <= -4 else HF["c"] if q == 5 else HF["b"]
            v.setze(xx, y, c)
            if q < -1:
                v.setze(xx, y - 1, c)
            v.setze(xx, y - 2, c if weichheit < 0.5 or q < 3 else None)
        if weichheit > 0 and f < TAUT + 40:
            for k in range(2):
                u = (f + 9 * k) % 18
                v.setze(x - 3 + 7 * k, boden(x) - 4 - u // 4, (214, 236, 255))
    # die Maus
    if f < KLOPFT - 14:
        mx, my, links = 5, 13, False
    elif f < FAELLT:
        mx, my, links = 5 + 4 * weich(f, KLOPFT - 14, KLOPFT - 2), 13, False
        if klopft and (f // 4) % 2:
            mx += 1
            for ex, ey in ((11, 5), (10, 7), (12, 3)):
                v.setze(ex, ey, (255, 240, 120))
    elif f < SPRINGT:                                   # einen Schritt zurück
        mx, my, links = 9 - 2 * weich(f, FAELLT, LIEGT - 4), 13, False
    elif f < FAEHRT:
        p = (f - SPRINGT) / (FAEHRT - SPRINGT)
        mx, my, links = 7 + 16.5 * p, 13 - 3 * p - 3 * math.sin(p * math.pi), False
    elif f < TAUT + 22:
        x = round(fahrt(f))
        mx, my, links = x - 1, boden(x - 1) - 4, False
    else:
        p = weich(f, TAUT + 22, TAUT + 34)
        x = fahrt(f)
        mx, my, links = x - 1 + 12 * p, boden(x) - 4 + 3 * p - 2 * math.sin(p * math.pi), p >= 1
    faehrt = FAEHRT + 4 <= f < UNTEN
    maus(v, mx, my, f, links, froh=faehrt or f >= TAUT + 40)
    if faehrt:                                          # Schnee stiebt auf
        x = fahrt(f)
        for q in range(4):
            xx = x - 7 - 2 * q
            v.setze(xx, boden(xx) - 1 - (f // 2 + q) % 4, (255, 255, 255))
    if FAELLT - 6 <= f < FAELLT + 10:
        ausruf(bild, 38, 1)
    if f >= UNTEN - 16:                                 # unten scheint die Sonne
        sonne(bild, 56, round(-6 + 10 * weich(f, UNTEN - 16, UNTEN + 8)), f, froh=True)
    if f >= TAUT + 40:
        herz(bild, 40, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
