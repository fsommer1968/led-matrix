"""Im Dorf gehen alle Lichter aus, und der große Christbaum steht im Dunkeln. Da schlängelt sich der Zitteraal aus dem Teich, wickelt sich rund um den Baum und leuchtet selbst in allen Farben, schöner als jede Lichterkette."""
import math

from szene import eff, szene
from _buehne import weich
from _form import bunt, halbbreit, tannenbaum
from _stell import platzer, stell, zu

NAME = "zitteraal"
TITEL = "Der Zitteraal"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (12, 18, 66), (150, 165, 215), (70, 84, 140)
WAND, FENSTER, DACH = (110, 40, 50), (255, 205, 80), (215, 225, 250)
WASSER, WASSER_H = (30, 90, 190), (110, 180, 255)
AAL, AAL_H = (120, 80, 235), (185, 160, 255)
TX, OBEN = 28, 1                                        # Christbaum
AUS, TAUCHT, KRIECHT, OBENAN, AN, FREUT, ENDE = 26, 54, 70, 150, 160, 170, 226


def haus(b, x, breit, an=True):
    b.rechteck(x, 6, breit, 8, WAND)
    b.rechteck(x - 1, 5, breit + 2, 1, DACH)
    b.rechteck(x + 1, 4, breit - 2, 1, DACH)
    for dx in (2, breit - 5):
        b.rechteck(x + dx, 8, 3, 3, FENSTER if an else (30, 24, 60))


def hinten(bild, f, leer):
    an = strom(f)
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
        haus(b, 1, 11, an if b is bild else True)
        b.rechteck(49, 14, 15, 2, WASSER)
        b.rechteck(52, 14, 4, 1, WASSER_H)
        tannenbaum(b, TX, OBEN, 12)
    if f < KRIECHT + 30:                                # danach ist der Aal selbst die Lichterkette
        lichter(bild, an)
    lichter(leer, True)


def strom(f):
    if f < AUS or f >= AN + 6:
        return True
    return f < AUS + 14 and (f // 3) % 3 == 1           # flackert und geht aus


def lichter(b, an):
    """Die gewöhnliche Lichterkette, bevor der Strom ausfällt."""
    for n, (dx, y) in enumerate(((0, 3), (-2, 5), (2, 6), (-4, 8), (1, 8), (5, 9), (-6, 11), (-1, 11), (4, 12), (8, 12))):
        b.setze(TX + dx, y, (255, 215, 90) if an else (24, 60, 50))


def weg():
    """Der ganze Weg des Aals: aus dem Teich, über den Schnee, in Windungen zur Spitze. (x, y, vorn?)"""
    punkte = [(54 - k * 0.5, 13 + (0.8 if k < 4 else 0), True) for k in range(36)]
    runden = 3.25
    n = 170
    for k in range(n):
        u = k / (n - 1)
        y = 12.4 - (12.4 - OBEN - 1.4) * u
        w = 2 * math.pi * runden * u
        halb = max(1.0, halbbreit(y, OBEN) + 0.6)
        punkte.append((TX + halb * math.cos(w), y, math.sin(w) >= 0))
    return punkte


WEG = weg()


def spitze(f):
    if f < KRIECHT:
        return 0
    return round((len(WEG) - 1) * weich(f, KRIECHT, OBENAN) ** 1.0)


def aal(bild, f, vorn):
    if f < TAUCHT:
        return
    s = spitze(f)
    if f < KRIECHT:                                     # der Kopf schaut aus dem Teich
        p = weich(f, TAUCHT, TAUCHT + 10)
        if vorn:
            hoch = round(5 * p)
            bild.rechteck(54, 14 - hoch, 3, hoch, AAL)
            if hoch > 2:
                kopf(bild, 54, 14 - hoch, f)
        return
    an = f >= AN
    for k in range(s + 1):
        x, y, v = WEG[k]
        if v != vorn:
            continue
        c = bunt(k // 12 - f // 12) if an else AAL_H if (k // 5) % 4 == 0 else AAL
        bild.setze(x, y, c)
        bild.setze(x, y - 1, c)
    x, y, v = WEG[s]
    if vorn and (v or s >= len(WEG) - 2):
        kopf(bild, round(x), round(y) - 1, f, s >= len(WEG) - 2)


def kopf(bild, x, y, f, oben=False):
    if oben:                                            # ganz oben schaut er von der Spitze
        x, y = TX, 1
    bild.rechteck(x - 2, y - 1, 5, 4 if oben else 3, AAL_H)
    if zu(f, 44) or f >= FREUT and (f // 14) % 3 == 0:
        bild.setze(x - 1, y, AAL)
        bild.setze(x + 1, y, AAL)
    else:
        bild.setze(x - 1, y, (10, 10, 30))
        bild.setze(x + 1, y, (10, 10, 30))
    if oben:
        bild.rechteck(x - 1, y + 1, 3, 1, (255, 70, 120))


def kind(bild, f):
    x, h = 43, "steht"
    if f < AUS:
        h = "jubelt" if (f // 10) % 2 else "steht"
    elif f < TAUCHT:
        h = "steht"
    elif f >= FREUT:
        h = "jubelt" if (f // 7) % 2 else "winkt"
    hoch = 1 if f >= FREUT and (f // 7) % 2 else 0
    if KRIECHT - 6 <= f < KRIECHT + 26:                 # es hüpft über den Aal hinweg in die Luft
        hoch = round(4 * abs(math.sin((f - KRIECHT + 6) * math.pi / 16)))
    stell(bild, "kind_rot", x, 13 - hoch, h, f // 5, True)


def extra(bild, f, leer):
    if TAUCHT - 14 <= f < TAUCHT:                       # es blubbert
        for k in range(3):
            if (f // 3 + k) % 3:
                bild.setze(53 + 2 * k, 13 - (f + k) % 2, WASSER_H)
    if f >= KRIECHT:
        aal(bild, f, False)
        tannenbaum(bild, TX, OBEN, 12)
    aal(bild, f, True)
    platzer(bild, f, AN, TX, 6, (255, 255, 160), 14, 10)
    kind(bild, f)


bilder = szene("kammer", [], [eff("frage", AUS + 14, 18, 43, 0), eff("ausruf", TAUCHT + 4, 12, 47, 1), eff("herz", FREUT + 6, 30, 48, 4)], ende=ENDE, hinten=hinten, extra=extra)
