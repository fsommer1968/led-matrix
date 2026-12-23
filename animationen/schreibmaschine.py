"""Die Maus hüpft über die Tasten der alten Schreibmaschine, und bei jedem Hüpfer steht auf dem Papier ein bunter Stern. Als das Blatt voll ist, springt sie mit aller Kraft auf die große rote Taste, da macht es pling, und alle Sterne sausen vom Papier in den Himmel und platzen als Feuerwerk auf."""
import math

from szene import szene
from _buehne import NACHT, draussen, weich
from _figurinen import bogen, stern
from _gestalten import huepft, maus
from _manege import note
from _raffen import gerafft
from _strahlen import strahlen

NAME = "schreibmaschine"
TITEL = "Sterne auf Papier"
MODELL = "Opus 5.6"

TASTEN = (14, 20, 26, 32, 38, 44)
ROTE = 53
FARBEN = ((255, 170, 0), (240, 60, 180), (30, 150, 255), (0, 180, 90), (255, 110, 30), (150, 80, 255))
KOERPER, KOERPER_D, WALZE = (30, 150, 170), (16, 96, 126), (120, 126, 176)
START, TAKT = 22, 14
ALLE = START + 6 * TAKT                                 # 106
HOCH, PLING, WEG, LEER, ENDE = 112, 130, 138, 150, 254
ZIELE = ((4, 3), (13, 3), (22, 3), (31, 3), (40, 3), (60, 3))


def hinten(bild, f, leer):
    draussen(bild, leer)


def extra(bild, f, leer):
    # das Papier, am Schluss saust es in die Maschine
    weg = round(8 * weich(f, WEG, LEER))
    if weg < 8:
        bild.rechteck(9, weg, 42, 8 - weg, (252, 250, 238))
        bild.rechteck(9, weg, 42, 1, (206, 214, 240))
    # die Sterne auf dem Papier
    for k, x in enumerate(TASTEN):
        t = START + TAKT * k + 9
        if f < t:
            continue
        zx, zy = ZIELE[k]
        auf = LEER + 6 + 9 * ((k + 1) % 6)              # der letzte fliegt zuerst los
        q = weich(f, PLING + 3, auf)                    # sie hüpfen vom Papier
        sx, sy = x + (zx - x) * q, 2 + (zy - 2) * q ** 4
        if f < auf:
            stern(bild, sx, sy - (1 if PLING <= f < PLING + 3 else 0), farbe=FARBEN[k], kern=FARBEN[k] if f < PLING else (255, 255, 255))
        for n in range(2):
            strahlen(bild, f, auf + 52 * n, zx, zy, ((255, 255, 240), FARBEN[(k + 3 * n) % 6]), r=3.4, grund=NACHT, dauer=34)
    # die Schreibmaschine
    bild.rechteck(7, 7, 46, 1, WALZE)
    bild.rechteck(6, 7, 1, 2, (255, 210, 90))           # Drehknöpfe der Walze
    bild.rechteck(53, 7, 1, 2, (255, 210, 90))
    bild.rechteck(9, 8, 50, 3, KOERPER_D)
    bild.rechteck(7, 11, 54, 3, KOERPER)
    bild.rechteck(7, 13, 54, 1, KOERPER_D)
    for x in range(11, 48, 6):                          # hinten noch eine Reihe Tasten
        bild.rechteck(x, 9, 2, 1, (150, 200, 220))
    # auf welcher Taste steht die Maus?
    if f < START:
        mx, my, drauf, links = 3, 13, -1, False
    elif f < ALLE:
        n, v = divmod(f - START, TAKT)
        x0, y0 = (3, 13) if n == 0 else (TASTEN[n - 1], 9)
        p = min(1, v / 8)
        mx, my = bogen(p, x0, y0, TASTEN[n], 9, 2.4 if n == 0 else 0.25)
        drauf, links = (n if v >= 8 else -1), False
    elif f < HOCH:
        mx, my, drauf, links = TASTEN[5], 9, 5, False
    elif f < PLING:                                     # mit Anlauf auf die rote Taste
        p = (f - HOCH) / (PLING - HOCH)
        mx, my = bogen(p, TASTEN[5], 9, ROTE, 9, 0.25)
        drauf, links = -1, False
    else:
        mx, my, drauf, links = ROTE, 9, 6, True
    for k, x in enumerate(TASTEN):
        tief = drauf == k
        bild.rechteck(x - 2, 10 + tief, 4, 1, (255, 255, 255))
        bild.rechteck(x - 2, 11 + tief, 4, 1, (170, 180, 220))
    tief = PLING <= f < PLING + 10
    bild.rechteck(ROTE - 3, 10 + tief, 6, 1, (255, 70, 80))
    bild.rechteck(ROTE - 3, 11 + tief, 6, 1, (190, 20, 60))
    froh = f >= LEER + 10
    maus(bild, mx, my + (1 if drauf == 6 and tief or 0 <= drauf < 6 else 0) - (huepft(f, 1, 8) if froh else 0), f, links=links, zu_=froh and (f // 9) % 3 == 0)
    u = f - PLING
    if 0 <= u < 20:                                     # pling!
        note(bild, 59 + u // 10, 3 - u // 8, (255, 225, 90))
        for k in range(3):
            w = -0.4 - 0.55 * k
            r = 6 + u * 0.3
            if u < 10:
                bild.setze(56 + r * 0.5 * math.cos(w), 9 + r * math.sin(w), (255, 236, 150))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
