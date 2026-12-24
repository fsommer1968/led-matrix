"""Die Maus spaziert über einen langen orangefarbenen Steg hoch über dem Schnee, der wird immer schmaler, und vorn ist er einfach zu Ende. Da geht der Blick zurück, und der Steg ist die Möhre im Gesicht eines riesigen Schneemanns, es kitzelt ihn, er muss niesen, und sie fliegt in hohem Bogen in den weichen Schnee."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import weich
from _figurinen import bogen
from _gestalten import huepft, maus
from _raffen import gerafft
from _setzkasten import herzchen

NAME = "moehrensteg"
TITEL = "Der orange Steg"
MODELL = "Opus 5.6"

HIMMEL, BODEN, WEISS, GRAU = (44, 104, 204), (150, 172, 236), (252, 252, 255), (206, 216, 248)
ORANGE, ORANGE_D, KOHLE, ROT, HUT, BAND = (255, 130, 30), (214, 88, 20), (30, 22, 60), (240, 44, 62), (112, 70, 206), (255, 200, 70)
KX, KY, KR = 17, 9.5, 7.4                               # der große Kopf
NX, SPITZE = 18, 41                                     # die Möhre: Ansatz und Spitze
SCHAUT, ZOOM, FERN, KITZELT, HATSCHI, LANDET, ENDE = 74, 100, 136, 142, 178, 196, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)


def oben(x):
    """Oberkante der Möhre an der Stelle x."""
    return 7.6 + (x - NX) * 0.075


def farbe(x, y, laune):
    """Farbe der Bühne am (krummen) Ort (x, y): so bleibt aus der Nähe alles glatt; laune: schaut, kitzelt, niest, froh."""
    if NX <= x <= SPITZE + 0.4:
        o, u = oben(x), 11.6 - (x - NX) * 0.09
        if o - 0.5 <= y <= u:
            return ORANGE_D if (x - NX) % 5 > 4 and y < o + 1.6 else ORANGE
    if y <= 2.5 and abs(x - KX) <= 5.4 or 2.5 < y <= 3.5 and abs(x - KX) <= 9.4:       # Hut mit Krempe
        return BAND if 1.5 < y <= 2.5 else HUT
    for ax in (KX - 4, KX + 4):                         # Augen
        if laune in ("niest", "froh"):
            if abs(y - 5 - abs(x - ax)) <= 0.5 and abs(x - ax) <= 1.2:
                return KOHLE
        elif laune == "kitzelt":
            if abs(y - 6) <= 0.5 and abs(x - ax) <= 1.6:
                return KOHLE
        elif abs(x - ax - 0.5) <= 0.95 and 4.6 <= y <= 6.4:
            return KOHLE
    if laune == "niest":
        if math.hypot(x - KX, y - 13) <= 1.7:
            return (150, 30, 70)
    elif abs(x - KX) <= 3.4 and abs(y - 13 + (1 if abs(x - KX) > 2.5 else 0)) <= 0.5:
        return (190, 40, 70)                            # ein breites Lächeln
    if 15 >= y >= 14.4 and abs(x - KX) <= 8.4:
        return ROT
    if math.hypot(x - KX, y - KY) <= KR and y < 14.6:
        return GRAU if math.hypot(x - KX + 1.2, y - KY + 1.2) > KR - 0.2 else WEISS
    if y >= 13.5:
        return BODEN if y >= 14.5 else WEISS
    return HIMMEL


def extra(bild, f, leer):
    q = weich(f, ZOOM, FERN)
    s = 4 - 3 * q
    laune = "schaut" if f < KITZELT else "kitzelt" if f < HATSCHI else "niest" if f < HATSCHI + 16 else "froh"
    x = 32.6 + (SPITZE - 34.2) * min(1, f / SCHAUT)
    y = oben(x) - 0.5
    ruck = 0
    if KITZELT <= f < HATSCHI:                          # es kitzelt ihn immer mehr
        ruck = 1 if (f // 3) % 2 and f > KITZELT + 12 else 0
    elif HATSCHI <= f < HATSCHI + 6:
        ruck = 2
    mx, my = x + 0.5 + (31.5 - x - 0.5) * q, y - 0.2 + (7.5 - y + 0.2) * q
    mx, my = round(mx * 8) / 8, round(my * 8) / 8
    for py in range(16):
        for px in range(64):
            bild.px[py][px] = farbe(mx + (px - 31.5) / s - ruck, my + (py - 7.5) / s, laune)
    if s > 2:                                           # nah: sie spaziert, an der Spitze ist Schluss
        sx, sy = 31.5 + (x - mx) * s, 7.5 + (y - my) * s
        maus(bild, round(sx), round(sy), f, schal=(80, 220, 120), links=SCHAUT + 6 <= f and (f // 11) % 2 == 0)
        if SCHAUT + 2 <= f < ZOOM + 4:
            frage(bild, round(sx) + 5, 1)
    else:                                               # von weitem
        sx, sy = 31.5 + (x - mx) * s + ruck, 7.5 + (y - my) * s
        if f >= HATSCHI:
            sx, sy = bogen((f - HATSCHI) / (LANDET - HATSCHI), sx, sy, 56, 13, 4)
            sy = max(3, sy)
        if f >= LANDET + 12:
            sy -= huepft(f, 1, 9)
        maus(bild, round(sx), round(sy), f, schal=(80, 220, 120), links=f >= LANDET, zu_=f >= LANDET + 18 and (f // 10) % 2 == 0)
    if HATSCHI <= f < HATSCHI + 12:                     # Schneestaub vom Niesen
        u = f - HATSCHI
        for k in range(9):
            w = -0.5 + k * 0.13
            q2 = (4 + u * (1.6 + 0.2 * (k % 3)))
            bild.setze(KX + 9 + q2 * math.cos(w), 12 + q2 * math.sin(w), (255, 255, 255))
    if LANDET <= f < LANDET + 10:
        for k in range(6):
            u = f - LANDET
            bild.setze(56 + (3 + u * 0.5 + k // 2) * (1 if k % 2 else -1), 13 - u * (9 - u) / (5 + k), (255, 255, 255))
    if f >= LANDET + 18:
        herzchen(bild, 55, 1 + (f // 10) % 2, (255, 80, 130))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 175)
