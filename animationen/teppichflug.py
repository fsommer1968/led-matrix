"""Die Maus klopft den alten Teppich aus, da muss der Teppich von dem Staub niesen, reißt sich von der Stange los und fliegt mit ihr mitten durch das Feuerwerk. Und als er wieder auf der Stange hängt, ist er voller bunter Funken."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _form import bunt, glanz
from _gestalten import maus
from _stell import bluete

NAME = "teppichflug"
TITEL = "Der Teppichflug"
MODELL = "Opus 5.6"

HIMMEL = (16, 22, 92)
ROT, ROT_D, GOLD, HOLZ = (215, 45, 75), (150, 25, 60), (255, 200, 70), (190, 120, 65)
X0, B, OBEN, HOCH = 26, 17, 3, 8                        # der Teppich auf der Stange
SCHLAEGE = (22, 34, 46)
KRAUS, HATSCHI, AB, FLUG, HEIM, HAENGT, ENDE = 54, 68, 72, 88, 176, 196, 246


def hoehe(f):
    """So weit ist der Boden nach unten gesunken."""
    return round(7 * (weich(f, AB, FLUG) - weich(f, HEIM - 6, HAENGT - 4)))


def hinten(bild, f, leer):
    h = hoehe(f)
    for b, tief in ((bild, h), (leer, 0)):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for x, y in ((5, 2), (19, 1), (50, 3), (60, 1)):
            b.setze(x, y, (180, 190, 240))
        b.rechteck(0, 14 + tief, 64, 1, (225, 232, 250))
        b.rechteck(0, 15 + tief, 64, 1, (120, 136, 192))
        for x in (X0 - 3, X0 + B + 2):                  # Teppichstange
            b.rechteck(x, 2 + tief * 2, 1, 12, HOLZ)
        b.rechteck(X0 - 4, 2 + tief * 2, B + 8, 1, HOLZ)
    if h >= 3:                                          # Dächer tief unten
        for x, w in ((2, 9), (17, 7), (44, 8), (56, 7)):
            y = 22 - h
            bild.rechteck(x, y, w, 1, (225, 232, 250))
            bild.rechteck(x + 1, y + 1, w - 2, 3, (90, 60, 120))
            bild.setze(x + w // 2, y + 1, (255, 210, 90))
    for t, x, y, c in ((FLUG - 4, 12, 4, (255, 90, 130)), (FLUG + 16, 50, 4, (255, 215, 70)), (FLUG + 34, 30, 3, (110, 230, 255)), (FLUG + 52, 10, 5, (140, 250, 130)), (FLUG + 68, 54, 5, (225, 130, 255))):
        bluete(bild, f, t, x, y, c, HIMMEL, 5)


def haengend(bild, f, funken):
    dx = 0
    for t in SCHLAEGE:                                  # schwingt nach jedem Schlag
        if t <= f < t + 9:
            dx = round(2 * math.sin((f - t) * 0.8) * (1 - (f - t) / 9))
    gesicht = f >= KRAUS and f < AB or f >= HAENGT
    baeumt = 1 if KRAUS <= f < HATSCHI and (f // 3) % 2 else 0
    for r in range(HOCH):
        x = X0 + round(dx * r / (HOCH - 1))
        y = OBEN + r - baeumt * (1 if r > 4 else 0)
        bild.rechteck(x, y, B, 1, ROT)
        for a in (0, B - 1):
            bild.setze(x + a, y, GOLD)
        if r in (1, HOCH - 2):
            bild.rechteck(x + 2, y, B - 4, 1, ROT_D)
    x, y = X0 + dx, OBEN + HOCH - baeumt
    for a in range(0, B, 2):                            # Fransen
        bild.setze(x + a, y, GOLD)
    m = X0 + B // 2 + round(dx * 0.6)
    if gesicht:
        zu = f < HATSCHI or f % 40 < 3 or f > HAENGT + 20 and (f // 12) % 2
        for s in (-3, 3):
            if zu:
                bild.rechteck(m + s - 1, OBEN + 3, 3, 1, (60, 10, 40))
            else:
                bild.rechteck(m + s - 1, OBEN + 2, 2, 2, (255, 255, 255))
                bild.setze(m + s, OBEN + 3, (30, 10, 40))
        if f < HATSCHI:
            bild.rechteck(m - 1, OBEN + 5, 3, 1, (60, 10, 40))
        elif f < AB:
            bild.rechteck(m - 1, OBEN + 4, 3, 3, (60, 10, 40))
        else:
            for a, b in ((-2, 4), (-1, 5), (0, 5), (1, 5), (2, 4)):
                bild.setze(m + a, OBEN + b, (60, 10, 40))
    else:                                               # Raute in der Mitte
        for a, b in ((0, 2), (-1, 3), (1, 3), (0, 3), (-2, 4), (2, 4), (0, 4), (-1, 4), (1, 4), (-1, 5), (1, 5), (0, 5)):
            bild.setze(m + a, OBEN + b, GOLD)
    if funken:
        for k, (a, b) in enumerate(((1, 0), (4, 1), (8, 0), (12, 1), (15, 0), (1, 3), (15, 4), (3, 6), (7, 7), (11, 7), (14, 6), (1, 7), (2, 4), (14, 2))):
            if (f // 10 + k) % 4:
                bild.setze(X0 + a, OBEN + b, ((110, 235, 255), (255, 240, 110), (140, 255, 130), (255, 255, 255), (255, 170, 230))[k % 5])
        for k in range(3):
            glanz(bild, f, (X0, X0 + B - 1, X0 + B)[k], (OBEN + 1, OBEN, OBEN + 7)[k])


def flugort(f):
    """Mitte des fliegenden Teppichs."""
    u = f - AB
    x = X0 + B // 2 + 17 * math.sin(u * 0.062) * weich(f, AB + 4, FLUG)
    y = 9 + 2.2 * math.sin(u * 0.11)
    if f > HEIM:
        p = weich(f, HEIM, HAENGT)
        x, y = x + (X0 + B // 2 - x) * p, y + (6 - y) * p
    if f < FLUG:
        p = weich(f, AB, FLUG)
        y = 7 + (y - 7) * p
    return x, y


def fliegend(bild, f):
    x, y = flugort(f)
    for k in range(B):                                  # wellig wie ein Rochen
        yy = round(y + 1.1 * math.sin(k * 0.55 - f * 0.35))
        c = GOLD if k in (0, B - 1) else ROT
        px = round(x) - B // 2 + k
        bild.rechteck(px, yy, 1, 2, c)
        bild.setze(px, yy + 1, GOLD if k in (0, B - 1) else ROT_D)
        if f > FLUG + 20 and (k * 5 + f // 6) % 7 == 0:
            bild.setze(px, yy, bunt(k))
    for s in (-1, 1):
        yy = round(y + 1.1 * math.sin((0 if s < 0 else B - 1) * 0.55 - f * 0.35))
        bild.setze(round(x) + s * (B // 2 + 1), yy + (f // 4) % 2, GOLD)
    return x, y


def extra(bild, f, leer):
    am_seil = f < AB or f >= HAENGT
    if am_seil:
        haengend(bild, f, f >= HAENGT)
    mx, my = 17, 13
    if f < 14:
        mx = -4 + 21 * weich(f, 0, 14)
        my -= (f // 3) % 2
    if am_seil and f < KRAUS + 4:                       # der Teppichklopfer
        w = 0
        for t in SCHLAEGE:
            if t - 7 <= f < t:
                w = -1 + 2 * max(0, (f - t + 2)) / 2
            elif t <= f < t + 4:
                w = 1
        kx, ky = (mx + 7, 6) if w > 0.4 else (mx + 1, 4) if w < -0.4 else (mx + 4, 5)
        bild.linie(round(mx) + 3, my - 2, round(kx), ky + 1, HOLZ)
        bild.rechteck(round(kx) - 1, ky - 2, 3, 3, (235, 180, 100))
        bild.setze(round(kx), ky - 1, HIMMEL)
    for t in SCHLAEGE + (HATSCHI,):                     # Staubwolken
        u = f - t
        if 0 <= u < 16:
            for k in range(7):
                a = X0 + (2 * k + 1 if t != HATSCHI else B // 2) + (0 if t != HATSCHI else (k - 3) * u * 0.8)
                yy = 4 + (k * 3) % 7 - u * 0.25
                if (u + k) % 3 or t == HATSCHI:
                    bild.rechteck(round(a), round(yy), 2 if u < 9 else 1, 2 if u < 9 else 1, (205, 190, 170) if u < 9 else (140, 130, 140))
    if not am_seil:
        x, y = fliegend(bild, f)
        p = min(1, (f - AB) / 10)
        mx = 17 + (x - 17) * p
        my = 13 + (y - 1 - 13) * p - 8 * p * (1 - p)
        if f > FLUG and (f // 10) % 3 == 0:
            my -= 1
    elif f >= HAENGT:
        p = min(1, (f - HAENGT) / 8)
        mx = 34 - 18 * p
        my = 5 + 8 * p - 14 * p * (1 - p) if p < 1 else 13 - huepft(f, 2)
    maus(bild, mx, max(4, my), f, f >= HAENGT and f < HAENGT + 8)


bilder = szene("kammer", [], [eff("ausruf", HATSCHI - 2, 10, 14, 2), eff("herz", HAENGT + 14, 26, 12, 4)], ende=ENDE, hinten=hinten, extra=extra)
