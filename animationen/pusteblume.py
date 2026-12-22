"""Im Schnee wächst eine riesige Pusteblume, das Kind holt tief Luft und bläst. Die Schirmchen steigen in den Nachthimmel und platzen eines nach dem anderen als kleine bunte Feuerwerke, und das allerletzte landet dem Kind auf der Nase."""
import math

from szene import blume, eff, szene
from _buehne import draussen, weich

NAME = "pusteblume"
TITEL = "Die Silvester-Pusteblume"
MODELL = "Opus 5.6"

HIMMEL = (8, 14, 64)
STIEL, BLATT, KERN, FLAUM, DUFT, SAMEN = (40, 170, 70), (0, 120, 50), (190, 130, 50), (240, 245, 255), (150, 172, 232), (190, 200, 235)
KF = {"y": (255, 200, 0), "w": (255, 255, 255), "h": (130, 66, 20), "s": (240, 194, 160), "k": (16, 10, 20), "n": (255, 130, 110), "m": (190, 30, 50), "j": (225, 30, 60), "d": (150, 16, 40), "b": (90, 44, 20)}
# das Kind im Profil, Blick nach rechts
MUETZE = ["...w....", "..yyy...", ".yyyyy..", ".wwwwww."]
KOPF = {"da": [".hhsss..", ".hsskss.", ".hsssss.", "..ssms.."], "luft": [".hhsss..", ".hskkss.", "hnnssss.", ".nnsm..."], "pustet": [".hhsss..", ".hskkss.", ".hssssss", "..ssssmm"], "froh": [".hhsss..", ".hskkss.", ".hnssss.", "..smmm.."]}
LEIB = [".jjjjj..", ".jjjjjj.", ".jjjjj..", ".ddddd..", "..b.b..."]
BX, BY, R = 27, 5, 5                                    # Mitte der Kugel
FARBEN = ((255, 60, 80), (255, 210, 0), (80, 200, 255), (100, 240, 120), (255, 90, 220), (255, 140, 40))
WAECHST, LUFT1, PUST1, LUFT2, PUST2, LETZTES, NASE, ENDE = 6, 34, 46, 92, 104, 172, 206, 248
# die Schirmchen: Winkel an der Kugel, wann es losfliegt, wohin es steigt
FLUG = tuple((w, PUST1 + 2 + 3 * k, x, y) for k, (w, x, y) in enumerate(((10, 44, 3), (40, 57, 4), (-20, 50, 8), (70, 38, 3), (-50, 60, 9)))) + \
       tuple((w, PUST2 + 2 + 3 * k, x, y) for k, (w, x, y) in enumerate(((100, 42, 4), (-80, 54, 3), (130, 48, 9), (-110, 59, 6), (160, 39, 8), (-140, 51, 5), (-170, 45, 7))))


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for k, (_w, t, x, y) in enumerate(FLUG):
        blume(bild, f, t + 38, x, y, FARBEN[k % 6], 4)


def schirmchen(bild, x, y, f, gross=True):
    """Ein Samen hängt an seinem weißen Schirm."""
    x, y = round(x), round(y)
    bild.setze(x, y - 1, FLAUM)                         # wie ein kleiner Federball
    bild.rechteck(x - 1, y, 3, 1, FLAUM)
    if gross:
        for s in (-1, 1):
            bild.setze(x + 2 * s, y - 1, FLAUM)
    bild.setze(x, y + 1, SAMEN)
    bild.setze(x, y + 2, SAMEN)


def pusteblume(bild, f):
    p = weich(f, WAECHST, WAECHST + 22)
    neigt = 0
    for t in (PUST1, PUST2):
        if t <= f < t + 24:
            neigt = 1.6 * math.sin(math.pi * (f - t) / 24)
    neigt += 0.5 * math.sin(f * 0.11)
    cx, cy = BX + neigt, 13 - (13 - BY) * p
    for y in range(round(cy), 14):
        q = (13 - y) / max(1, 13 - cy)
        bild.setze(BX + neigt * q, y, STIEL)
    bild.rechteck(BX - 3, 13, 3, 1, BLATT)
    bild.rechteck(BX + 1, 13, 4, 1, BLATT)
    bild.setze(BX - 4, 12, BLATT)
    bild.setze(BX + 5, 12, BLATT)
    r = R * p
    noch = [w for w, t, _x, _y in FLUG if f < t]
    if r > 1:
        for y in range(16):                             # der Flaum, soweit die Schirmchen noch da sind
            for x in range(BX - 8, BX + 9):
                d = math.hypot(x - cx, y - cy)
                w = math.degrees(math.atan2(cy - y, x - cx))
                if d <= r + 0.3 and any(abs((w - a + 180) % 360 - 180) <= 18 for a in noch):
                    if d <= r - 1.3:
                        bild.setze(x, y, DUFT)
                    elif (x + y) % 2 == 0:              # außen lauter feine Spitzen
                        bild.setze(x, y, FLAUM)
    if f < LETZTES:                                     # eines sitzt besonders fest
        if not noch:
            schirmchen(bild, cx, cy - 3, 0)
    if p > 0.2:
        bild.rechteck(round(cx) - 1, round(cy), 2, 2, KERN)
    return cx, cy


def fliegende(bild, f, cx, cy):
    for k, (w, t, x, y) in enumerate(FLUG):
        u = f - t
        if 0 <= u < 38:
            p = u / 38
            q = 1 - (1 - p) ** 1.6
            a = math.radians(w)
            x0, y0 = BX + R * math.cos(a), BY - R * math.sin(a)
            px = x0 + (x - x0) * q
            py = y0 + (y - y0) * q + 2 * math.sin(p * 7 + k) * (1 - p)
            schirmchen(bild, px, max(1, min(11, py)), f + 3 * k, gross=k % 2 == 0)


def kind(bild, f):
    luft = LUFT1 <= f < PUST1 or LUFT2 <= f < PUST2
    pustet = PUST1 <= f < PUST1 + 22 or PUST2 <= f < PUST2 + 26
    froh = f >= PUST2 + 40 and not LETZTES <= f < NASE + 14 or PUST1 + 40 <= f < LUFT2 - 4
    art = "luft" if luft else "pustet" if pustet else "froh" if froh or f >= NASE + 14 else "da"
    x = 8 + (-1 if luft else 1 if pustet else 0)
    hopp = 0
    if f >= PUST2 + 44 and f < LETZTES or f >= NASE + 22:
        hopp = round(1.5 * abs(math.sin(f * 0.28)))
    niest = NASE + 14 <= f < NASE + 22
    bild.figur(8, 9 - hopp, LEIB, KF)
    bild.figur(x + (1 if niest and f % 4 < 2 else 0), 1 - hopp, MUETZE + KOPF[art], KF)
    if pustet:                                          # der Atem
        u = f - (PUST1 if f < LUFT2 else PUST2)
        for k in range(4):
            v = (u + 3 * k) % 10
            if u > v / 2:
                bild.setze(x + 9 + v, 8 - 0.25 * v + (k % 3 - 1), (170, 190, 240))
    return hopp


def extra(bild, f, leer):
    cx, cy = pusteblume(bild, f)
    fliegende(bild, f, cx, cy)
    kind(bild, f)
    if LETZTES <= f < NASE + 14:                        # das letzte Schirmchen löst sich und schaukelt dem Kind auf die Nase
        p = weich(f, LETZTES, NASE)
        x = BX + (15.5 - BX) * p + 2.6 * math.sin(p * 9) * (1 - p)
        y = 1 + (4 - 1) * p + 1.2 * abs(math.sin(p * 9)) * (1 - p)
        schirmchen(bild, x, y, f)
    blume(bild, f, NASE + 14, 18, 5, FARBEN[1], 3)      # und zerplatzt als allerkleinstes Feuerwerk


bilder = szene("kammer", [], [eff("herz", NASE + 18, 18, 3, 7)], ende=ENDE, hinten=hinten, extra=extra)
