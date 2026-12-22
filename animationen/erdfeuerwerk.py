"""Die kleine Rakete startet verkehrt herum und bohrt sich in die Erde, am schlafenden Maulwurf und am Regenwurm vorbei, ganz tief unten platzt sie, und alle Gänge leuchten bunt. Die Tiere unter der Erde feiern, und oben sprießen Blumen aus dem Schnee."""
import math

from szene import szene
from _beiwerk import ausruf, zzz
from _buehne import huepft, weich
from _form import mal, oval
from _gestalten import maus
from _raffen import gerafft
from _schwenk import Blick
from _strahlen import strahlen

NAME = "erdfeuerwerk"
TITEL = "Das Feuerwerk unter der Erde"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCH_D, ERDE, HOEHLE = (18, 26, 92), (232, 240, 255), (160, 180, 230), (118, 74, 60), (44, 24, 48)
MOLL = ["..mmmmm..", ".mmmmmmm.", ".mkmmmkm.", ".mmrrrmm.", ".mmmwmmm.", "pmmmmmmmp", "pp.mmm.pp"]
MF = {"m": (120, 116, 190), "k": (10, 8, 24), "r": (255, 120, 150), "w": (255, 255, 255), "p": (255, 190, 170)}
RX = 32                                                 # hier startet die Rakete
OBEN, TIEF = 13, 26                                     # Bühnenzeilen: Schneeboden, Mitte der tiefsten Höhle
MOLL_X, WURM_X = 12, 51
ZUENDET, BOHRT, PLATZT, FEST, HINAUF, BLUEHT, ENDE = 34, 46, 92, 104, 188, 204, 254
FARBEN = ((255, 80, 120), (255, 215, 60), (90, 200, 255), (130, 240, 120), (255, 150, 230))


def blick_y(f):
    return round(16 * (weich(f, BOHRT + 4, PLATZT - 8) - weich(f, HINAUF, HINAUF + 18)))


def hinten(bild, f, leer):
    leer.rechteck(0, 0, 64, 14, NACHT)
    leer.rechteck(0, 14, 64, 1, SCHNEE)
    leer.rechteck(0, 15, 64, 1, SCH_D)
    b = Blick(bild, 0, blick_y(f))
    b.rechteck(0, 0, 64, 14, NACHT)
    for x, y in ((5, 3), (20, 1), (46, 4), (59, 2)):
        b.setze(x, y, (180, 190, 240))
    b.rechteck(0, 14, 64, 1, SCHNEE)
    b.rechteck(0, 15, 64, 1, SCH_D)
    b.rechteck(0, 16, 64, 16, ERDE)
    hell = PLATZT <= f
    c = HOEHLE if not hell else ((96, 40, 110), (40, 70, 140), (120, 60, 40))[(f // 16) % 3]
    oval(b, MOLL_X, 24, 9.5, 5.5, c)                    # die Schlafhöhle des Maulwurfs
    oval(b, WURM_X, 25, 9.5, 4.5, c)                    # der Gang des Regenwurms
    oval(b, RX, TIEF, 8.5, 5, c)                        # die tiefste Höhle
    b.rechteck(18, 26, 28, 2, c)
    if f >= BOHRT:                                      # das Bohrloch
        ende = min(TIEF - 3, OBEN + 1 + round((TIEF - OBEN - 3) * (f - BOHRT) / (PLATZT - BOHRT)))
        b.rechteck(RX - 1, OBEN + 1, 3, ende - OBEN, c)


def extra(bild, f, leer):
    b = Blick(bild, 0, blick_y(f))
    feiert = f >= FEST
    # oben: die Maus zündet, die Rakete steht verkehrt herum
    mx = 20 - 3 * weich(f, ZUENDET - 8, ZUENDET)
    if f < 14:
        mx = -5 + 25 * f / 14
    my = 13 - (huepft(f, 2, 8) if f < 14 or f >= BLUEHT else 0)
    maus(b, mx, my, f, schal=(255, 80, 110), zu_=f >= BLUEHT + 6 and (f // 9) % 2 == 1)
    if BOHRT + 4 <= f < BOHRT + 22:
        ausruf(b, 17, 2)
    if f < PLATZT:
        if f < BOHRT:
            ry = 13
            wx = (f // 2) % 2 if f >= ZUENDET else 0
        else:
            ry = 13 + (TIEF + 1 - 13) * (f - BOHRT) / (PLATZT - BOHRT)
            wx = (f // 2) % 2
        ry = round(ry)
        for k, (h, c) in enumerate(((0, (255, 90, 90)), (1, (255, 90, 90)), (1, (250, 250, 255)), (1, (90, 170, 255)), (1, (250, 250, 255)), (1, (90, 170, 255)))):
            b.rechteck(RX - h + wx, ry - k, 2 * h + 1, 1, c)            # Spitze nach unten
        b.setze(RX - 2 + wx, ry - 5, (255, 90, 90))
        b.setze(RX + 2 + wx, ry - 5, (255, 90, 90))
        if f >= ZUENDET:                                # der Schweif zeigt nach oben
            for k in range(4):
                b.setze(RX + wx + ((f + k) % 3 - 1), ry - 7 - k, ((255, 240, 140), (255, 180, 50), (255, 120, 40), (200, 80, 60))[k])
        if f >= BOHRT:                                  # Erde spritzt
            for k in range(4):
                b.setze(RX - 4 + 3 * k - (k > 1), max(OBEN - 1, ry - 7) - (f + 2 * k) % 4, (190, 130, 100))
    # der Maulwurf in seinem Bett
    if f < PLATZT + 4:
        b.rechteck(MOLL_X - 7, 28, 15, 1, (200, 130, 80))
        z = [r.replace("k", "m") for r in MOLL]
        mal(b, MOLL_X + 0.5, 27, z, MF)
        b.rechteck(MOLL_X - 5, 25, 11, 3, (240, 80, 120))
        b.rechteck(MOLL_X - 5, 25, 11, 1, (255, 170, 190))
        if f < PLATZT - 6:
            zzz(b, f, MOLL_X + 5, 21)
    else:
        z = list(MOLL)
        if feiert and (f // 9) % 2:
            z[2], z[4], z[5] = ".mmmmmmm.", "pmmwwwmmp", ".mmmmmmm."
        mal(b, MOLL_X + 0.5, 28 - (huepft(f, 1, 8) if feiert else 1), z, MF)
        if feiert:                                      # mit Partyhütchen
            y = 21 - huepft(f, 1, 8)
            b.rechteck(MOLL_X - 1, y, 3, 1, (255, 215, 60))
            b.setze(MOLL_X, y - 1, (255, 215, 60))
    # der Regenwurm
    hoch = 1.6 if feiert else 0.7
    for k in range(10):
        y = 26 - hoch * math.sin(f * (0.3 if feiert else 0.12) + k * 0.8) - (huepft(f + 5, 1, 8) if feiert else 0)
        b.rechteck(WURM_X - 5 + k, round(y), 1, 2, (255, 150, 170) if k not in (4, 5) else (255, 200, 200))
        if k == 0:
            b.setze(WURM_X - 5, round(y), (20, 10, 30))
            if feiert:
                b.setze(WURM_X - 5, round(y) - 1, (120, 230, 255))
                b.setze(WURM_X - 5, round(y) - 2, (120, 230, 255))
    # ganz unten platzt sie
    grund = (96, 40, 110)
    for n, (t, x, y, r) in enumerate(((PLATZT, RX, TIEF - 2, 6), (PLATZT + 28, RX, TIEF - 1, 5), (PLATZT + 54, RX, TIEF - 2, 6), (PLATZT + 80, RX, TIEF - 1, 5))):
        strahlen(b, f, t, x, y, ((255, 250, 190), FARBEN[n]), r, grund, 30)
    if f >= PLATZT + 8:                                 # Funken laufen durch die Gänge
        for k in range(10):
            w = (f * 0.35 + 6.4 * k) % 32
            x = RX + (w + 5) * (1 if k % 2 else -1)
            b.setze(x, 26 + (k + f // 6) % 2 - (1 if w > 14 and k % 3 == 0 else 0) * 2, FARBEN[k % 5])
    # oben sprießen Blumen, so bunt wie die Funken
    if f >= BLUEHT:
        for n, x in enumerate((26, 32, 38, 44, 50, 56)):
            u = f - BLUEHT - 4 * n
            if u < 0:
                continue
            h = min(5, u // 2)
            b.rechteck(x, 14 - h, 1, h, (70, 200, 90))
            if u >= 10:
                b.setze(x + 1, 12, (70, 200, 90))
                y = 14 - h - 1
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, 1), (1, -1), (-1, -1)):
                    if abs(dx) + abs(dy) == 1 or n % 2:
                        b.setze(x + dx, y + dy, FARBEN[n % 5])
                b.setze(x, y, (255, 240, 120) if n % 5 != 1 else (255, 130, 50))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 226)
