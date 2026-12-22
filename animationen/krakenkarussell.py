"""Das Kettenkarussell steht still und rührt sich nicht, enttäuscht hängen die Mäuse in ihren Sitzen, da kommt der Krake, stellt sich auf das Podest, nimmt an jeden Arm eine Maus und dreht sich. Schneller und schneller, bis um Mitternacht aus seinem Hut ein Feuerwerk sprüht."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import draussen, scheibe, weich
from _form import mal, strich
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen
from _truhe import MVF

NAME = "krakenkarussell"
TITEL = "Das Krakenkarussell"
MODELL = "Opus 5.6"

NACHT = (22, 26, 92)
KRAKE, KRAKE_H = (170, 80, 230), (214, 150, 255)
FELL = ((200, 204, 230), (230, 190, 140), (176, 184, 226), (240, 214, 224))
MAUS = ["a...a", ".bbb.", "bkbkb", ".bab."]
SITZ = ((255, 80, 90), (255, 200, 60), (90, 220, 120), (90, 170, 255))
X = 32
KOMMT, HOCH, WEG, GREIFT, DREHT, KNALL, ENDE = 48, 74, 78, 88, 104, 176, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):
        for x, y in ((3, 4), (17, 1), (47, 2), (61, 5)):
            b.setze(x, y, (180, 190, 240))
        b.rechteck(X - 7, 12, 15, 2, (230, 60, 100))    # das Podest
        for k in range(0, 15, 4):
            b.rechteck(X - 7 + k, 12, 2, 1, (255, 215, 90))
    for n, (t, x, y) in enumerate(((KNALL + 4, 6, 5), (KNALL + 14, 58, 5), (KNALL + 32, 6, 5), (KNALL + 42, 58, 5))):
        strahlen(bild, f, t, x, y, ((255, 250, 210), SITZ[n % 4]), 5, NACHT, 26)


def drehung(f):
    if f < DREHT:
        return 0.55
    u = f - DREHT
    return 0.55 + 0.0011 * u * u if u < 90 else 0.55 + 8.91 + 0.198 * (u - 90)


def maus(b, x, y, f, n, art="auf"):
    z = list(MAUS)
    if zu(f, 44, 6 + 9 * n) or art == "froh" and (f // 7 + n) % 2:
        z[2] = "bbbbb"
    if art == "froh":
        z[3] = ".brb."
    x, y = round(x), round(y)
    b.rechteck(x - 2, y + 1, 5, 1, SITZ[n])
    mal(b, x + 0.5, y, z, {**MVF, "b": FELL[n], "r": (220, 50, 90)})


def krake(b, x, y, f, froh):
    """Kopf des Kraken, 11 breit und 8 hoch; unterste Zeile y."""
    x, y = round(x), round(y)
    scheibe(b, x, y - 4, 4.2, KRAKE)
    b.rechteck(x - 4, y - 3, 9, 3, KRAKE)
    b.rechteck(x - 2, y - 8, 3, 1, KRAKE_H)
    for dx in (-2, 2):
        if zu(f, 50, 14) or froh and (f // 9) % 2:
            b.rechteck(x + dx - 1, y - 3, 3, 1, (60, 20, 90))
        else:
            b.rechteck(x + dx - 1, y - 5, 3, 3, (255, 255, 255))
            b.rechteck(x + dx, y - 4, 1, 2, (30, 16, 60))
    b.rechteck(x - 1, y - 1, 3, 1, (90, 20, 110))


def extra(bild, f, leer):
    froh = f >= DREHT + 20
    # das alte Karussell: Mast, Dach und Ketten
    weg = 40 * weich(f, WEG, WEG + 16)
    plaetze = []
    for n in range(4):
        plaetze.append((X + (-22, -11, 11, 22)[n], 10))
    if f < WEG + 16:
        dy = -weg
        bild.rechteck(X - 1, 3 + round(dy), 3, 9, (150, 160, 200))
        bild.rechteck(X - 24, 2 + round(dy), 49, 1, (110, 120, 170))
        bild.rechteck(X - 14, 1 + round(dy), 29, 1, (140, 150, 196))
        bild.rechteck(X - 5, round(dy), 11, 1, (170, 180, 220))
    if f < WEG:
        for x, y in plaetze:
            bild.rechteck(x - 3, 3, 1, 8, (110, 120, 170))
            bild.rechteck(x + 3, 3, 1, 8, (110, 120, 170))
        for n, (x, y) in enumerate(plaetze):
            maus(bild, x, y, f, n)
        if 16 < f < KOMMT:
            frage(bild, X + 4, 5)
    # der Krake kommt gelaufen und klettert hinauf
    ky, kx = 11, X
    if f < KOMMT:
        pass
    elif f < WEG:
        p = weich(f, KOMMT, HOCH)
        kx = 76 - (76 - X) * p
        ky = 13 - 2 * weich(f, HOCH - 8, HOCH) - (f // 4) % 2 * (p < 1)
        for k in range(4):                              # er läuft vor den Sitzen vorbei auf seinen Armen
            s = (-4, -2, 2, 4)[k]
            bild.rechteck(round(kx) + s, round(ky), 1, max(1, 14 - round(ky)), KRAKE)
        krake(bild, kx, ky, f, False)
    if f < WEG:
        return
    a0 = drehung(f)
    schwung = weich(f, DREHT, DREHT + 50)
    radius = 20 + 1.5 * schwung
    dinge = []
    for n in range(4):
        w = a0 + n * math.pi / 2
        mx = X + (radius + 1) * math.cos(w)
        my = 10.4 + (1.2 + 1.8 * schwung) * math.sin(w) - 2.2 * schwung
        p = weich(f, WEG, GREIFT)
        if p < 1:
            mx = plaetze[(2, 1, 0, 3)[n]][0] * (1 - p) + mx * p
            my = 10 * (1 - p) + my * p
        dinge.append((math.sin(w), n, mx, my))
    dinge.sort()

    def arm(mx, my):
        s = 1 if mx > X else -1
        knick = ((X + 4 * s + mx) / 2, min(9, my - 3) - 1.5 * schwung)
        strich(bild, [(X + 3 * s, 9), knick, (round(mx) - (1 if s > 0 else 0), round(my) - 3)], KRAKE, 2)

    for tiefe, n, mx, my in dinge:                      # erst was hinten ist
        if tiefe < 0:
            arm(mx, my)
            maus(bild, mx, my, f, n, "froh" if froh else "auf")
    for k in (-3, -1, 1, 3):
        bild.rechteck(X + k, 11, 1, 1, KRAKE)
    krake(bild, X, 11, f, froh)
    # das spitze Hütchen
    if f >= DREHT:
        b = (f // 6) % 2 if f >= KNALL else 0
        bild.rechteck(X - 1, 2, 3, 1, (255, 215, 60))
        bild.rechteck(X, 0 + b, 1, 2, (255, 80, 110))
    for tiefe, n, mx, my in dinge:
        if tiefe >= 0:
            arm(mx, my)
            maus(bild, mx, my, f, n, "froh" if froh else "auf")
    if f >= KNALL:                                      # Funken aus dem Hut
        for k in range(6):
            u = (f + 5 * k) % 20
            s = (k % 4 - 1.5) * 0.9
            y = 1 - 0.5 * u + 0.05 * u * u
            if y >= 0:
                bild.setze(X + s * u, y, SITZ[k % 4])


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 192)
