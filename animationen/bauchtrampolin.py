"""Dem Christbaum fehlt der Stern, und die Maus kommt nicht hinauf, da klettert sie auf den runden Bauch des schlafenden Weihnachtsmanns. Bei jedem Schnarchen hüpft sie höher, bis sie den Stern auf die Spitze setzt, und der Weihnachtsmann kichert im Schlaf."""
import math

from szene import eff, schnarchen, szene
from _figurinen import bogen, stern
from _form import tannenbaum
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer

NAME = "bauchtrampolin"
TITEL = "Das Bauchtrampolin"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (26, 38, 108), (186, 108, 58), (110, 60, 32)
ROT, WEISS, HAUT, SCHUH = (230, 35, 50), (255, 255, 255), (245, 200, 165), (128, 104, 160)
BAUCH, BAUM = 21, 54                                    # Mitte des Bauchs, Christbaum
KUGELN = ((53, 6, (255, 60, 70)), (56, 9, (90, 170, 255)), (51, 9, (255, 210, 60)), (53, 11, (255, 110, 200)))
KLETTERT, AUF, ENDE = 58, 78, 252
# (Absprung, Landung, Höhe): jeder Hüpfer auf dem Bauch
HUEPFER = ((84, 100, 1.6), (108, 128, 3), (138, 160, 4.2))
FLUG = (170, 192)
OBEN, RUNTER, UNTEN = 192, 206, 218


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=BODEN, dunkel=BODEN_D)


def kuppe_(f):
    """Oberste Zeile des Bauchs: hebt und senkt sich beim Atmen, bei der Landung drückt es sie ein."""
    h = 6.4 + 0.7 * math.sin(f * 0.15)
    for t in [AUF] + [b for _, b, _ in HUEPFER]:
        if 0 <= f - t < 8:
            h = 6 - 1.4 * math.sin(math.pi * min(1, (f - t) / 7))
    for t in [a for a, _, _ in HUEPFER] + [FLUG[0]]:
        if 0 <= f - t < 6:
            h = 7
    return 14 - round(h)


def extra(bild, f, leer):
    kichert = f >= OBEN + 2
    # der Christbaum
    tannenbaum(bild, BAUM, 3, 12, hell=(0, 125, 50))
    for x, y, c in KUGELN:
        bild.rechteck(x, y, 2, 2, c)
    # der Weihnachtsmann liegt auf dem Rücken: Kopf links, Stiefel rechts
    kuppe = kuppe_(f)
    dx = (f // 2) % 2 if kichert and f < OBEN + 40 else 0
    kopf = ["....wwhhhwww..", "..rrwwhehwwwww", ".rrrwwhehwwwww", "wrrrwwhhnnwmww", ".rrrwwhehwwwww", "..rrwwhehwwwww", "....wwhhhwww.."]
    if kichert:                                         # lacht im Schlaf mit offenem Mund
        kopf[2], kopf[4] = ".rrrwwhehwwmww", ".rrrwwhehwwmww"
    bild.figur(0, 7, kopf, {"w": WEISS, "r": ROT, "h": HAUT, "e": (40, 28, 56), "n": (255, 120, 110), "m": (200, 50, 70)})
    bild.rechteck(28, 11, 8, 3, ROT)                    # Beine und Stiefel
    bild.rechteck(34, 10, 1, 4, WEISS)
    bild.rechteck(35, 9, 3, 5, SCHUH)
    bild.rechteck(35, 8, 2, 1, SCHUH)
    hoch = 14 - kuppe
    for x in range(BAUCH - 8, BAUCH + 9):               # der runde Bauch mit Gürtel und Knöpfen
        k = round(hoch * math.sqrt(max(0, 1 - ((x - BAUCH) / 8.7) ** 2)))
        bild.rechteck(x + dx, 14 - k, 1, k, (255, 205, 60) if x in (BAUCH + 3, BAUCH + 4) else ROT)
    for k in (-4, -1):
        bild.setze(BAUCH + k + dx, kuppe + 1 + (k < -2), WEISS)
    if f < OBEN and f > 4:
        schnarchen(bild, f, 8, 3, (190, 200, 250))
    # die Maus
    links = False
    if f < KLETTERT:                                    # hüpft vergeblich vor dem Baum
        x, y = 42, 13
        if 18 <= f < 50:
            y -= 4 * abs(math.sin((f - 18) * math.pi / 11))
    elif f < AUF:                                       # springt über die Stiefel auf den Bauch
        p = (f - KLETTERT) / (AUF - KLETTERT)
        x, y = bogen(p, 42, 13, BAUCH + 1, kuppe - 1, 2)
        links = True
    elif f < FLUG[0]:
        x, y = BAUCH + 1, kuppe - 1
        for a, b, hoch in HUEPFER:
            if a <= f < b:
                y = 7 - hoch * 4 * ((f - a) / (b - a)) * (1 - (f - a) / (b - a))
    elif f < FLUG[1]:
        x, y = bogen((f - FLUG[0]) / (FLUG[1] - FLUG[0]), BAUCH + 1, 7, BAUM - 6, 6, 2)
    elif f < RUNTER:
        x, y = BAUM - 6, 6
    elif f < UNTEN:
        x, y = bogen((f - RUNTER) / (UNTEN - RUNTER), BAUM - 6, 6, 42, 13, 1)
        links = True
    else:
        x, y = 42, 13 - 2 * abs(math.sin((f - UNTEN) * math.pi / 9))
    maus(bild, x, y, f, links=links)
    # der Stern
    if f < OBEN - 2:
        stern(bild, x + (4 if not links else -4), y - 3, gross=False)
    else:
        stern(bild, BAUM, 2, gross=True)
        if (f // 6) % 2:
            for s in (-1, 1):
                bild.setze(BAUM + 4 * s, 1, (255, 250, 210))
                bild.setze(BAUM + 4 * s, 4, (255, 250, 210))
    if kichert:                                         # ho ho ho: kleine Lachstriche über dem Mund
        for k in range(3):
            if (f // 5) % 4 > k:
                bild.setze(12 + 2 * k, 5 - k, (255, 230, 120))


bilder = gerafft(szene("kammer", [], [eff("frage", 48, 10, 42, 2), eff("herz", UNTEN + 4, 24, 31, 5)], ende=ENDE, hinten=hinten, extra=extra), 196)
