"""Der Maus gefällt Mitternacht so gut, dass sie auf der kleinen Erdkugel immer weiterrennt, und überall, wo sie ankommt, ist gerade wieder Mitternacht, und es platzt ein Feuerwerk nach dem anderen. Sie rennt immer schneller, bis die Erde ganz schwindlig wird, die Augen aufschlägt und niest, und die Maus landet auf dem Mond."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import huepft, scheibe
from _figurinen import bogen
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen

NAME = "mitternachtslauf"
TITEL = "Immer wieder Mitternacht"
MODELL = "Opus 5.6"

ALL = (14, 20, 84)
MEER, LAND, EIS, MOND, KRATER = (50, 120, 240), (80, 200, 90), (240, 250, 255), (250, 235, 170), (214, 190, 120)
CX, CY, R = 30, 17, 11                                  # die Erdkugel; oben auf Zeile 6 steht die Maus
MX, MY = 57, 5                                          # der Mond
RENNT, SCHNELL, SCHWINDLIG, KITZELT, NIEST, LANDET, ENDE = 14, 80, 124, 150, 168, 188, 254
# Land: (Länge in Grad, Breite von oben 0 bis 1, halbe Breite in Grad)
ERDTEILE = ((10, 0.25, 34), (60, 0.55, 40), (140, 0.3, 26), (190, 0.6, 36), (250, 0.35, 40), (310, 0.6, 26))


def dreh(f):
    """Wie weit sich die Erde unter der Maus gedreht hat, in Grad."""
    g = 2.2 * max(0, min(f, SCHNELL) - RENNT)
    g += 5.0 * max(0, min(f, SCHWINDLIG) - SCHNELL)
    u = max(0, min(f, SCHWINDLIG + 16) - SCHWINDLIG)
    return round((g + 5.0 * (u - u * u / 32)) / 3) * 3


FARBENF = ((255, 90, 130), (255, 220, 80), (110, 230, 160), (130, 200, 255), (255, 140, 230), (255, 160, 70))
RAKETEN = ((26, 14, 6, 4), (46, 46, 5, 4), (64, 12, 5, 4), (82, 47, 7, 4), (94, 13, 7, 4), (106, 45, 4, 4), (118, 12, 5, 4),
           (LANDET + 8, 14, 5, 4), (LANDET + 24, 42, 5, 4), (LANDET + 40, 12, 7, 4))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, ALL)
        for x, y in ((4, 2), (21, 3), (5, 12), (38, 1), (60, 13)):
            b.setze(x, y, (170, 180, 235))
    for n, (t, x, y, r) in enumerate(RAKETEN):
        strahlen(bild, f, t, x, y, ((255, 250, 210), FARBENF[n % 6]), r, ALL, 28)


def erde(b, f, dy=0, schmal=0):
    d = dreh(f)
    for y in range(CY - R + dy, 16):
        v = y - CY - dy
        halb = math.sqrt(max(0, (R + 0.3) ** 2 - v * v))
        tief = (v + R) / R
        for x in range(math.ceil(CX - halb), math.floor(CX + halb) + 1):
            lon = math.degrees(math.asin(max(-1, min(1, (x - CX) / (halb + 0.01))))) + d
            c = MEER
            for la, br, w in ERDTEILE:
                diff = (lon - la + 180) % 360 - 180
                if (diff / w) ** 2 + ((tief - br) / 0.24) ** 2 < 1:
                    c = LAND
            b.setze(x, y, c)
    # kleine Häuser am Rand, die unter der Maus durchlaufen
    for k in range(6):
        w = math.radians((60 * k - d + 180) % 360 - 180)
        if abs(w) < 1.35:
            hx, hy = CX + (R + 1.2) * math.sin(w), CY + dy - (R + 1.2) * math.cos(w)
            if abs(w) > 0.42 or f >= SCHWINDLIG + 20 and False:
                b.rechteck(round(hx) - 1, round(hy), 3, 1, (255, 215, 110))
                b.rechteck(round(hx) - 1, round(hy) - 1, 3, 1, (240, 70, 80))
                b.setze(round(hx), round(hy) - 2, (240, 70, 80))


def gesicht(b, f, dy=0):
    y = CY - 5 + dy
    k, w = (20, 16, 60), (255, 255, 255)
    if f < KITZELT - 6:                                 # Schwindelaugen
        for s in (-4, 3):
            u = (f // 3) % 4
            b.rechteck(CX + s - 1, y - 1, 3, 3, w)
            dx, dyy = ((-1, -1), (1, -1), (1, 1), (-1, 1))[u]
            b.setze(CX + s, y, k)
            b.setze(CX + s + dx, y + dyy, k)
        b.rechteck(CX - 2, y + 3, 2, 1, k)
        b.rechteck(CX, y + 2, 2, 1, k)
    elif f < NIEST:                                     # ha … ha …
        for s in (-4, 3):
            b.rechteck(CX + s - 1, y, 3, 1, k)
        g = 1 + (f - KITZELT + 6) // 9
        b.rechteck(CX - 1, y + 2, 3, max(1, min(2, g)), (150, 20, 50))
    elif f < NIEST + 8:                                 # … tschi!
        for s in (-4, 3):
            b.setze(CX + s - 1, y - 1, k)
            b.setze(CX + s, y, k)
            b.setze(CX + s + 1, y - 1, k)
        b.rechteck(CX - 2, y + 1, 5, 3, (150, 20, 50))
    else:
        for s in (-4, 3):
            if zu(f, 44, 8) or (f // 12) % 3 == 0:
                b.rechteck(CX + s - 1, y, 3, 1, k)
            else:
                b.rechteck(CX + s - 1, y - 1, 3, 3, w)
                b.rechteck(CX + s + 1, y - 1, 1, 2, k)
        b.setze(CX - 2, y + 2, k)
        b.setze(CX + 2, y + 2, k)
        b.rechteck(CX - 1, y + 3, 3, 1, k)


def extra(bild, f, leer):
    # der Mond
    scheibe(bild, MX, MY + 3, 4, MOND)
    bild.rechteck(MX - 2, MY + 3, 2, 1, KRATER)
    bild.rechteck(MX + 1, MY + 5, 2, 1, KRATER)
    # die Erde
    dy = 0
    if KITZELT <= f < NIEST:
        dy = 1 if (f // 9) % 2 else 0
    elif NIEST <= f < NIEST + 5:
        dy = -1
    erde(bild, f, dy)
    if f >= SCHWINDLIG + 10:
        gesicht(bild, f, dy)
    # die Maus
    if f < NIEST:
        rennt = RENNT <= f < SCHWINDLIG + 12
        hop = (f // 3) % 2 if rennt else (huepft(f, 2, 7) if f < RENNT else 0)
        maus(bild, CX, CY - R - 1 + dy - hop, f)
        if rennt and f > SCHNELL:                       # Tempo
            for k in range(3):
                bild.rechteck(CX - 7 - (f * 2 + 3 * k) % 6, 1 + 2 * k, 3, 1, (150, 170, 240))
        if SCHWINDLIG + 14 <= f < SCHWINDLIG + 26:
            ausruf(bild, CX + 7, 0)
    elif f < LANDET:
        p = (f - NIEST) / (LANDET - NIEST)
        x, y = bogen(p, CX, 5, MX, MY - 1, 1.5)
        maus(bild, x, max(4, y), f)
        for k in range(6):
            u = f - NIEST
            if u < 9:
                w = -math.pi / 2 + (k - 2.5) * 0.35
                bild.setze(CX + (4 + u) * math.cos(w), 9 + (4 + u) * math.sin(w), (220, 240, 255))
    else:
        maus(bild, MX, MY - 1, f, links=True)
        herzen(bild, f, LANDET + 8, ((48, 3),), farbe=(255, 80, 140))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
