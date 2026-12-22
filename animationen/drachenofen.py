"""Zwei durchgefrorene Kinder kommen bibbernd in die Stube. Da legt sich der kleine Drache auf den Boden, sie hängen ihre nassen Handschuhe an seine Zacken und lehnen sich an seinen warmen, glühenden Bauch."""
import math

from szene import eff, schnarchen, szene
from _buehne import scheibe, weich

NAME = "drachenofen"
TITEL = "Der Drachenofen"
MODELL = "Opus 5.6"

WAND, BODEN, KANTE = (44, 34, 96), (190, 120, 65), (225, 160, 95)
FLUEGEL, GRUEN, GRUEN_D, ZACKE, AUGE = (255, 140, 60), (60, 200, 90), (30, 140, 70), (255, 215, 50), (10, 20, 30)
GLUT = [(255, 130, 30), (255, 160, 45), (255, 190, 70)]
HAUT, KALT, ROSIG = (255, 205, 165), (150, 195, 255), (255, 110, 110)
KINDER = [((235, 25, 45), (40, 120, 255), (235, 25, 45)), ((255, 90, 170), (255, 90, 170), (170, 80, 230))]
CX, BODENY = 44, 14
LEGT, LIEGT, GEHT, DORT, WIRFT, SITZT, ROT, ENDE = 50, 62, 66, 92, 95, 120, 140, 214
PLATZ = (49, 37)
START = (12, 4)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, BODENY, WAND)
        b.rechteck(0, BODENY, 64, 1, KANTE)
        b.rechteck(0, BODENY + 1, 64, 1, BODEN)


def drache(bild, f):
    kommt = round(44 * (1 - weich(f, 16, 44)))
    steht = 2 - round(2 * weich(f, LEGT, LIEGT))
    cx = CX + kommt
    y = 9 - steht
    # Schwanz
    for k in range(10):
        bild.rechteck(cx + 9 + k, y + 4 - (k // 3) + (0 if k < 7 else -1), 1, max(1, 4 - k // 3), GRUEN)
    bild.rechteck(cx + 17, y - 1, 3, 2, ZACKE)
    if steht:                                           # Beine
        for k, bx in enumerate((cx - 8, cx + 5)):
            bild.rechteck(bx + (1 if kommt and (f // 5 + k) % 2 else 0), 13 - steht, 4, 1 + steht, GRUEN_D)
    bild.figur(cx + 8, y - 8, ["....oo", "..oooo", "oooooo", "oo.oo."], {"o": FLUEGEL})
    # Zacken auf dem Rücken
    for zx in (cx - 7, cx - 1, cx + 5):
        bild.rechteck(zx, y - 7, 1, 1, ZACKE)
        bild.rechteck(zx - 1, y - 6, 3, 2, ZACKE)
    # Leib und glühender Bauch
    for dy in range(-5, 5):
        h = round(12 * math.sqrt(max(0, 1 - (dy / 5.6) ** 2)))
        bild.rechteck(cx - h, y + dy, 2 * h + 1, 1, GRUEN)
    if f >= LIEGT:
        g = GLUT[(0, 1, 2, 1)[(f // 16) % 4]]
    else:
        g = (225, 215, 120)
    for dy in range(-2, 5):
        h = round(9 * math.sqrt(max(0, 1 - ((dy - 2) / 4.6) ** 2)))
        bild.rechteck(cx - h, y + dy, 2 * h + 1, 1, g)
    # Kopf
    kx, ky = cx - 16, y - 2 + round(2 * weich(f, LEGT, LIEGT))
    scheibe(bild, kx + 3, ky, 4, GRUEN)
    bild.rechteck(kx - 5, ky, 7, 4, GRUEN)
    bild.rechteck(kx - 6, ky + 1, 1, 3, GRUEN)
    bild.setze(kx - 5, ky + 1, GRUEN_D)
    bild.rechteck(kx + 5, ky - 6, 1, 2, ZACKE)
    bild.rechteck(kx + 2, ky - 6, 1, 2, ZACKE)
    bild.rechteck(kx - 4, ky + 3, 5, 1, GRUEN_D)
    if f >= ROT or f % 70 in (40, 41, 42):
        bild.rechteck(kx, ky - 1, 3, 1, AUGE)
    else:
        bild.rechteck(kx, ky - 2, 3, 2, (255, 255, 255))
        bild.rechteck(kx, ky - 2, 1, 2, AUGE)
    if f >= ROT:
        bild.rechteck(kx + 2, ky + 1, 2, 1, (255, 130, 120))


def kind(bild, f, n):
    muetze, jacke, handschuh = KINDER[n]
    laeuft = f < 26 or GEHT <= f < DORT
    x = -12 + (START[n] + 12) * weich(f, 2, 26) + (PLATZ[n] - START[n]) * weich(f, GEHT, DORT)
    warm = f >= SITZT + 12 + 6 * n
    friert = f < LIEGT + 4 and not laeuft
    x = round(x) + ((f // 2 + n) % 2 if friert else 0)
    sitzt = f >= SITZT - 6
    y = 7 if sitzt else 5
    if laeuft and (f // 5 + n) % 2:
        y -= 1
    haut = HAUT if warm else KALT if f < DORT else (215, 205, 215)
    bild.rechteck(x + 2, y - 2, 2, 1, (255, 255, 255))   # Bommel
    bild.rechteck(x + 1, y - 1, 4, 1, muetze)
    bild.rechteck(x, y, 6, 1, (255, 255, 255))
    bild.rechteck(x, y + 1, 6, 3, haut)
    if f >= ROT + 10 + 8 * n:
        for ax in (x + 1, x + 4):
            bild.setze(ax, y + 2, (120, 40, 40))
        bild.setze(x, y + 3, ROSIG)
        bild.setze(x + 5, y + 3, ROSIG)
        bild.rechteck(x + 2, y + 3, 2, 1, (190, 40, 60))
    else:
        for ax in (x + 1, x + 4):
            bild.rechteck(ax, y + 1, 1, 2, AUGE)
        if friert:                                      # klappernde Zähne
            bild.rechteck(x + 2, y + 3, 2, 1, (255, 255, 255) if (f // 2) % 2 else (70, 70, 140))
    bild.rechteck(x, y + 4, 6, 3, jacke)
    wirft = f >= WIRFT + 10 * n
    hand = HAUT if warm else haut
    if sitzt:
        bild.rechteck(x, y + 6, 6, 1, (70, 60, 130))
        bild.rechteck(x - 1, y + 5, 1, 2, jacke)
        bild.rechteck(x + 6, y + 5, 1, 2, jacke)
    else:
        bild.rechteck(x + 1, y + 7, 1, 2, (70, 60, 130))
        bild.rechteck(x + 4, y + 7, 1, 2, (70, 60, 130))
        for hx in (x - 1, x + 6):
            bild.rechteck(hx, y + 5, 1, 2, hand if wirft else handschuh)


def handschuhe(bild, f):
    """Je Kind ein Paar Handschuhe; es fliegt auf die Zacken und trocknet dort."""
    ziele = (CX + 5, CX - 7)
    for n in range(2):
        t = WIRFT + 10 * n
        if f < t:
            continue
        farbe = KINDER[n][2]
        zx = ziele[n]
        p = min(1, (f - t) / 14)
        x = round(PLATZ[n] + 2 + (zx - 1 - PLATZ[n] - 2) * p)
        y = round(9 + (3 - 9) * p - 6 * p * (1 - p))
        bild.rechteck(x, y, 3, 3, farbe)
        bild.setze(x + 3, y + 1, farbe)
        bild.rechteck(x, y, 3, 1, (255, 255, 255))
        if p >= 1 and f < SITZT + 30 and (f // 5 + n) % 4 == 0:
            bild.setze(x + 1, y + 4, (150, 210, 255))


def extra(bild, f, leer):
    drache(bild, f)
    handschuhe(bild, f)
    for n in (1, 0):
        kind(bild, f, n)
    if f >= ROT + 24:
        schnarchen(bild, f, 18, 7, (170, 180, 255))


bilder = szene("kammer", [], [eff("frage", 28, 20, 23, 0), eff("herz", ROT + 8, 26, 10, 5)], ende=ENDE, hinten=hinten, extra=extra)
