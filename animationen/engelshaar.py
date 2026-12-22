"""Der kleine Engel sitzt auf der Wolke und kämmt sein langes goldenes Haar, und Strähne um Strähne schwebt hinunter auf den kahlen Christbaum. Unten jubelt der Wichtel, und oben fasst sich der Engel an seinen kurzen Schopf und lacht."""
import math

from szene import eff, szene
from _buehne import draussen, weich
from _form import TANNE, anteil, glanz, halbbreit, tannenbaum
from _stell import stell, zu

NAME = "engelshaar"
TITEL = "Das Engelshaar"
MODELL = "Opus 5.6"

HIMMEL = (16, 26, 92)
WOLKE = (205, 215, 245)
HAAR, HAAR_H, HAAR_D, HAUT = (255, 190, 30), (255, 235, 130), (205, 120, 10), (235, 190, 160)
C = {"g": (255, 250, 170), "h": HAAR, "H": HAAR_H, "s": HAUT, "k": (20, 30, 90), "b": (180, 120, 90), "m": (240, 80, 90), "d": (255, 255, 255), "w": (130, 185, 255)}
ENGEL = ["....gggggg..", "............", "....hhhhhh..", "...hhHHhhhh.", "...hssssssh.", "...hsksskshh", "ww.hssssssh.", "www.ssmmss..",
         "wwwdddddddd.", ".wwdddddddd.", "..dddddddddd", "..dddddddddd"]
TX, OBEN = 45, 3
EX = 11                                                 # Mitte des Engels
KAEMMT = (14, 44, 74, 104)                              # vier Kammstriche
FALL = 20                                               # so lange ist der Strich, dann löst sich die Strähne
STAUNT, LACHT, ENDE = 158, 174, 218
REIHEN = (5, 7, 10, 12)


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        tannenbaum(b, TX, OBEN, 12, hell=TANNE)
        wolke(b)


def wolke(b):
    b.rechteck(3, 12, 20, 1, WOLKE)
    b.rechteck(1, 13, 24, 1, WOLKE)


def laenge(f):
    """Wie weit das Haar noch reicht."""
    return 21 - 5 * sum(f >= t + FALL for t in KAEMMT)


def engel(bild, f):
    lacht = f >= LACHT
    y = 1 if lacht and (f // 8) % 2 else 0
    z = list(ENGEL)
    if zu(f, 50) or lacht and (f // 16) % 2:
        z[5] = z[5].replace("k", "b")
    if lacht:
        z[7] = "www.smmmms.."
    if y:                                               # beim Lachen wippt der Kopf
        z = [z[0], "............", "............"] + z[2:8] + z[9:]
    bild.figur(EX - 7, 0, z, C)
    n = laenge(f)
    for k in range(n):                                  # das Haar fließt nach rechts und über den Wolkenrand
        hx, hy = haarort(k)
        for d, c in enumerate((HAAR_H, HAAR, HAAR_D)):
            if k < 7 or n - k > d:
                bild.setze(hx + (d if k > 9 else 0), hy + (d if k <= 9 else 0) + y * (k < 5), c)
    for t in KAEMMT:                                    # Hand und Kamm
        if t <= f < t + FALL:
            hx, hy = haarort(weich(f, t, t + FALL - 2) * (n - 1))
            bild.rechteck(round(hx), round(hy) - 1, 2, 5, (255, 70, 140))
            bild.rechteck(round(hx) - 1, round(hy) - 2, 4, 1, (255, 170, 210))
            return
    if f >= STAUNT:                                     # er fasst sich an den kurzen Schopf
        bild.rechteck(EX + 4, 7 + y, 2, 2, C["d"])
        bild.rechteck(EX + 5, 4 + y, 2, 3, HAUT)


def haarort(k):
    """Verlauf des Haars: erst waagerecht, dann im Bogen über die Wolke hinab."""
    if k <= 9:
        return EX + 3 + k, 4 + k * k / 40
    return EX + 12 + min(2, (k - 9) * 0.4), 6 + (k - 9) * 0.7


def straehne(bild, x, y, f):
    for k in range(8):
        bild.setze(x + k - 4, y + round(math.sin(k * 0.9 + f // 4 * 0.6)), HAAR_H if k % 3 == 0 else HAAR)
        if 1 < k < 6:
            bild.setze(x + k - 4, y + 1 + round(math.sin(k * 0.9 + f // 4 * 0.6)), HAAR)


def fliegend(bild, f):
    for n, t in enumerate(KAEMMT):
        a = t + FALL
        b = a + 26
        zy = REIHEN[n]
        if a <= f < b:                                  # sie schwebt zum Baum
            p = (f - a) / 26
            x = 26 - 3 * n + (TX - 26 + 3 * n) * p
            y0 = 11 - 2 * n
            straehne(bild, x, round(y0 + (zy - y0) * p - 14 * p * (1 - p)), f)
        elif f >= b:                                    # und legt sich als Girlande um ihn
            halb = max(1, round(halbbreit(zy, OBEN) * anteil(f, b - 4, b + 6)))
            for dx in range(-halb, halb + 1):
                tief = 1 if abs(dx) < halb * 0.6 else 0
                bild.setze(TX + dx, zy - 1 + tief, HAAR_H if tief else HAAR)


def extra(bild, f, leer):
    fliegend(bild, f)
    engel(bild, f)
    if f >= KAEMMT[3] + FALL + 30:
        for x, y in ((41, 8), (51, 11)):
            glanz(bild, f, x, y, (255, 250, 200))
    n = sum(f >= t + FALL + 26 for t in KAEMMT)
    froh = any(0 <= f - t - FALL - 26 < 14 for t in KAEMMT) or f >= LACHT
    stell(bild, "wichtel", 59, 13 - (1 if froh and (f // 5) % 2 else 0), "jubelt" if froh else "steht", f // 6, True)


bilder = szene("kammer", [], [eff("ausruf", STAUNT, 16, 24, 1), eff("herz", LACHT + 4, 32, 25, 4)], ende=ENDE, hinten=hinten, extra=extra)
