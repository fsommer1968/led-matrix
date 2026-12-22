"""Die Rolle mit dem roten Geschenkband saust durch die Stube und legt Hügel und einen großen Looping. Da fahren zwei Mäuse in einer Nussschale darauf Achterbahn, bis sie im offenen Paket landen und mit Schleife wieder auftauchen."""
import math

from szene import eff, szene
from _buehne import huepft, scheibe, weich
from _figurinen import bogen
from _gestalten import maus
from _stell import zimmer

NAME = "bandachterbahn"
TITEL = "Die Geschenkband-Achterbahn"
MODELL = "Opus 5.6"

WAND = (26, 42, 112)
BAND, BAND_D, WEISS_ = (255, 50, 80), (170, 20, 60), (255, 255, 255)
PAKET, PAKET_D, GOLD, INNEN = (70, 200, 110), (36, 130, 76), (255, 215, 70), (16, 60, 50)
LX, LY, LR = 27, 6.5, 5.5                               # der Looping
BX = 56                                                 # Mitte des Pakets
ROLLT, FERTIG, AUFTRITT, LOS, ENDE = 10, 84, 90, 112, 252
# Nussschale mit zwei Mäusen, 7 breit und 5 hoch, fährt nach rechts
WAGEN = ["pp.pp..", "bb.bb..", "bkabka.", "sssssss", ".sssss."]
WF = {"p": (255, 130, 165), "b": (196, 200, 222), "k": (15, 12, 30), "a": (255, 130, 165), "s": (214, 134, 64)}


def _bahn():
    """Der Weg des Bandes als dichte Punktfolge."""
    p = []

    def kurve(x0, y0, x1, y1, n=24):                    # weicher Übergang zwischen zwei Höhen
        for k in range(n):
            q = k / n
            p.append((x0 + (x1 - x0) * q, y0 + (y1 - y0) * q * q * (3 - 2 * q)))
    kurve(-4, 5, 4, 5, 8)
    kurve(4, 5, 19, 12)
    kurve(19, 12, LX, 12, 8)
    for k in range(48):
        w = math.pi / 2 - 2 * math.pi * k / 48
        p.append((LX + LR * math.cos(w), LY + LR * math.sin(w)))
    kurve(LX, 12, 34, 12, 8)
    kurve(34, 12, 42, 7)
    kurve(42, 7, 47, 10, 14)
    p.append((47, 10))
    return p


BAHN = _bahn()
LAENGE = [0]
for _a, _b in zip(BAHN, BAHN[1:]):
    LAENGE.append(LAENGE[-1] + math.dist(_a, _b))


def ort(s):
    """Punkt und Fahrtrichtung nach s Pixeln Weg."""
    s = min(LAENGE[-1] - 0.01, max(0, s))
    k = next(i for i in range(len(LAENGE) - 1) if LAENGE[i + 1] > s)
    (x0, y0), (x1, y1) = BAHN[k], BAHN[k + 1]
    q = (s - LAENGE[k]) / (LAENGE[k + 1] - LAENGE[k])
    return x0 + (x1 - x0) * q, y0 + (y1 - y0) * q, math.atan2(y1 - y0, x1 - x0)


def _fahrt():
    """Weg je Bild: bergab schnell, oben langsam."""
    s, weg = 8.0, []
    while s < LAENGE[-1] - 0.02:
        weg.append(s)
        s += 0.42 + 0.17 * max(0, ort(s)[1] - 2)
    return weg


FAHRT = _fahrt()
SPRINGT = LOS + len(FAHRT)
DRIN = SPRINGT + 12
TAUCHT = DRIN + 14


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(140, 80, 40), dunkel=(90, 48, 24))


def wagen(bild, x, y, w):
    """Die Nussschale steht auf dem Band bei (x, y), Fahrtrichtung w."""
    c, s = math.cos(w), math.sin(w)
    for py in range(int(y) - 7, int(y) + 8):
        for px in range(int(x) - 7, int(x) + 8):
            dx, dy = px - x, py - y
            u, v = dx * c + dy * s, -(-dx * s + dy * c)  # längs und quer (v zeigt nach oben)
            a, b = round(u + 3), 5 - round(v)
            if 0 <= a < 7 and 0 <= b < 5 and WAGEN[b][a] != ".":
                bild.setze(px, py, WF[WAGEN[b][a]])


def paket(bild, wackel, zu_):
    x = BX - 6 + wackel
    if not zu_:
        bild.rechteck(x, 8, 13, 1, INNEN)
        bild.rechteck(x - 1, 7, 1, 2, PAKET_D)          # aufgeklappte Laschen
        bild.rechteck(x + 13, 7, 1, 2, PAKET_D)
    bild.rechteck(x, 9, 13, 5, PAKET)
    bild.rechteck(x + 5, 9, 3, 5, GOLD)
    bild.rechteck(x, 13, 13, 1, PAKET_D)


def schleife(bild, x, y):
    for s in (-1, 1):
        bild.rechteck(x + 2 * s - (1 if s < 0 else 0), y - 1, 2, 3, GOLD)
        bild.setze(x + 2 * s, y, (220, 150, 40))
    bild.setze(x, y, GOLD)


def extra(bild, f, leer):
    # das Band, so weit es schon liegt
    s = LAENGE[-1] * weich(f, ROLLT, FERTIG) if f < FERTIG else LAENGE[-1]
    if f >= ROLLT:
        k = 0
        while k <= s:
            x, y, w = ort(k)
            bild.setze(x - 0.9 * math.sin(w), y + 0.9 * math.cos(w), BAND_D)
            k += 0.5
        k = 0
        while k <= s:
            x, y, w = ort(k)
            bild.setze(x, y, BAND)
            k += 0.5
    # hinter dem Paketrand: die Mäuse mit der Schleife
    if f >= TAUCHT:
        u = f - TAUCHT
        hoch = min(5, u // 2) + (huepft(u, 1, 8) if u > 12 else 0)
        for x, l in ((BX - 3, True), (BX + 4, False)):
            maus(bild, x, 13 - hoch, f, l, versatz=0 if l else 14)
    wackel = (1 if (f // 2) % 2 else 0) if DRIN <= f < TAUCHT else 0
    if SPRINGT <= f < DRIN:                             # im Bogen ins Paket
        p = (f - SPRINGT) / (DRIN - SPRINGT)
        x, y = bogen(p, 47, 10, BX, 13, 4)
        wagen(bild, x, y, 0.5 * p)
    paket(bild, wackel, False)
    if f >= TAUCHT + 10:
        schleife(bild, BX, 9 - (1 if f < TAUCHT + 14 else 0))
    if ROLLT - 6 <= f < FERTIG + 8:                     # die Rolle
        x, y, w = ort(s)
        r = 3 - 1.4 * s / LAENGE[-1]
        if f >= FERTIG:
            x += (f - FERTIG) * 0.9
            y += 0.4 * (f - FERTIG)
            r = max(0.6, r - 0.15 * (f - FERTIG))
        cx, cy = x + r * math.sin(w), y - r * math.cos(w)
        scheibe(bild, cx, cy, r, BAND)
        if r > 1:
            v = s / 2.2
            bild.setze(cx, cy, WEISS_)
            bild.setze(cx + 1.4 * math.cos(v), cy + 1.4 * math.sin(v), BAND_D)
    if AUFTRITT <= f < LOS:                             # die Nussschale rollt an und zögert kurz
        x, y, w = ort(8 * weich(f, AUFTRITT, LOS - 8))
        wagen(bild, x, y, w)
    elif LOS <= f < SPRINGT:
        x, y, w = ort(FAHRT[f - LOS])
        wagen(bild, x, y, w)


bilder = szene("kammer", [], [eff("ausruf", LOS - 10, 12, 12, 3), eff("stern", TAUCHT, 14, 44, 3), eff("herz", TAUCHT + 16, 24, 46, 6)], ende=ENDE, hinten=hinten, extra=extra)
