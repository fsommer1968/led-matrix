"""Ein Hamster läuft im Rad und treibt damit die große Uhr an, aber kurz vor Mitternacht schläft er ein. Da hält ihm die Maus eine Möhre hin, er spurtet los, und die Uhr schlägt zwölf."""
import math

from basis import BUNT
from szene import eff, gestalt, schnarchen, szene
from _buehne import scheibe, weich

NAME = "uhrenhamster"
TITEL = "Der Uhrenhamster"
MODELL = "Opus 5.6"

WAND, ZIFFER, ZEIGER, STRICH = (40, 30, 100), (255, 250, 230), (20, 20, 50), (150, 140, 170)
RAD, SPEICHE, ACHSE = (130, 200, 255), (74, 70, 160), (170, 160, 200)
H = {"b": (245, 165, 70), "w": (255, 240, 220), "k": (15, 10, 20), "r": (255, 120, 140), "o": (215, 120, 40)}
HAMSTER = ["......bb..", ".bbbbbbobb", "bbbbbbbkbb", "bbbbbbbwwr", "bbbbbwwwww", ".bbbbwwww."]
UX, UY, RX, RY = 8, 8, 32, 8
MUEDE, SCHLAF, KOMMT, HAELT, WACH, SPURT, ZWOELF, KNABBERT, ENDE = 40, 62, 78, 104, 118, 124, 154, 174, 218


def drehung(f):
    """Wie weit sich das Rad schon gedreht hat (Bogenmaß)."""
    if f < MUEDE:
        return 0.16 * f
    a = 0.16 * MUEDE
    if f < SCHLAF:
        u = f - MUEDE
        return a + 0.16 * (u - u * u / (2 * (SCHLAF - MUEDE)))
    a += 0.08 * (SCHLAF - MUEDE)
    if f < SPURT:
        return a
    if f < KNABBERT:
        return a + 0.4 * (f - SPURT)
    return a + 0.4 * (KNABBERT - SPURT)


def zeigerwinkel(f):
    """Grad vor zwölf."""
    if f < SCHLAF:
        return -84 + 60 * drehung(f) / drehung(SCHLAF)
    if f < SPURT:
        return -24
    return -24 + 24 * weich(f, SPURT, ZWOELF)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, WAND)


def uhr(bild, f):
    schlaegt = ZWOELF <= f < ZWOELF + 40 and (f // 4) % 2
    x = UX + (1 if schlaegt else 0)
    scheibe(bild, x, UY, 7.1, ZIFFER if f < ZWOELF or (f // 6) % 2 else (255, 230, 110))
    for dx, dy in ((0, -5), (5, 0), (0, 5), (-5, 0)):
        bild.setze(x + dx, UY + dy, (230, 40, 60) if dy == -5 else STRICH)
    w = math.radians(zeigerwinkel(f))
    for k in range(1, 10):
        bild.setze(x + k / 2 * math.sin(w), UY - k / 2 * math.cos(w), ZEIGER)
    for k in range(3):                                  # der kleine Zeiger steht schon fast auf der Zwölf
        bild.setze(x, UY - k, (230, 40, 60))
    # die Welle hinüber zum Rad
    bild.rechteck(16, UY, 9, 2, ACHSE)
    bild.rechteck(16 + int(drehung(f) * 3) % 8, UY, 2, 2, (90, 80, 140))


def rad(bild, f):
    d = drehung(f)
    for k in range(2):
        w = d + k * math.pi / 2
        for r in range(-6, 7):
            bild.setze(RX + r * math.cos(w), RY + r * math.sin(w), SPEICHE)
    for y in range(16):
        for x in range(RX - 8, RX + 9):
            if 6.9 <= math.hypot(x - RX, y - RY) <= 7.7:
                bild.setze(x, y, RAD)


def hamster(bild, f):
    laeuft = f < SCHLAF - 6 or SPURT <= f < KNABBERT
    x, y = RX - 5, 7
    schlaeft = SCHLAF - 6 <= f < WACH
    if schlaeft:
        y = 8
    elif laeuft:
        y = 6 + ((f // (2 if f >= SPURT else 4)) % 2)
    bild.figur(x, y, HAMSTER, H)
    if schlaeft:
        bild.rechteck(x + 6, y + 2, 2, 1, H["o"])
    elif f >= KNABBERT and (f // 12) % 3 == 0:
        bild.setze(x + 7, y + 2, H["o"])
    if laeuft:                                          # flinke Füßchen
        t = (f // (2 if f >= SPURT else 4)) % 2
        for fx in ((1, 6) if t else (3, 8)):
            bild.rechteck(x + fx, min(13, y + 6), 1, 1, H["r"])
    else:
        bild.rechteck(x + 2, y + 5, 2, 1, H["r"])
        bild.rechteck(x + 6, y + 5, 2, 1, H["r"])
    if KNABBERT <= f:                                   # endlich, die Möhre
        moehre(bild, x + 9 - (0 if (f // 4) % 2 else 1), y + 3)


def moehre(bild, x, y):
    bild.rechteck(x, y, 3, 2, (255, 120, 0))
    bild.setze(x + 3, y, (255, 120, 0))
    bild.rechteck(x + 4, y - 1, 1, 3, (60, 210, 80))


def maus(bild, f):
    if f < KOMMT:
        return
    x = round(66 - 18 * weich(f, KOMMT, HAELT - 4))
    huepf = 1 if f >= ZWOELF and (f // 6) % 2 else 0
    y = 7 - huepf - (1 if f < HAELT - 4 and (f // 4) % 2 else 0)
    z, c = gestalt("maus", "sitzt")
    bild.figur(x, y, z, c, spiegeln=True)
    if HAELT <= f < KNABBERT:
        moehre(bild, x - 6 + round(4 * (1 - weich(f, HAELT, HAELT + 8))), y + 3)


def extra(bild, f, leer):
    uhr(bild, f)
    rad(bild, f)
    hamster(bild, f)
    if SCHLAF <= f < WACH:
        schnarchen(bild, f, RX + 10, 4, (230, 235, 255))
    if f >= ZWOELF:                                     # Konfetti
        for n in range(9):
            v = (f - ZWOELF) * 0.35 - (n * 5 % 9)
            x = 41 + n * 7 % 22
            if 0 <= v < 16 and x > 40:
                bild.setze(x + round(math.sin(v + n)), v, BUNT[n % len(BUNT)])
    maus(bild, f)


bilder = szene("kammer", [], [eff("ausruf", KOMMT + 20, 16, 53, 0), eff("note", ZWOELF, 24, 19, 3), eff("note", ZWOELF + 26, 24, 20, 3)], ende=ENDE, hinten=hinten, extra=extra)
