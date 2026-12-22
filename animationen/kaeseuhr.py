"""Die große Uhr ist ein runder Käse mit zwölf Stücken, und bei jedem Glockenschlag frisst die Maus eines auf. Nach dem zwölften sitzt sie kugelrund mitten im leeren Rahmen und ist selbst die Uhr."""
import math

from szene import szene
from _buehne import weich
from _form import oval, strich
from _stell import zu
from _strahlen import strahlen

NAME = "kaeseuhr"
TITEL = "Die Käseuhr"
MODELL = "Opus 5.6"

NACHT, RAHMEN, RAHMEN_D, LEER = (14, 20, 80), (225, 110, 50), (150, 66, 36), (34, 26, 60)
KAESE, KAESE_D, LOCH = (255, 220, 80), (250, 170, 40), (214, 130, 20)
FELL, BAUCH, ROSA, AUGE = (190, 194, 216), (230, 232, 245), (255, 130, 165), (18, 14, 34)
CX, CY, R = 32, 7.5, 7.2
START, TAKT, ENDE = 22, 12, 250
FERTIG = START + 12 * TAKT + 4                          # 170


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)
        for x, y in ((3, 3), (17, 1), (47, 2), (60, 6)):
            b.setze(x, y, (150, 160, 225))
        b.rechteck(0, 14, 64, 1, (225, 234, 252))
        b.rechteck(0, 15, 64, 1, (128, 146, 208))


def gegessen(f):
    """Wie viele Stücke sind weg, und wie weit ist der jetzige Bissen?"""
    u = f - START
    if u < 0:
        return 0, 0
    return min(12, u // TAKT), (u % TAKT) / TAKT if u < 12 * TAKT else 0


def uhr(bild, f):
    n, p = gegessen(f)
    schlag = f >= START and n < 12 and p < 0.3
    for y in range(16):
        for x in range(CX - 10, CX + 11):
            dx, dy = x - CX, y - CY
            d = math.hypot(dx, dy)
            if d > R + 1.4:
                continue
            if d > R:
                bild.setze(x, y, (255, 190, 90) if schlag else RAHMEN if dy < 4 else RAHMEN_D)
                continue
            w = (math.atan2(dx, -dy) / (2 * math.pi)) % 1 * 12  # Stück 0 beginnt oben, dann im Uhrzeigersinn
            k = int(w) % 12
            weg = k < n or k == n and d > R * (1 - 1.15 * p)
            if weg:
                bild.setze(x, y, LEER)
            else:
                bild.setze(x, y, KAESE if k % 2 == 0 else KAESE_D)
                if (x, y) in ((29, 4), (36, 5), (28, 9), (33, 12), (37, 10)):
                    bild.setze(x, y, LOCH)


def maus(bild, x, y, r, f, links, kaut):
    """Maus als Ball mit Halbmesser r, Mitte bei (x, y)."""
    s = -1 if links else 1
    oval(bild, x, y, r, r * 0.9, FELL)
    x0, oben = round(x), round(y - r * 0.9)
    bild.rechteck(x0 - 2, oben - 1, 2, 2, ROSA)
    bild.rechteck(x0 + 1, oben - 1, 2, 2, ROSA)
    bild.setze(x0 + s * round(r * 0.5), round(y - r * 0.2), AUGE if not zu(f, 44) else BAUCH)
    bild.setze(x0 + s * round(r + 0.4), round(y - r * 0.2) + 1, ROSA)
    if kaut:
        bild.setze(x0 + s * round(r * 0.5), round(y + r * 0.4), (160, 60, 80))
    for k in range(3):
        bild.setze(x0 - s * (round(r) + 1 + k), round(y + r * 0.6) - k % 2, ROSA)


def maus_uhr(bild, f):
    """Die kugelrunde Maus von vorn füllt den Rahmen, ihr weißer Bauch ist das Zifferblatt."""
    u = f - FERTIG
    oval(bild, CX, CY + 0.7, 6.4, 6.2, FELL)
    for x in (CX - 5, CX + 3):                          # Ohren
        bild.rechteck(x, 0, 3, 3, ROSA)
        bild.setze(x + 1, 1, (255, 185, 205))
    lacht = u % 50 > 24
    for s in (-1, 1):
        if lacht:
            bild.rechteck(CX + 3 * s - (1 if s < 0 else 0), 5, 2, 1, AUGE)
        else:
            bild.rechteck(CX + 3 * s, 4, 1, 2, AUGE)
        bild.rechteck(CX + 4 * s - (1 if s < 0 else 0), 6, 2, 1, (240, 242, 252))
    bild.rechteck(CX, 5, 1, 1, ROSA)
    oval(bild, CX, 10.6, 4, 3.6, (252, 252, 255))
    for dx, dy in ((0, -3), (4, 0), (0, 3), (-4, 0)):
        bild.setze(CX + dx, 11 + dy, (255, 190, 60))
    # der große Zeiger läuft einmal ganz herum, beide enden auf zwölf
    w = -math.pi / 2 + 2 * math.pi * weich(u, 14, 54)
    strich(bild, [(CX, 11), (CX + 3 * math.cos(w), 11 + 3 * math.sin(w))], (225, 40, 80))
    bild.rechteck(CX, 9, 1, 3, (225, 40, 80))


def extra(bild, f, leer):
    n, p = gegessen(f)
    uhr(bild, f)
    if f < START:                                       # die Zeiger stehen kurz vor zwölf
        strich(bild, [(CX, 8), (CX - 1, 3)], (90, 40, 30))
        strich(bild, [(CX, 8), (CX - 2, 5)], (90, 40, 30))
        p = f / START
        x, y = (4 + 22 * p, 11 - (f // 3) % 2) if p < 0.6 else (17 + 16 * (p - 0.6) / 0.4, 11 - 8.4 * (p - 0.6) / 0.4 - 2 * math.sin(math.pi * (p - 0.6) / 0.4))
        maus(bild, x, max(3, y), 2.2, f, False, False)
    elif f < FERTIG:
        r = 2.2 + 0.18 * (n + p)
        w = (n + 0.5 + (1 if p > 0.75 else 0) * (p - 0.75) * 4) * math.pi / 6
        if n >= 12:
            w = 11.5 * math.pi / 6
        ab = 4.9 - 0.9 * n / 12
        zieh = weich(f, FERTIG - 8, FERTIG)
        links = math.sin(w) < 0 and n < 12
        maus(bild, CX + ab * math.sin(w) * (1 - zieh), CY - ab * math.cos(w) * (1 - zieh) + 0.4, r + 2 * zieh, f, not links if n < 12 else False, (f // 2) % 2 == 0)
        for k in range(3):                              # Krümel
            q = ((f + 4 * k) % 12) / 12
            bild.setze(CX + ab * math.sin(w) + (k - 1) * (2 + 3 * q), CY - ab * math.cos(w) + 2 + 4 * q * q, KAESE)
    else:
        maus_uhr(bild, f)
    if START <= f < FERTIG - 4 and n < 12:              # Glockenschlag: Bögen links und rechts
        if p < 0.6:
            q = 3 + round(6 * p)
            for s in (-1, 1):
                for k in range(-2, 3):
                    bild.setze(CX + s * (8 + q - abs(k) // 2), CY + k + 0.5, (255, 215, 90))
    for t, x, y, c, r in ((0, 10, 6, 0, 6), (8, 54, 6, 1, 6), (28, 13, 7, 2, 5), (36, 51, 7, 3, 5), (54, 10, 6, 1, 6), (60, 54, 6, 0, 6)):
        strahlen(bild, f, FERTIG + 2 + t, x, y, (((255, 215, 70), (255, 90, 130)), ((110, 230, 255), (255, 215, 70)), ((255, 130, 220), (255, 240, 200)), ((130, 240, 130), (255, 240, 200)))[c], r, NACHT, 26)


bilder = szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra)
