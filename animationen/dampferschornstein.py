"""Im dichten Nebel steigt der Weihnachtsmann in einen dicken roten Schornstein, da tutet es, der Nebel verzieht sich, und es ist der Schornstein eines Dampfers auf hoher See. Mit der nächsten Dampfwolke fliegt er rußschwarz heraus, und der Kapitän bekommt sein Geschenk."""
import math

from szene import eff, szene
from _buehne import scheibe, weich
from _gestalten import wurf
from _stell import zu

NAME = "dampferschornstein"
TITEL = "Der falsche Schornstein"
MODELL = "Opus 5.6"

NACHT, NEBEL, NEBEL_H, MEER, MEER_H = (12, 22, 84), (120, 132, 172), (170, 180, 212), (0, 78, 160), (60, 150, 230)
ROT, ROT_H, RUSS = (225, 40, 40), (255, 110, 90), (40, 40, 56)
WM = ["..rrrw", ".rrrr.", ".wwww.", ".hkhk.", ".wwww.", "rrwwrr", "rrrrrr", ".kk.kk"]
WC = {"r": (240, 30, 45), "w": (255, 255, 255), "h": (245, 200, 165), "k": (20, 15, 30)}
WS = {**WC, "h": (215, 170, 140), "w": (100, 100, 124), "r": (205, 36, 46)}
REN = ["..g.g", "..ggg", "...bk", "bbbbr", "bbbb.", "b..b."]
RC = {"g": (240, 215, 150), "b": (205, 140, 85), "k": (20, 15, 30), "r": (255, 60, 50)}
KAPITAEN = [".wwww.", "wwwwww", ".kkkkk", ".hkhk.", ".hhhh.", "bbyybb", "hbbbbh", ".b..b."]
KC = {"w": (255, 255, 255), "k": (20, 15, 40), "h": (245, 200, 165), "b": (60, 120, 245), "y": (255, 215, 70)}
RX = 29                                                 # Mitte des Schornsteins
LANDET, SPRINGT, DRIN, TUTET, KLAR, FLIEGT, STEHT, GIBT, ENDE = 28, 38, 54, 72, 108, 128, 148, 160, 214


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, NACHT)
        b.rechteck(0, 13, 64, 1, MEER_H)
        b.rechteck(0, 14, 64, 2, MEER)
    for x, y in ((6, 1), (55, 2)):
        bild.setze(x, y, (200, 205, 240))


def dampfer(bild, f):
    bild.rechteck(8, 9, 48, 1, (255, 255, 255))         # Reling, Rumpf
    for k in range(4):
        bild.rechteck(9 + k, 10 + k, 46 - 2 * k, 1, (200, 45, 50) if k == 3 else (26, 30, 62))
    for x in range(16, 50, 6):
        bild.rechteck(x, 11, 2, 1, (255, 215, 90))
    bild.rechteck(22, 6, 19, 3, (232, 236, 250))        # Aufbau mit Fenstern
    for x in (23, 35, 38):
        bild.rechteck(x, 7, 2, 1, (90, 190, 255))
    for k in range(3):                                  # Wellen
        x = (12 + 22 * k - f // 5) % 64
        bild.rechteck(x, 14, 4, 1, MEER_H)


def schornstein(bild, f):
    bild.rechteck(RX - 4, 2, 9, 7, ROT)
    bild.rechteck(RX - 4, 4, 9, 1, (255, 255, 255))
    bild.rechteck(RX - 4, 1, 9, 1, RUSS)
    bild.rechteck(RX - 3, 2, 1, 2, ROT_H)
    bild.rechteck(RX - 3, 5, 1, 4, ROT_H)


def nebel(bild, f):
    p = weich(f, TUTET + 4, KLAR)
    if p >= 1:
        return
    oben = 6 + 10 * p
    for x in range(0, 64, 4):
        y = round(oben + 1.2 * math.sin(x * 0.35 + f // 6 * 0.3))
        bild.rechteck(x, y, 4, 16 - y, NEBEL)
        bild.rechteck(x, y, 4, 1, NEBEL_H)


def dampf(bild, f):
    for t in (TUTET, TUTET + 24, FLIEGT - 2):
        u = f - t
        if 0 <= u < 26:
            for k in range(3):
                v = u - 4 * k
                if 0 <= v < 18:
                    scheibe(bild, RX + 2 + v * 0.7 + 2 * k, max(0, 0.5 - v * 0.05), 1.2 + v * 0.1, (225, 230, 245) if v < 12 else (120, 130, 175))


def schlitten(bild, f):
    if f < LANDET:
        x = -14 + 24 * weich(f, 0, LANDET)
    else:
        x = 10
    x, y = round(x), 5 + ((f // 12) % 2)
    if f > KLAR:
        y -= 1
    bild.rechteck(x - 5, y - 2, 1, 3, (255, 205, 60))   # Schlitten mit goldener Kufe
    bild.rechteck(x - 4, y - 1, 6, 2, (230, 40, 60))
    bild.rechteck(x - 5, y + 2, 8, 1, (255, 205, 60))
    bild.setze(x + 3, y + 1, (255, 205, 60))
    bild.figur(x + 6, y - 4, REN, RC)                   # das Rentier davor
    bild.rechteck(x + 3, y, 3, 1, (255, 205, 60))
    return x, y


def paket(bild, x, y):
    x, y = round(x), round(y)
    bild.rechteck(x - 2, y - 3, 4, 4, (90, 215, 110))
    bild.rechteck(x - 2, y - 2, 4, 1, (255, 230, 90))
    bild.rechteck(x - 1, y - 4, 2, 1, (255, 230, 90))


def mann(bild, x, y, farben, reihen=8):
    """Kleiner Weihnachtsmann, Füße auf y; reihen = so viele von oben sind zu sehen."""
    bild.figur(round(x) - 3, round(y) - 7, WM[:reihen], farben)


def extra(bild, f, leer):
    if f > TUTET:
        dampfer(bild, f)
    schornstein(bild, f)
    sx, sy = schlitten(bild, f)
    if f < SPRINGT:
        mann(bild, sx - 1, sy + 3, WC, 5)
        bild.rechteck(sx - 4, sy + 1, 6, 1, (230, 40, 60))
    elif f < DRIN - 4:
        x, y = wurf((f - SPRINGT) / (DRIN - 4 - SPRINGT), sx - 1, sy + 3, RX, 7, 2)
        mann(bild, x, max(7, y), WC, 8 if y < 9 else 6)
        schornstein(bild, f)
    elif f < TUTET:                                     # er rutscht hinein
        tief = round(7 * weich(f, DRIN - 4, DRIN + 14))
        if tief < 7:
            for n, r in enumerate(WM):
                if n + tief <= 2:
                    bild.figur(RX - 3, n + tief - 1, [r], WC)
        schornstein(bild, f) if tief >= 7 else None
    nebel(bild, f)
    dampf(bild, f)
    if f >= KLAR - 6:                                   # der Kapitän kommt an Deck
        x = 60 - 10 * weich(f, KLAR - 6, KLAR + 12)
        z = list(KAPITAEN)
        if zu(f, 44) or f >= GIBT + 14 and (f // 10) % 2:
            z[3] = z[3].replace("k", "h")
        hoch = 1 if f >= GIBT + 14 and (f // 8) % 2 else 0
        bild.figur(round(x) - 3, 8 - 7 - hoch, z, KC, spiegeln=True)
    if f >= FLIEGT:                                     # Plopp, schwarz wie ein Ofenrohr
        p = min(1, (f - FLIEGT) / (STEHT - FLIEGT))
        x, y = wurf(p, RX, 7, 40, 8, 0)
        y = y - (0 if p >= 1 else 3 * math.sin(math.pi * p))
        mann(bild, x, max(7, y), WS)
        q = weich(f, GIBT, GIBT + 10)
        if f >= STEHT + 4:
            paket(bild, 44 + 1 * q, 8 - (1 if q >= 1 and (f // 8) % 2 else 0))


bilder = szene("kammer", [], [eff("note", TUTET + 2, 16, 50, 3), eff("ausruf", FLIEGT + 2, 14, 53, -2), eff("herz", GIBT + 12, 36, 45, 1)], ende=ENDE, hinten=hinten, extra=extra)
