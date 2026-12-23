"""Die Maus rodelt den weißen Berg hinunter, da fallen auf einmal lauter bunte Flocken vom Himmel. Der Berg wackelt und hebt ab, denn er ist ein großer Kuchen mit Zuckerguss, und der Bär, der ihn mit bunten Streuseln bestreut hat, trägt ihn mitsamt der Maus zum Fest."""
import math
import random

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import weich
from _figurinen import zittern
from _form import mal
from _gestalten import MAUS, MF, huepft, maus
from _kabinett import BAERSEIT, BSF
from _raffen import gerafft
from _spielkiste import haeschen
from _stell import zu
from _truhe import gross

NAME = "kuchenberg"
TITEL = "Der Berg ist ein Kuchen"
MODELL = "Opus 5.6"

NACHT = (24, 34, 104)
GUSS, GUSS_D = (252, 250, 255), (214, 222, 250)
TEIG, CREME, TELLER = (214, 140, 70), (255, 110, 160), (120, 200, 255)
STREUSEL = ((255, 70, 90), (255, 200, 40), (70, 200, 110), (80, 150, 255), (220, 90, 255))
HOCH, RODELT, UNTEN, BUNT, WACKELT, ZOOM, KLEIN, ENDE = 10, 26, 62, 66, 122, 138, 176, 254
P1 = 0.33
_z = random.Random(8)
PERLEN = []                                             # (Spalte, Tiefe unter der Kuppe, Farbe, wann sie landet)
for _k in range(46):
    PERLEN.append((5 + (_k * 23.3) % 54, 0.4 + _z.random() * 3.4, STREUSEL[_k % 5], BUNT + 10 + _k * 1.05))


def kuppe(u):
    """Zeile der Bergoberfläche in Spalte u (im großen Bild)."""
    q = (u - 32) / 29
    return 99 if abs(q) >= 1 else 15.2 - 10.4 * math.sqrt(1 - q * q) ** 0.9


def massstab(f):
    return 1 - (1 - P1) * weich(f, ZOOM, KLEIN)


def lage(f):
    """Maßstab und Ort der Kuchenmitte (großes Bild: Spalte 32, Zeile 15)."""
    p = massstab(f)
    q = (1 - p) / (1 - P1)
    x, y = 32 - 5 * q, 15 - 8.6 * q
    if f >= KLEIN + 4:
        x -= 6 * weich(f, KLEIN + 4, KLEIN + 34)
        if f < KLEIN + 34:
            y -= (f // 5) % 2
    return p, x, y + 0.4


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)
    q = weich(f, ZOOM + 10, KLEIN)
    if q > 0:                                           # der Fußboden kommt ins Bild
        y = round(16 - 2 * q)
        bild.rechteck(0, y, 64, 1, (206, 128, 76))
        bild.rechteck(0, y + 1, 64, 1, (134, 80, 60))


def berg(b, f, ruck, maus_u):
    p, cx, cy = lage(f)
    cx += ruck
    for py in range(16):
        for px in range(64):
            u, v = (px - cx) / p + 32, (py - cy) / p + 15
            oben = kuppe(u)
            if v < 15.6:
                if v >= oben:
                    b.setze(px, py, GUSS if v < oben + 5 or (u + v) % 13 > 1 else GUSS_D)
            elif abs(u - 32) < 28.5 and v < 27:         # Teig mit einer Schicht Creme
                nase = v < 17.6 + 1.6 * math.sin(u * 0.8)     # der Guss läuft ein wenig herunter
                b.setze(px, py, GUSS if nase else CREME if 20.4 < v < 23.2 else TEIG)
            elif abs(u - 32) < 34 and 27 <= v < 29.8:
                b.setze(px, py, TELLER)
    for u, tief, c, t in PERLEN:
        v = kuppe(u) + tief
        if f >= t:
            x, y = cx + (u - 32) * p, cy + (v - 15) * p
            b.setze(x, y, c)
            if p > 0.7:
                b.setze(x + 1, y, c)
        elif t - 13 <= f:                               # noch im Fallen
            y = v - (t - f) * (v + 2) / 13
            if abs(u - maus_u) > 6 or y > kuppe(maus_u) + 1:    # an der Maus vorbei
                b.setze(u, y, c)
                b.setze(u + 1, y, c)


def schlittenmaus(b, u, f, p, cx, cy, kippt, links=False):
    """Die Maus auf ihrem kleinen Schlitten auf der Kuppe in Spalte u."""
    x, y = cx + (u - 32) * p, cy + (kuppe(u) - 15) * p
    if p > 0.8:
        maus(b, x, round(y) - 2, f, links=links)
        for k in range(-4, 5):
            b.setze(x + k, round(y - 1 + (kippt * k if kippt else 0)), (255, 70, 90))
    else:                                               # ganz klein von weitem
        if p > 0.5:
            gross(b, x, round(y) - 1, MAUS, MF, p)
        else:
            mal(b, round(x) + 0.5, round(y) - 1, ["p..", "ggk", "ggg"], {"p": (255, 120, 160), "g": (206, 210, 232), "k": (24, 16, 40)})


def extra(bild, f, leer):
    p, cx, cy = lage(f)
    ruck = zittern(f) if WACKELT <= f < ZOOM + 14 else 0
    # der Bär, der den Kuchen trägt, wird beim Wegzoomen sichtbar
    if f >= ZOOM + 6:
        s = p / P1
        z = list(BAERSEIT)
        if zu(f, 50, 24):
            z[2] = "...bbbnbbn"
        geht = KLEIN + 4 <= f < KLEIN + 34
        if geht and (f // 4) % 2:
            z[-1] = "..bbbbbb.."
        gross(bild, cx + 17.6 * s, 13 + 12 * (s - 1), z, BSF, s, links=True)
        if s < 1.3:                                     # die Tatzen am Teller
            bild.rechteck(round(cx + 10 * s), round(cy + 5), round(5 * s), 2, BSF["b"])
    # die Maus rodelt
    if f < HOCH:
        u, kippt = 32, 0
    elif f < RODELT:
        u, kippt = 32 + 2 * weich(f, HOCH, RODELT), 0
    elif f < UNTEN:
        q = ((f - RODELT) / (UNTEN - RODELT)) ** 1.6
        u, kippt = 34 + 18 * q, 0.12 + 0.4 * q
    elif f < UNTEN + 34:                                # sie zieht den Schlitten wieder hinauf
        q = weich(f, UNTEN + 6, UNTEN + 34)
        u, kippt = 52 - 20 * q, 0.5 * (1 - q)
    else:
        u, kippt = 32, 0
    berg(bild, f, ruck, u)
    schlittenmaus(bild, u, f, p, cx + ruck, cy + 1, kippt, links=UNTEN + 4 <= f < UNTEN + 34)
    if WACKELT <= f < ZOOM:
        ausruf(bild, 40, 0)
    if f >= KLEIN + 6:                                  # der Hase freut sich
        x = -4 + 9 * weich(f, KLEIN + 6, KLEIN + 26)
        haeschen(bild, x, 13 - huepft(f, 2, 12), f, froh=True)
    if f >= KLEIN + 40:
        herz(bild, 48, 3 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
