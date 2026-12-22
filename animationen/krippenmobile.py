"""Das Kind in der Krippe kann nicht einschlafen und greift nach dem großen Stern. Da kommt der Stern herunter, hängt sich Mond, Engel, Schaf und Herz an Fäden und wiegt sich als Mobile über der Krippe, bis dem Kind die Augen zufallen."""
import math

from szene import szene
from _beiwerk import zzz
from _buehne import draussen, huepft, weich
from _form import mal, strich
from _raffen import gerafft
from _stell import zu

NAME = "krippenmobile"
TITEL = "Das Mobile über der Krippe"
MODELL = "Opus 5.6"

NACHT, SAND, SAND_D = (18, 22, 88), (214, 176, 108), (130, 100, 74)
GOLD, HELL, HOLZ, HOLZ_D, STROH = (255, 210, 60), (255, 248, 190), (200, 122, 66), (134, 76, 42), (255, 222, 110)
MOND = [".gg", "gg.", "gg.", ".gg"]
ENGEL = ["..y..", "a.h.a", "aawaa", ".www.", "wwwww"]
SCHAF = [".www..", "wwwwkk", "wwwwkk", ".k.k.."]
HERZ = [".r.r.", "rrrrr", ".rrr.", "..r.."]
FARBEN = {"g": (255, 226, 110), "y": (255, 215, 60), "h": (245, 200, 165), "a": (150, 210, 255), "w": (250, 250, 255), "k": (70, 62, 110), "r": (255, 60, 110)}
DINGE = (MOND, ENGEL, SCHAF, HERZ)
CX = 32
SINKT, HOLT, DREHT, SCHLAEFT, ENDE = 44, 70, 112, 196, 254
START = ((7, 5), (69, 6), (18, 13), (32, 8))            # hier warten Mond, Engel, Schaf und Herz
PLATZ = (-22, 22, -14, 14)                              # Spalten am Balken, von der Mitte aus


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT, SAND, SAND_D)
    for b in (bild, leer):
        for x, y in ((18, 1), (46, 1)):
            b.setze(x, y, (150, 150, 205))


def stern(bild, x, y, f):
    """Großer Stern, 9 breit und 7 hoch."""
    x, y = round(x), round(y)
    for dy, b in ((-3, 1), (-2, 1), (-1, 3), (0, 9), (1, 5), (2, 5), (3, 1)):
        if dy == 3:
            bild.setze(x - 2, y + dy, GOLD)
            bild.setze(x + 2, y + dy, GOLD)
        else:
            bild.rechteck(x - b // 2, y + dy, b, 1, GOLD)
    bild.rechteck(x - 1, y - 1, 3, 2, HELL)
    if (f // 9) % 2:
        bild.setze(x - 5, y - 2, HELL)
        bild.setze(x + 5, y - 2, HELL)


def krippe(bild, f):
    """Krippe mit dem Kind; es zappelt und greift nach dem Stern, bis es schläft."""
    wach = f < SCHLAEFT
    for k in range(8):
        bild.rechteck(CX - 9 + (k > 5), 12, 18, 1, STROH)
    bild.rechteck(CX - 8, 12, 16, 1, HOLZ)
    bild.rechteck(CX - 7, 13, 14, 1, HOLZ_D)
    for s in (-1, 1):
        bild.setze(CX - 0.5 + s * 8.5, 11, STROH)
        bild.setze(CX - 0.5 + s * 6.5, 14, HOLZ)
    bild.rechteck(CX - 8, 11, 16, 1, STROH)
    zappelt = (f // 4) % 2 if f < SINKT else 0
    bild.rechteck(CX - 1, 10, 7, 2, (110, 180, 255))    # Decke
    bild.rechteck(CX - 1, 10, 7, 1, (170, 215, 255))
    kx, ky = CX - 5, 8
    bild.rechteck(kx, ky, 4, 4, (248, 206, 172))        # Kopf
    bild.rechteck(kx, ky, 4, 1, (190, 120, 70))
    if wach and not zu(f, 46, 10):
        bild.setze(kx + 1, ky + 2, (24, 14, 34))
        bild.setze(kx + 3, ky + 2, (24, 14, 34))
        if f < SINKT:
            bild.setze(kx + 2, ky + 3, (220, 90, 90))
    else:
        bild.setze(kx + 1, ky + 2, (190, 130, 110))
        bild.setze(kx + 3, ky + 2, (190, 130, 110))
    if wach and f < SCHLAEFT - 24:                      # die Ärmchen
        for s, hx in ((0, CX + 1), (1, CX + 4)):
            h = 2 + ((f // 5 + s) % 2 if f < SINKT or f > DREHT else 1) + zappelt
            bild.rechteck(hx, 10 - h, 1, h, (248, 206, 172))


def extra(bild, f, leer):
    if f < SINKT:                                       # er steht hoch und klein am Himmel
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            bild.setze(CX + dx, 1 + dy, GOLD if dx or dy else HELL)
        if (f // 8) % 2:
            bild.setze(CX - 2, 1, HELL)
            bild.setze(CX + 2, 1, HELL)
    ruhe = 1 if f < SCHLAEFT else 0.6                   # der Balken wiegt sich, zum Schluss ganz sacht
    neigung = 0.085 * ruhe * math.sin((f - DREHT) * 0.085) * weich(f, DREHT, DREHT + 10)
    for n, z in enumerate(DINGE):
        t = HOLT + 10 * n
        p = weich(f, t, t + 16)
        x0, y0 = START[n]
        if n == 1:
            x0 -= 12 * weich(f, 10, 34)
            y0 += round(math.sin(f * 0.2))
        if n == 2 and p == 0:
            y0 -= huepft(f, 2, 9) if f > SINKT else 0
        if n == 3 and p == 0:
            continue
        balken = 3 + PLATZ[n] * neigung
        zx = CX + PLATZ[n] + (math.sin((f - DREHT) * 0.085 + n) * ruhe if f > DREHT else 0)
        zy = balken + 2 + len(z) + (1 if n < 2 else 0)
        x, y = x0 + (zx - x0) * p, y0 + (zy - y0) * p
        if p > 0.6:                                     # der Faden
            strich(bild, [(CX + PLATZ[n], balken), (x, round(y) - len(z))], (170, 176, 225))
        mal(bild, x, y, z, FARBEN)
    b = round(22 * weich(f, HOLT, HOLT + 14))           # der Balken, an dem alles hängt
    for dx in range(-b, b + 1):
        bild.setze(CX + dx, 3 + dx * neigung, (225, 190, 120))
    if f >= SINKT:
        p = weich(f, SINKT, HOLT)
        if p > 0.3:
            stern(bild, CX, 1 + 2 * p, f)
        else:
            for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (2, 0), (-2, 0)):
                bild.setze(CX + dx, 1 + dy, GOLD)
    krippe(bild, f)
    if f >= SCHLAEFT + 6:
        zzz(bild, f, CX - 11, 9)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 236)
