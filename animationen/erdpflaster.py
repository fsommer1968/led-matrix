"""Der kleine grüne Außerirdische sieht aus der Ferne, wie es auf der Erde überall blitzt und knallt, und glaubt, ihr tut etwas weh, er fliegt schnell hin und klebt ihr ein Pflaster auf, dann noch eines und noch eines. Da muss die Erde lachen und setzt ihm ein Partyhütchen auf, und er feiert mit."""
import math

from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import huepft, scheibe, weich
from _raffen import gerafft
from _strahlen import strahlen

NAME = "erdpflaster"
TITEL = "Ein Pflaster für die Erde"
MODELL = "Opus 5.6"

ALL = (12, 12, 58)
MEER, LAND, PFLASTER, PFLASTER_D = (50, 120, 240), (70, 200, 100), (255, 190, 150), (255, 240, 225)
EX, EY, R = 47, 8, 6.4                                  # die Erde
BUNT = ((255, 90, 120), (255, 205, 60), (120, 235, 140), (225, 120, 255), (255, 150, 60))
FRAGT, LOS, DA, ENDE = 22, 48, 80, 254
KLEBT = (88, 108, 128)
ORTE = ((-3, -5), (-6, 3), (4, -4))                     # wohin die drei Pflaster kommen (zur Mitte der Erde)
LACHT, HUT, FEST = 142, 160, 184


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, ALL)
        for x, y in ((4, 13), (18, 14), (29, 2), (61, 13), (62, 3)):
            b.setze(x, y, (170, 176, 230))
    # rund um die Erde knallt das Silvesterfeuerwerk
    for n in range(24):
        t = 2 + 11 * n
        w = (n * 2.4) % 6.28
        if math.cos(w) < -0.6 and LOS < f:              # dort steht das Ufo
            w += 1.9
        strahlen(bild, f, t, EX + 9 * math.cos(w), EY + 7 * math.sin(w), ((255, 250, 210), BUNT[n % 5]), 3, ALL, 18)


def erde(b, f, lacht, hut=False):
    d = (f // 3) % 2 if LACHT <= f < LACHT + 18 else 0
    y0 = EY - d
    scheibe(b, EX, y0, R, MEER)
    for x, y, br in ((-4, -4, 5), (-5, -3, 5), (-5, -2, 3), (2, -3, 3), (3, -2, 3), (3, 3, 3), (2, 4, 3), (-4, 3, 3), (-3, 4, 2)):
        b.rechteck(EX + x, y0 + y, br, 1, LAND)
    k = (14, 12, 40)
    if lacht:
        for s in (-1, 1):                               # zugekniffene Lachaugen
            b.setze(EX + 2 * s - 1, y0, k)
            b.setze(EX + 2 * s, y0 - 1, k)
            b.setze(EX + 2 * s + 1, y0, k)
        b.rechteck(EX - 2, y0 + 2, 5, 1, k)
        b.rechteck(EX - 1, y0 + 3, 3, 1, (255, 100, 120))
    else:
        zu = f % 50 in (8, 9, 10)
        for s in (-1, 1):
            b.rechteck(EX + 2 * s, y0 - (0 if zu else 1), 1, 1 if zu else 2, k)
        b.rechteck(EX - 1, y0 + 3, 3, 1, k)


def pflaster(b, x, y):
    b.rechteck(x - 2, y - 1, 5, 3, PFLASTER)
    b.rechteck(x - 1, y - 1, 3, 3, PFLASTER_D)
    b.setze(x, y, PFLASTER)


def ufo(b, x, y, f, froh=False, hut=False):
    """Untertasse mit grünem Gast, 13 breit und 9 hoch; Mitte bei x, Unterseite auf Zeile y."""
    x, y = round(x), round(y)
    g, k = (110, 240, 120), (10, 30, 30)
    b.rechteck(x - 2, y - 6, 5, 4, g)
    if not hut:
        b.setze(x - 2, y - 8, g)
        b.setze(x + 2, y - 8, g)
        b.setze(x - 1, y - 7, g)
        b.setze(x + 1, y - 7, g)
    if froh and (f // 9) % 2:
        b.rechteck(x - 1, y - 5, 1, 1, k)
        b.rechteck(x + 1, y - 5, 1, 1, k)
    else:
        b.rechteck(x - 1, y - 6, 1, 2, k)
        b.rechteck(x + 1, y - 6, 1, 2, k)
    if froh:
        b.rechteck(x - 1, y - 3, 3, 1, (255, 100, 120))
    b.rechteck(x - 4, y - 2, 9, 1, (225, 230, 255))
    b.rechteck(x - 6, y - 1, 13, 1, (160, 168, 215))
    b.rechteck(x - 3, y, 7, 1, (112, 118, 170))
    for n in range(4):
        b.setze(x - 5 + 3 * n + (n > 1), y - 1, ((255, 80, 90), (255, 220, 70), (90, 230, 120), (255, 120, 220))[(n + f // 6) % 4])
    if hut:
        b.rechteck(x - 1, y - 7, 3, 1, (255, 90, 160))
        b.rechteck(x - 1, y - 8, 3, 1, (255, 220, 70))
        b.rechteck(x, y - 9, 1, 1, (255, 90, 160))


def extra(bild, f, leer):
    lacht = f >= LACHT
    erde(bild, f, lacht)
    d = (f // 3) % 2 if LACHT <= f < LACHT + 18 else 0
    for t, (dx, dy) in zip(KLEBT, ORTE):
        if f >= t:
            pflaster(bild, EX + dx, EY + dy - d)
    # das Ufo
    x, y = 10, 10 + math.sin(f * 0.13)
    if f >= LOS:
        x = 10 + 17 * weich(f, LOS, DA)
        y = 10 + (math.sin(f * 0.13) if f < DA or f > FEST else 0)
    for t in KLEBT:                                     # beim Kleben ruckt es kurz vor
        x += 3 * math.sin(max(0, min(1, (f - t + 6) / 10)) * math.pi)
    froh = f >= FEST
    if froh:
        y -= huepft(f, 1, 9)
    ufo(bild, x, max(9, y), f, froh=froh, hut=f >= HUT + 12)
    if f < LOS:                                         # er schaut durchs Fernrohr
        fx, fy = round(x) + 2, round(max(9, y)) - 5
        bild.rechteck(fx, fy, 4, 1, (255, 200, 80))
        bild.rechteck(fx + 4, fy - 1, 2, 3, (255, 200, 80))
    elif DA - 6 <= f < KLEBT[-1]:                       # das nächste Pflaster hält er schon bereit
        n = sum(f >= t for t in KLEBT)
        pflaster(bild, round(x) + 8 if f < KLEBT[n] - 4 else round(x) + 9, round(y) - 4)
    if HUT <= f < HUT + 12:                             # ein Hütchen fliegt herüber
        p = (f - HUT) / 12
        hx, hy = round(EX - 6 - (EX - 6 - x) * p), round(4 - 4 * p * (1 - p) * 2 - 2 * p)
        bild.rechteck(hx - 1, hy + 1, 3, 1, (255, 90, 160))
        bild.rechteck(hx, hy, 1, 1, (255, 220, 70))
    if FRAGT <= f < LOS - 8:
        frage(bild, 21, 0)
    if LOS - 8 <= f < LOS + 14:
        ausruf(bild, round(x) + 8, 0)
    if froh:
        herz(bild, 12, 3 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 214)
