"""Um Mitternacht fangen die Häuser im Dorf an zu tanzen, sie wiegen sich, hüpfen und klappern mit den Fensterläden. Als am Morgen die Sonne aufgeht, steht jedes wieder still, nur das kleinste steht auf dem Dach."""
import math

from basis import mischen
from szene import eff, szene
from _buehne import scheibe, weich
from _raffen import gerafft
from _strahlen import strahlen

NAME = "haeusertanz"
TITEL = "Der Tanz der Häuser"
MODELL = "Opus 5.6"

NACHT, MORGEN = (14, 20, 86), (255, 170, 130)
SCHNEE, SCHATTEN = (228, 234, 252), (124, 140, 196)
LICHT, DUNKEL, TUER = (255, 225, 100), (60, 50, 100), (110, 60, 50)
# Mitte, Breite, Höhe der Wand, Farben von Wand und Dach
HAEUSER = ((8, 11, 7, (235, 90, 80), (120, 40, 60)), (21, 9, 9, (90, 190, 220), (40, 80, 150)), (34, 11, 6, (250, 190, 80), (170, 90, 40)), (47, 9, 8, (130, 210, 120), (50, 120, 80)), (58, 7, 5, (245, 130, 190), (150, 50, 120)))
GONG, TANZ, WILD, MUEDE, HELL, STAUNT, ENDE = 22, 38, 92, 140, 160, 184, 232
FEUER = ((0, 14, 0), (22, 41, 1), (46, 28, 2), (70, 54, 0), (92, 8, 1))


def morgen(f):
    return round(weich(f, MUEDE + 8, HELL + 12) * (1 - weich(f, ENDE - 8, ENDE)) * 5) / 5


def hinten(bild, f, leer):
    p = morgen(f)
    for b, h in ((bild, mischen(NACHT, MORGEN, p)), (leer, NACHT)):
        b.rechteck(0, 0, 64, 14, h)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    if f >= MUEDE + 10:                                 # die Sonne geht hinter den Häusern auf
        scheibe(bild, 28, 17 - 13 * weich(f, MUEDE + 10, STAUNT), 4.4, (255, 240, 120))
        bild.rechteck(0, 14, 64, 1, SCHNEE)
        bild.rechteck(0, 15, 64, 1, SCHATTEN)
    for t, x, c in FEUER:
        strahlen(bild, f, TANZ + t, x, 3, (((255, 215, 70), (255, 80, 120)), ((120, 235, 255), (255, 215, 70)), ((255, 130, 220), (255, 240, 200)))[c], 3, NACHT, 22)


def haus(bild, n, f, neigung, hub, kopfueber=False, gesicht="auf"):
    """Ein Haus mit Fensteraugen und Tür als Mund; neigung verschiebt es nach oben hin zur Seite."""
    mitte, breit, wand, farbe, dach = HAEUSER[n]
    halb = breit // 2
    dachhoch = (halb + 2) // 2 + 1
    hoch = wand + dachhoch
    boden = 13 - hub

    def punkt(dx, h, c):
        """h = Zeilen über dem Boden des Hauses."""
        if kopfueber:
            h = hoch - 1 - h
        y = boden - h
        if 0 <= y < 14:
            bild.setze(mitte + dx + round(neigung * h / hoch), y, c)

    for h in range(wand):
        for dx in range(-halb, halb + 1):
            punkt(dx, h, farbe)
    for k in range(dachhoch):
        w = max(0, halb + 1 - 2 * k)
        for dx in range(-w, w + 1):
            punkt(dx, wand + k, dach)
    # Tür und Fensteraugen
    for h in range(2 if wand < 8 else 3):
        for dx in (0, 1) if breit > 8 else (0,):
            punkt(dx, h, TUER)
    ah = wand - 3
    a = 3 if breit > 8 else 2
    for s in (-1, 1):
        for dx in ((-1, 0) if s < 0 else (0, 1)) if breit > 8 else (0,):
            if gesicht == "zu":
                punkt(s * a + dx, ah, DUNKEL)
            else:
                punkt(s * a + dx, ah, LICHT)
                punkt(s * a + dx, ah + 1, LICHT)
        if gesicht == "klappt" and breit > 8:           # die Läden schlagen auf und zu
            punkt(s * a + (-2 if s < 0 else 2), ah, dach)
            punkt(s * a + (-2 if s < 0 else 2), ah + 1, dach)


def extra(bild, f, leer):
    for n in range(5):
        kopf = n == 4 and f >= MUEDE - 6
        neigung = hub = 0
        gesicht = "zu" if f < GONG + 3 * n or f % 64 in (20 + n, 21 + n, 22 + n) else "auf"
        if GONG <= f < TANZ:                            # sie wachen auf und recken sich
            neigung = (1 if (f // 3) % 2 else -1) * (f > GONG + 3 * n)
        elif TANZ <= f < MUEDE:
            wild = f >= WILD
            w = (f - TANZ) * (0.24 if wild else 0.2) + (n % 2) * math.pi * (1 if wild else 0)
            aus = min(1, (MUEDE - f) / 8)
            neigung = (3.4 if wild else 2.8) * math.sin(w) * aus
            hub = round((3 if wild else 1.6) * abs(math.sin(w)) * aus) if wild or n % 2 == (f // 31) % 2 else 0
            neigung = min(neigung, 1) if n == 4 else max(neigung, -2) if n == 0 else neigung     # bleibt im Bild
            gesicht = "klappt" if (f // 5) % 2 else "auf"
            if n == 4 and wild:                         # das kleinste schlägt einen Purzelbaum
                u = f - (MUEDE - 18)
                if u >= 0:
                    hub = round(5 * math.sin(math.pi * min(1, u / 18)))
                    kopf = u > 8
        elif MUEDE <= f < STAUNT and n < 4:
            gesicht = "zu" if (f // 9 + n) % 3 else "auf"
        if kopf and f >= MUEDE:
            neigung, hub = (0.9 * math.sin(f * 0.5) if f > STAUNT else 0), 0
            gesicht = "auf" if f % 40 > 3 else "zu"
        haus(bild, n, f, neigung, hub, kopf, gesicht)


bilder = gerafft(szene("kammer", [], [eff("note", TANZ + 8, 24, 28, 2), eff("note", TANZ + 30, 24, 15, 2), eff("note", WILD + 6, 24, 41, 2), eff("frage", STAUNT, 22, 58, 0)], ende=ENDE, hinten=hinten, extra=extra), 180)
