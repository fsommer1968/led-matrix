"""Der Bär und die Maus frieren im Schnee und lassen ihre Rakete steigen, und sie zieht einen dicken braunen Strich hinter sich her. Oben platzt sie grün, und die Funken fallen in langen Bögen und bleiben stehen, denn es ist eine Palme geworden. Der Schnee darunter wird zu Sand, und der Bär setzt die Sonnenbrille auf."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import scheibe
from _form import mal
from _gestalten import huepft, maus
from _krimskrams import himmelsfarbe
from _raffen import gerafft
from _setzkasten import SCHATTEN, SCHNEE, herzchen
from _stell import platzer
from _wunderkammer import schaubaer

NAME = "feuerwerk_wird_palme"
TITEL = "Aus der Rakete wächst Urlaub"
MODELL = "Opus 5.6"

NACHT, TAG = (14, 22, 84), (80, 190, 240)
SAND, SAND_D = (255, 222, 140), (230, 170, 90)
STAMM, STAMM_D = (196, 124, 66), (140, 78, 44)
GRUEN, HELL = (40, 180, 70), (130, 240, 110)
PX = 45
RAKETE = ["..r..", ".rrr.", ".www.", ".rrr.", "bbbbb", "b...b"]
RF = {"r": (255, 70, 90), "w": (255, 255, 255), "b": (90, 180, 255)}
ZUENDET, STEIGT, PLATZT, STEHT, WARM, BRILLE, NUSS, FROH, ENDE = 24, 44, 78, 118, 126, 162, 172, 186, 250


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, NACHT)
        for x, y in ((5, 2), (24, 1), (61, 4)):
            b.setze(x, y, (190, 200, 250))
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def stamm_x(y):
    """Der Stamm ist leicht gebogen."""
    return PX + round(1.6 * math.sin((13 - y) / 9 * 1.5) - 0.2)


def extra(bild, f, leer):
    p = min(1, max(0, (f - WARM) / 30))
    if p > 0:                                           # es wird Tag, und der Schnee wird zu Sand
        h = himmelsfarbe((NACHT, TAG), p)
        for y in range(14):
            for x in range(64):
                bild.px[y][x] = h
        for x in range(64):
            if abs(x - PX) < p * 60:
                bild.setze(x, 14, SAND)
                bild.setze(x, 15, SAND_D)
        scheibe(bild, 5, 3 + 14 * (1 - p), 2.6, (255, 230, 90))
    # Rakete und Stamm
    if f < STEIGT:
        wackelt = (f // 2) % 2 if f >= ZUENDET else 0
        hoch = 6 if f >= ZUENDET else 7
        mal(bild, PX + 0.5 + wackelt, hoch + 5, RAKETE, RF)
        bild.rechteck(PX + wackelt, hoch + 5, 1, 14 - hoch - 5, STAMM)
        if f >= ZUENDET:                                # Feuer unter ihr
            bild.rechteck(PX - 1 + wackelt, hoch + 6, 3, 1, (255, 230, 110))
            bild.rechteck(PX - (f // 2) % 2, hoch + 7, 2, 1, (255, 140, 40))
    else:
        q = min(1, (f - STEIGT) / (PLATZT - STEIGT))
        oben = round(13 - 9 * q)
        for y in range(oben, 14):
            x = stamm_x(y)
            bild.rechteck(x, y, 2 if y < 12 else 3, 1, STAMM if y % 2 else STAMM_D)
        if f < PLATZT:
            x = stamm_x(oben)
            mal(bild, x + 0.5, oben, RAKETE, RF)
            bild.rechteck(x - 1, oben + 1, 3, 1, (255, 230, 110) if (f // 2) % 2 else (255, 140, 40))
    # die grünen Funken werden zu Palmwedeln
    if f >= PLATZT:
        u = min(1, (f - PLATZT) / (STEHT - PLATZT))
        sx, sy = stamm_x(4) + 0.5, 4
        fallen = max(0, (u - 0.35) / 0.65)
        weht = 0.5 * math.sin(f / 14) if f >= STEHT else 0
        for k, (weit, hoch, tief) in enumerate(((13, 2.4, 5.5), (9, 3.4, 3.0), (5, 3.6, 0.0), (11, 0.6, 7.0))):
            for s in (-1, 1):
                n = weit * 2
                for i in range(n + 1):
                    t = i / n
                    if t > u * 2.2:
                        break
                    x = sx + s * weit * t
                    y = sy - hoch * math.sin(min(1, t * 1.6) * math.pi / 2) + tief * fallen * t ** 2.2 + weht * t * s
                    c = HELL if u < 0.5 and (i + f // 3) % 3 == 0 or (k == 1) else GRUEN
                    if y < 13:
                        bild.setze(x, max(0, y), c)
                        if u > 0.6 and i % 2 and t > 0.2 and k in (0, 3):
                            bild.setze(x, y + 1, GRUEN)
        platzer(bild, f, PLATZT, sx, 4, (220, 255, 160), 9, 14)
        if f >= STEHT - 10:                             # Kokosnüsse
            for dx, dy in ((-2, 2), (2, 2)):
                if not (dx < 0 and f >= NUSS):
                    bild.rechteck(round(sx) + dx, sy + dy - 1, 2, 2, (150, 84, 50))
    # eine fällt herunter, der Maus genau vor die Füße
    if f >= NUSS:
        u = f - NUSS
        y = min(13, 6 + 0.12 * u * u)
        if u > 12:
            y = 13 - max(0, round(2 * math.sin((u - 12) * math.pi / 8))) if u < 20 else 13
        bild.rechteck(PX - 7 - min(4, u // 4), round(y) - 1, 3, 2, (150, 84, 50))
        bild.setze(PX - 6 - min(4, u // 4), round(y) - 1, (214, 150, 100))
    # Bär und Maus
    froh = f >= FROH
    kalt = f < WARM and not ZUENDET <= f < STEHT
    z = (f // 2) % 2 if kalt else 0
    hop = huepft(f, 2, 9) if froh or STEIGT <= f < PLATZT else 0
    schaubaer(bild, 13 + z, 13 - (hop if not froh else 0), f, blick=1 if f < BRILLE else 0, staunt=PLATZT <= f < WARM)
    if f >= BRILLE:                                     # die Sonnenbrille fällt ihm auf die Nase
        by = min(9, round(1 + (f - BRILLE) * 0.9))
        bild.rechteck(10, by - 1, 7, 1, (30, 20, 60))
        bild.rechteck(10, by, 3, 1, (30, 20, 60))
        bild.rechteck(14, by, 3, 1, (30, 20, 60))
        bild.setze(10, by, (120, 220, 255))
        bild.setze(14, by, (120, 220, 255))
    maus(bild, 24 + z, 13 - huepft(f + 4, 2, 9) * (froh or STEIGT <= f < PLATZT), f, schal=None if f >= WARM + 14 else (255, 214, 60))
    if PLATZT + 6 <= f < STEHT + 6:
        ausruf(bild, 25, 2)
    if froh:
        herzchen(bild, 19, 1 + (f // 10) % 2, (255, 50, 100))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
