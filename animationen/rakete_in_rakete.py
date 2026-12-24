"""Eine dicke Rakete steigt auf, da klappt sie auseinander, und darin steckt eine kleinere, und darin noch eine kleinere, und darin noch eine. Die allerletzte ist nur noch ein Pünktchen, und Maus und Hase schauen enttäuscht. Es macht leise piff, und dann platzt die größte Blume, die der Himmel je gesehen hat."""
import math
import random

from szene import szene
from _beiwerk import frage
from _buehne import scheibe, weich
from _form import mal
from _gestalten import huepft, maus
from _raffen import gerafft
from _setzkasten import SCHNEE, SCHATTEN, feuerblume
from _schwenk import flaeche
from _spielkiste import haeschen

NAME = "rakete_in_rakete"
TITEL = "Rakete in der Rakete"
MODELL = "Opus 5.6"

Z = random.Random(62)
NACHT = (12, 18, 76)
STERNE = ((3, 1), (24, 3), (60, 1), (57, 9))
RX = 43
# vier Raketen, jede steckt in der nächstgrößeren
RAKETEN = (
    (["....r....", "...rrr...", "..rrrrr..", "..wwwww..", "..wbbbw..", "..wbbbw..", "..wwwww..", "..rrrrr..", "..wwwww..", "r.wwwww.r", "rrrrrrrrr", "rr.....rr"], (240, 50, 70)),
    (["...r...", "..rrr..", ".rrrrr.", ".wwwww.", ".wbbbw.", ".wwwww.", ".rrrrr.", "rwwwwwr", "rr...rr"], (60, 170, 255)),
    (["..r..", ".rrr.", ".www.", ".wbw.", ".www.", "rrrrr"], (90, 220, 100)),
    ([".r.", "www", "r.r"], (255, 170, 50)),
)
ZUENDET, AUF, TAKT, PUNKT, PIFF, KNALL, ENDE = 18, 44, 30, 134, 176, 190, 272


ZUFALL = [[Z.random() for _ in range(64)] for _ in range(16)]      # in dieser Reihenfolge verglühen die Punkte der Blume


def hinten(bild, f, leer):
    for b in (bild, leer):
        flaeche(b, NACHT)
        for x, y in STERNE:
            b.setze(x, y, (190, 200, 250))
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def rakete(b, n, y, spalt=0.0, tiefer=0.0):
    """Rakete Nr. n, unterste Zeile y; spalt = so weit sind die beiden Hälften auseinander."""
    z, c = RAKETEN[n]
    fb = {"r": c, "w": (246, 248, 255), "b": (40, 60, 150)}
    breit = len(z[0])
    if spalt <= 0:
        mal(b, RX + 0.5, y, z, fb)
        return
    m = (breit + 1) // 2
    x0 = RX - breit // 2
    for r, zeile in enumerate(z):
        yy = round(y + tiefer) - len(z) + 1 + r
        if yy > 13:
            continue
        b.figur(round(x0 - spalt), yy, [zeile[:m]], fb)
        b.figur(round(x0 + m + spalt), yy, [zeile[m:]], fb)


def flamme(b, x, y, f, breit, lang):
    for k in range(lang + (f // 2) % 2):
        w = max(1, breit - 2 * (k // 2))
        c = ((255, 255, 210), (255, 214, 60), (255, 140, 40), (230, 70, 50))[min(3, k)]
        if y + k < 14:
            b.rechteck(x - w // 2, y + k, w, 1, c)


def extra(bild, f, leer):
    boeden = (12, 10, 8, 7)                             # unterste Zeile jeder Rakete, wenn sie aufklappt
    enttaeuscht = PUNKT + 6 <= f < PIFF
    froh = f >= KNALL + 8
    if f < AUF:
        y = 13 if f < ZUENDET + 6 else 13 - round(weich(f, ZUENDET + 6, AUF - 4))
        rakete(bild, 0, y)
        if f >= ZUENDET:
            flamme(bild, RX, y, f, 5, 2)
            for s in (-1, 1):
                u = (f - ZUENDET) % 10
                if f < AUF - 4:
                    bild.rechteck(RX + s * (5 + u // 2), 12 + (u // 4) % 2, 2, 2, (200, 206, 236))
    else:
        for n in range(4):
            t = AUF + TAKT * n
            if n < 3 and t <= f < t + 24:               # die Hälften klappen auseinander und fallen herunter
                u = f - t
                rakete(bild, n, boeden[n], 0.5 + 0.55 * u, 0.028 * u * u)
            if n and t - TAKT <= f < t or n == 3 and t - TAKT <= f < PUNKT:
                y = boeden[n - 1] - 1 + (boeden[n] - boeden[n - 1] + 1) * weich(f, t - TAKT + 6, t - 6)
                rakete(bild, n, y)
                if f >= t - TAKT + 8:
                    flamme(bild, RX, round(y) + 1, f, (0, 3, 3, 1)[n], (0, 2, 2, 1)[n])
        if PUNKT <= f < PUNKT + 12:                     # auch die letzte klappt auf
            u = f - PUNKT
            for s in (-1, 1):
                bild.setze(RX + s * (1 + u // 2), 5 + u * u // 20, (255, 170, 50))
        if PUNKT <= f < PIFF and (f // 5) % 3:          # nur noch ein Pünktchen
            bild.setze(RX, 5, (255, 255, 230))
        if PIFF <= f < KNALL:                           # piff
            u = f - PIFF
            if u < 10:
                scheibe(bild, RX, 5, (1, 1.4, 2.2, 1.4, 1)[u // 2], (206, 212, 240))
    # die allergrößte Blume
    u = f - KNALL
    if u >= 0:
        gross = 13.5 * (1 - math.exp(-u / 5))
        for y in range(14):
            for x in range(26, 61):
                dx, dy = x - RX, y - 6
                d, w = math.hypot(dx, dy), math.atan2(dy, dx) + 0.2
                blatt = abs(math.cos(4 * w)) ** 0.6     # acht runde Blütenblätter
                if d > gross * (0.7 + 0.3 * blatt):
                    continue
                if u > 40 and ZUFALL[y][x] < (u - 40) / 20:
                    continue                            # sie löst sich in Funken auf
                q = d / 13.5
                c = (255, 240, 120) if q < 0.24 else (255, 160, 50) if q < 0.34 else (255, 70, 110) if q < 0.72 else (255, 150, 190)
                if blatt < 0.42 and q >= 0.34:
                    c = (190, 30, 90)
                bild.setze(x, y, c)
        for k, (t, x, y, c) in enumerate(((46, 32, 5, (255, 214, 60)), (52, 55, 5, (120, 240, 130)), (58, 43, 5, (120, 230, 255)))):
            feuerblume(bild, u - t, x, y, c, 4, 26)
    # Maus und Hase
    hop = huepft(f, 2, 9) if froh else 0
    maus(bild, 5, 13 - hop, f, schal=(90, 230, 140), zu_=enttaeuscht and (f // 10) % 3 > 0 or froh and (f // 10) % 2 == 1)
    haeschen(bild, 14, 13 - (huepft(f + 5, 2, 9) if froh else 0), f, froh=froh)
    if enttaeuscht:
        frage(bild, 6, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
