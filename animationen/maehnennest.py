"""Der große Löwe schläft im Schnee, ein frierender kleiner Vogel schlüpft in seine dicke Mähne, dann noch einer und noch einer. Da wacht er auf und brüllt, dass alle davonfliegen, doch als er sie zittern sieht, senkt er den Kopf, und alle schlüpfen wieder hinein."""
import math

from szene import szene
from _beiwerk import ausruf, herz, zzz
from _buehne import draussen, weich
from _figurinen import bogen
from _form import mal
from _raffen import gerafft

NAME = "maehnennest"
TITEL = "Das Nest in der Mähne"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCH_D = (24, 34, 110), (228, 236, 255), (140, 158, 215)
MAEHNE, MAEHNE_H, FELL, FELL_H, K, NASE, MAUL, ZUNGE = (200, 84, 24), (240, 130, 40), (255, 200, 100), (255, 228, 160), (30, 16, 30), (150, 60, 50), (120, 20, 40), (255, 110, 130)
VOGEL = ([".bbb..", "bbbkb.", "bbbbbo", ".www..", "..o..."], ["bb.bbb", ".bbbkb", "..bbbo", "..ww..", "......"])
FARBEN = ({"b": (80, 160, 255)}, {"b": (255, 80, 110)}, {"b": (110, 225, 120)})
CX = 34
NESTER = ((25, 5), (43, 5), (34, 2))                    # hier gucken die Köpfchen heraus
START = ((8, 13), (59, 13), (4, 13))
REIN = (22, 48, 74)
WACH, BRUELLT, WEG, SIEHT, SENKT, WIEDER, SCHLAEFT, ENDE = 104, 114, 134, 142, 164, 172, 204, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT, SCHNEE, SCH_D)
    for k in range(3):                                  # es schneit sanft
        x = (5 + k * 25 + round(1.3 * math.sin(f * 0.06 + k))) % 64
        bild.setze(x, (f // 5 + k * 5) % 14, (200, 212, 250))


def loewe(bild, f, dy):
    """Großer Löwenkopf von vorn mit dicker Mähne; dy = wie tief er den Kopf senkt."""
    bruellt = BRUELLT <= f < WEG
    weit = 1.4 if bruellt else 0
    cy = 8 + dy
    for y in range(16):
        for x in range(CX - 16, CX + 17):
            w = math.atan2(y - cy, x - CX)
            r = math.hypot((x - CX) / 1.28, y - cy)
            zotte = 0.7 * math.sin(w * 11 + (f * 0.9 if bruellt else 0))
            if r <= 8.2 + weit + zotte and y < 14:
                bild.setze(x, y, MAEHNE_H if 6.2 < r and math.sin(w * 11) > 0.35 else MAEHNE)
    for s in (-1, 1):                                   # Ohren
        bild.rechteck(CX + s * 6 - 1, round(cy) - 6, 3, 2, FELL)
    for y in range(16):                                 # Gesicht
        for x in range(CX - 7, CX + 8):
            if ((x - CX) / 6.4) ** 2 + ((y - cy - 0.6) / 5) ** 2 <= 1 and y < 14:
                bild.setze(x, y, FELL)
    y0 = round(cy)
    if bruellt:
        for s in (-1, 1):                               # zusammengekniffene Augen, riesiges Maul
            bild.rechteck(CX + s * 3 - (s > 0), y0 - 3, 2, 1, K)
        bild.rechteck(CX - 1, y0 - 2, 3, 1, NASE)
        bild.rechteck(CX - 3, y0 - 1, 7, 6, MAUL)
        bild.rechteck(CX - 2, y0 + 3, 5, 2, ZUNGE)
        bild.rechteck(CX - 3, y0 - 1, 1, 2, (255, 255, 255))
        bild.rechteck(CX + 3, y0 - 1, 1, 2, (255, 255, 255))
        return
    schlaeft = f < WACH or f >= SCHLAEFT
    if schlaeft or f % 48 in (20, 21, 22):
        for s in (-1, 1):
            bild.rechteck(CX + s * 3 - (s > 0), y0 - 1, 2, 1, K)
    else:
        blick = 0
        if SIEHT <= f < SENKT:
            blick = -1 if (f - SIEHT) % 22 < 11 else 1
        for s in (-1, 1):
            bild.rechteck(CX + s * 3 - (s > 0), y0 - 2, 2, 2, (255, 255, 255))
            bild.setze(CX + s * 3 - (s > 0) + (1 if blick > 0 or blick == 0 and s < 0 else 0), y0 - 1, K)
    bild.rechteck(CX - 2, y0 + 1, 5, 3, FELL_H)
    bild.rechteck(CX - 1, y0 + 1, 3, 1, NASE)
    bild.setze(CX, y0 + 2, NASE)
    if f >= SENKT:
        for dx in (-2, 2):
            bild.setze(CX + dx, y0 + 2, NASE)
        bild.rechteck(CX - 1, y0 + 3, 3, 1, NASE)
    else:
        bild.rechteck(CX - 1, y0 + 3, 3, 1, NASE)


def vogel(bild, x, y, n, f, links=False, fliegt=False, zu_=False):
    z = list(VOGEL[1 if fliegt and (f // 3) % 2 else 0])
    if zu_ or (f + 13 * n) % 46 < 3:
        z = [r.replace("k", "b") for r in z]
    mal(bild, x, y, z, {**FARBEN[n], "k": K, "w": (255, 255, 255), "o": (255, 190, 50)}, links)


def extra(bild, f, leer):
    dy = 1.6 * weich(f, SENKT, SENKT + 8)
    if f < WACH:
        dy = 0.4 * math.sin(f * 0.13)                   # atmet
    zittert = 1 if BRUELLT <= f < WEG and (f // 2) % 2 else 0
    for n in range(3):                                  # wer noch draußen hockt, sitzt im Schnee und zittert
        sx, sy = START[n]
        rein = REIN[n]
        links = sx > CX
        if f < rein:
            herein = weich(f, rein - 20, rein - 8) if n == 2 else 1
            x = sx if n < 2 else -6 + 10 * herein
            vogel(bild, x + ((f // 2 + n) % 2 if f % 36 < 26 else 0), sy, n, f, links)
    loewe(bild, f, dy)
    if zittert:                                         # Schall: Striche fliegen aus dem Maul
        for s in (-1, 1):
            for k in range(2):
                q = (f - BRUELLT + 6 * k) % 12
                bild.rechteck(round(CX + s * (15 + q)), 5 + 5 * k, 2, 1, (255, 240, 170))
    for n in range(3):
        nx, ny = NESTER[n]
        sx, sy = START[n]
        rein, raus = REIN[n], BRUELLT + 2 + 2 * n
        wieder = WIEDER + 8 * n
        platz = ((9, 13), (59, 13), (17, 13))[n]
        links = sx > CX
        def nest(zu_):
            """Nur das Köpfchen schaut aus der Mähne."""
            y = round(ny + dy)
            b = FARBEN[n]["b"]
            bild.rechteck(nx - 1, y - 1, 3, 1, b)
            bild.rechteck(nx - 2, y, 5, 2, b)
            for s in (-1, 1):
                bild.setze(nx + s, y, b if zu_ else K)
            bild.setze(nx, y + 1, (255, 190, 50))
        if rein <= f < rein + 14:
            x, y = bogen((f - rein) / 14, sx, sy, nx, ny + 2, 3)
            vogel(bild, x, max(4, y), n, f, links, True)
        elif rein + 14 <= f < raus:
            nest(f > rein + 26 and f < WACH + 4 or f % 40 < 3)
        elif raus <= f < raus + 18:
            x, y = bogen((f - raus) / 18, nx, ny + 2, platz[0], platz[1], 3)
            vogel(bild, x, max(4, y), n, f, platz[0] < CX, True)
        elif raus + 18 <= f < wieder:                   # hocken da und zittern
            vogel(bild, platz[0] + (f // 2 + n) % 2, 13, n, f, platz[0] > CX)
        elif wieder <= f < wieder + 14:
            x, y = bogen((f - wieder) / 14, platz[0], 13, nx, ny + 3, 3)
            vogel(bild, x, max(4, y), n, f, platz[0] > CX, True)
        elif f >= wieder + 14:
            nest(f >= SCHLAEFT + 12 or f % 40 < 3)
    if f < WACH - 4 or f >= SCHLAEFT + 8:
        zzz(bild, f, 53, 8)
    if WACH <= f < BRUELLT:
        ausruf(bild, 53, 3)
    if SCHLAEFT - 14 <= f < SCHLAEFT + 8:
        herz(bild, 54, 4)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 230)
