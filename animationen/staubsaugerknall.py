"""Am Neujahrsmorgen saugt der Wichtel das ganze Konfetti auf. Der Beutel des Staubsaugers wird dicker und dicker, bis er ihm über den Kopf wächst und mit einem Puff platzt, und alles ist noch bunter als vorher."""
import math

from basis import BUNT
from szene import eff, gestalt, szene
from _buehne import scheibe

NAME = "staubsaugerknall"
TITEL = "Der Staubsaugerknall"
MODELL = "Opus 5.6"

WAND, LEISTE, BODEN, BODEN_D = (70, 60, 150), (130, 115, 205), (225, 190, 150), (185, 145, 110)
BEUTEL, BEUTEL_H, NAHT, ROT, ROT_D, ROHR = (80, 190, 230), (170, 235, 255), (45, 130, 180), (230, 45, 60), (160, 25, 45), (215, 220, 235)
SCHNIPSEL = [(3 + 3 * n, 13 - (n * 7) % 3 // 2, BUNT[(n * 4) % len(BUNT)]) for n in range(20)]
VIEL = [((n * 23) % 64, 13 - (n * 5) % 4 // 2, BUNT[(n * 2) % len(BUNT)]) for n in range(46)]
LOS, DA, WACKELT, KNALL, GELANDET, LACHT, ENDE = 20, 122, 124, 150, 186, 192, 246
START, ZIEL = 14, 44                                    # Mitte des Beutels am Anfang und am Ende


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, WAND)
        b.rechteck(0, 13, 64, 1, LEISTE)
        b.rechteck(0, 14, 64, 1, BODEN)
        b.rechteck(0, 15, 64, 1, BODEN_D)


def ort(f):
    """Mitte des Staubsaugers."""
    return START + (ZIEL - START) * min(1, max(0, (f - LOS) / (DA - LOS)))


def duese(f):
    return ort(f) + 13


def dicke(f):
    """Halbmesser des Beutels."""
    r = 2.2 + 3.3 * min(1, max(0, (f - LOS) / (DA - LOS)))
    if f >= WACKELT:
        r += 0.3 + 0.4 * ((f // 3) % 2)
    return r


def konfetti_boden(bild, f):
    if f < KNALL:
        d = duese(f)
        for x, y, c in SCHNIPSEL:
            if x > d + 4:
                bild.rechteck(x, y, 2, 1, c)
            elif x > d:                                 # es wird angesaugt
                bild.setze(x - (d + 4 - x) * 0.5, y, c)
    else:                                               # und jetzt fällt alles doppelt so bunt herunter
        for n, (x, y, c) in enumerate(VIEL):
            u = f - KNALL
            dauer = 18 + n % 17
            if u >= dauer:
                bild.rechteck(x, y, 2, 1, c)
            else:
                p = u / dauer
                bild.rechteck(round(ZIEL + (x - ZIEL) * min(1, p * 1.3)), round(7 + (y - 7) * p * p - 26 * p * (1 - p)), 2, 1, c)


def sauger(bild, f):
    x = ort(f)
    if f < KNALL:
        r = dicke(f)
        cy = 12 - r
        dx = (0, 1, 0, -1)[(f // 2) % 4] if f >= WACKELT else 0
        scheibe(bild, x + dx, cy, r, BEUTEL)
        bild.rechteck(round(x + dx + r * 0.35), round(cy - r + 1.5), 1, max(1, round(2 * r - 2)), NAHT)
        bild.rechteck(round(x + dx - r * 0.5), round(cy - r * 0.6), max(1, round(r * 0.5)), 1, BEUTEL_H)
        if r > 4:                                       # der Stoff spannt, Konfetti schimmert durch
            for k in range(4):
                bild.setze(x + dx + (r - 2) * math.cos(k * 1.7 + 0.5), cy + (r - 2) * math.sin(k * 1.7 + 0.5), BUNT[(k * 2) % len(BUNT)])
    else:                                               # nur noch ein schlaffer Fetzen
        bild.rechteck(round(x) - 3, 11, 5, 1, BEUTEL)
        bild.setze(round(x) - 4, 10, BEUTEL)
        bild.setze(round(x) + 2, 10, NAHT)
    x = round(x)
    bild.rechteck(x - 3, 12, 8, 2, ROT)
    bild.rechteck(x - 3, 13, 8, 1, ROT_D)
    for k in range(6):                                  # Schlauch und Düse
        bild.setze(x + 5 + k, 11 + (1 if k > 2 else 0), ROHR)
    bild.rechteck(x + 10, 12, 3, 2, ROHR)


def wichtel(bild, f):
    x = ort(f) - 9
    geht = LOS <= f < DA
    h = "geht" if geht else "steht"
    if WACKELT <= f < KNALL or f >= LACHT:
        h = "jubelt"
    y = 13
    if KNALL <= f < KNALL + 20:                         # der Puff wirft ihn um
        u = f - KNALL
        x -= min(10, u * 0.8)
        y -= round(4 * math.sin(math.pi * u / 20))
    elif f >= KNALL + 20:
        x -= 10
        if f >= LACHT and (f // 6) % 2:
            y -= 1
    n = {"geht": 2, "jubelt": 1, "steht": 1}[h]
    z, c = gestalt("wichtel", h, (f // 4) % n)
    x = round(x)
    if f < LOS or geht:
        bild.rechteck(x + 2, y - 3, 5, 1, ROHR)
    bild.figur(x - len(z[0]) // 2, y - len(z) + 1, z, c)
    if f >= KNALL + 24:                                 # voller Schnipsel
        for k, (dx, dy) in enumerate(((0, -7), (1, -5), (-1, -3), (1, -2), (0, -1))):
            bild.setze(x + dx, y + dy, BUNT[(k * 2 + 3) % len(BUNT)])


def extra(bild, f, leer):
    konfetti_boden(bild, f)
    sauger(bild, f)
    wichtel(bild, f)
    u = f - KNALL
    if 0 <= u < 8:                                      # puff
        for k in range(12):
            w = k * math.pi / 6
            for q in (0, 2):
                bild.setze(ZIEL + (4 + u + q) * math.cos(w), 6 + (3 + u + q) * math.sin(w), (255, 255, 255) if u < 5 else BEUTEL_H)


bilder = szene("kammer", [], [eff("ausruf", WACKELT + 2, 20, 27, 1), eff("herz", LACHT + 10, 28, 32, 5)], ende=ENDE, hinten=hinten, extra=extra)
