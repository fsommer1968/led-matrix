"""Der Igel schaut traurig zu, weil er keine Rakete hat, da rieseln die Funken vom Himmel, und auf jedem Stachel bleibt einer sitzen. Bald glitzert er selbst wie eine riesige Wunderkerze, er schüttelt sich, und lauter Sterne fliegen zurück an den Himmel."""
import math

from szene import eff, szene
from _buehne import draussen, weich
from _stell import bluete, zu

NAME = "funkenigel"
TITEL = "Der Funkenigel"
MODELL = "Opus 5.6"

HIMMEL = (14, 18, 80)
STACHEL, STACHEL_H, GESICHT, GESICHT_D, NASE = (120, 68, 40), (170, 110, 70), (235, 195, 150), (190, 140, 100), (20, 12, 24)
BUNT = [(255, 90, 120), (255, 225, 80), (90, 230, 255), (120, 240, 130), (255, 140, 240)]
IX = 30                                                 # Mitte des Igels
KNALLE = [(8, 9, 4, 0), (30, 53, 4, 1), (52, 32, 3, 2), (74, 13, 4, 3), (92, 48, 3, 4)]
VOLL, STAUNT, SCHUETTELT, FLIEGT, OBEN, ENDE = 134, 138, 164, 178, 200, 240
# Stachelspitzen: (x, y) rund um den Rücken, von hinten nach vorn
SPITZEN = [(IX + round(12.5 * math.cos(w)), 12 - round(9.6 * math.sin(w))) for w in [math.pi * (0.97 - 0.058 * k) for k in range(13)]]
STERNE = [(3 + (k * 23) % 59, 1 + (k * 7) % 6) for k in range(13)]


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def igel(bild, f):
    dx = (f // 2) % 2 * 2 - 1 if SCHUETTELT <= f < FLIEGT + 4 else 0
    atmet = 1 if f < VOLL and (f // 24) % 2 else 0
    x0 = IX + dx
    for y in range(5, 14):                              # der runde Rücken
        halb = math.sqrt(max(0, 1 - ((13.5 - y) / 9) ** 2)) * 11
        bild.rechteck(round(x0 - halb), y, round(2 * halb * 0.86) + 1, 1, STACHEL)
    for n, (sx, sy) in enumerate(SPITZEN):              # die Stacheln
        w = math.atan2(12 - sy, sx - IX)
        for q in (1, 2, 3):
            bild.setze(sx + dx - q * math.cos(w), sy + q * math.sin(w), STACHEL_H)
        bild.setze(sx + dx, sy, STACHEL_H)
    # Gesicht nach rechts
    froh = f >= STAUNT
    ky = 8 + (0 if froh else atmet)
    bild.rechteck(x0 + 8, ky, 5, 14 - ky, GESICHT)
    bild.rechteck(x0 + 13, ky + 2, 3, 3, GESICHT)
    bild.rechteck(x0 + 7, ky + 1, 1, 13 - ky, GESICHT)
    bild.rechteck(x0 + 16, ky + 2, 2, 2, NASE)
    bild.rechteck(x0 + 7, ky - 1, 3, 2, GESICHT_D)      # Ohr
    if zu(f, 44) or froh and f >= OBEN and (f // 12) % 3 == 0:
        bild.rechteck(x0 + 11, ky + 2, 2, 1, NASE)
    elif froh:
        bild.rechteck(x0 + 11, ky + 1, 2, 2, NASE)
        bild.setze(x0 + 11, ky + 1, (255, 255, 255))
    else:                                               # trauriger Blick
        bild.setze(x0 + 11, ky + 2, NASE)
        bild.setze(x0 + 12, ky + 2, NASE)
        bild.setze(x0 + 10, ky + 1, GESICHT_D)
        if f < 60 and (f // 6) % 4:
            bild.setze(x0 + 11, ky + 3 + (f // 6) % 4 - 1, (140, 210, 255))
    if froh:
        bild.rechteck(x0 + 12, ky + 4, 3, 1, (220, 60, 80))
    bild.rechteck(x0 - 6, 13, 3, 1, GESICHT_D)          # Füße
    bild.rechteck(x0 + 5, 13, 3, 1, GESICHT_D)
    return dx


def ankunft(n):
    """Wann der Funke n auf seinem Stachel landet."""
    return 26 + n * 8.4


def funken(bild, f, dx):
    for n, (sx, sy) in enumerate(SPITZEN):
        t = ankunft(n)
        c = BUNT[n % 5]
        if t - 12 <= f < t:                             # rieselt herab
            p = (f - t + 12) / 12
            bild.setze(sx + (6 - 12 * (n % 2)) * (1 - p), sy * p, c)
        elif t <= f < FLIEGT:                           # sitzt und glitzert
            gross = (f // 5 + n) % 3 == 0 or f >= VOLL and (f // 4 + n) % 2 == 0
            bild.setze(sx + dx, sy, (255, 255, 255) if gross else c)
            if f >= VOLL or gross:
                w = math.atan2(12 - sy, sx - IX)
                bild.setze(sx + dx + 1.4 * math.cos(w), sy - 1.4 * math.sin(w), c)
        elif f >= FLIEGT:                               # zurück an den Himmel
            zx, zy = STERNE[n]
            p = weich(f, FLIEGT + n % 4, OBEN + n % 4)
            x, y = sx + (zx - sx) * p, sy + (zy - sy) * p
            bild.setze(x, y, (255, 255, 255) if p >= 1 and (f // 6 + n) % 4 == 0 else c)
            if p < 1 or (f // 6 + n) % 4 == 0:
                for ddx, ddy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    bild.setze(x + ddx, y + ddy, c)


def extra(bild, f, leer):
    for t, x, y, c in KNALLE:
        bluete(bild, f, t, x, y, BUNT[c], HIMMEL, 5)
    dx = igel(bild, f)
    funken(bild, f, dx)


bilder = szene("kammer", [], [eff("ausruf", STAUNT, 16, 52, 3), eff("herz", OBEN + 6, 30, 53, 6)], ende=ENDE, hinten=hinten, extra=extra)
