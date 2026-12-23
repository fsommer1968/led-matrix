"""Beim Slalom reißt der Hase eine Stange nach der anderen um, der dicke Bär nimmt gleich alle mit und kommt mit einem ganzen Bündel im Ziel an, da ist die grüne Schlange an der Reihe. Sie schlängelt sich um jede Stange, ohne eine zu berühren, und als ihr Kopf schon durchs Ziel kommt, ist ihr Schwanz noch immer am Start, und sie bekommt die goldene Medaille."""
import math

from szene import szene
from _beiwerk import baer
from _buehne import huepft, weich
from _figurinen import hase
from _gestalten import maus
from _manege import funkeln, herzen
from _raffen import gerafft

NAME = "schlangenslalom"
TITEL = "Der Schlangenslalom"
MODELL = "Opus 5.6"

HANG, SPUR = (84, 118, 206), (120, 152, 230)
ROT, BLAU, GELB, STANGE = (245, 50, 70), (40, 220, 255), (255, 220, 60), (255, 255, 255)
GRUEN, HELL, ZUNGE = (40, 210, 90), (170, 250, 120), (255, 60, 90)
PFLOCK = (13, 22, 31, 40)                               # die vier Slalomstangen, Fuß auf Zeile 10
ZIEL = 50
HASE, WIEDER1, BAER, WIEDER2, SCHLANGE, ANKUNFT, MEDAILLE, ENDE = 6, 48, 58, 108, 116, 184, 194, 254
LANG = 48                                               # so lang ist die Schlange


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HANG)
        for x0, y in ((2, 1), (24, 2), (44, 0), (10, 15), (34, 14), (56, 15)):
            b.rechteck(x0, y, 7, 1, SPUR)
    for b in (bild, leer):                              # das Ziel
        b.rechteck(ZIEL, 1, 1, 12, STANGE)
        for y in range(0, 4):
            for x in range(ZIEL - 1, ZIEL + 5):
                b.setze(x, y, (255, 255, 255) if (x + y) % 2 else (24, 24, 60))


def stange(b, n, liegt=False, hoch=1.0):
    x, c = PFLOCK[n], ROT if n % 2 == 0 else GELB
    if liegt:
        b.rechteck(x, 10, 6, 1, STANGE)
        b.rechteck(x + 4, 10, 3, 2, c)
        return
    o = round(10 - 7 * hoch)
    b.rechteck(x, o, 1, 11 - o, STANGE)
    b.rechteck(x + 1, o, 3, 2, c)


def bahn(x):
    """Weg der Schlange: hinter der ersten Stange vorbei, vor der zweiten und so weiter."""
    if x >= PFLOCK[-1] + 4.5:
        x = PFLOCK[-1] + 4.5 + (x - PFLOCK[-1] - 4.5) * 0.25
    return 10 - 4 * math.cos((x - PFLOCK[0]) * math.pi / 9)


def schlange(b, kopf, f, hinten_, medaille):
    """Zeichnet die Teile hinter (hinten_) oder vor den Stangen."""
    for k in range(LANG * 2, -1, -1):
        x = kopf - k / 2
        if x < -3 or k < 4:
            continue
        y = bahn(x)
        if (y < 10) != hinten_:
            continue
        spitz = k > LANG * 2 - 8
        c = HELL if (k // 5) % 3 == 0 else GRUEN
        b.rechteck(round(x), round(y) - (0 if spitz else 1), 1, 1 if spitz else 3, c)
    y = round(bahn(kopf))
    if (y < 10) == hinten_:
        x = round(kopf)
        b.rechteck(x - 2, y - 3, 5, 4, GRUEN)
        b.rechteck(x - 1, y + 1, 4, 1, HELL)
        if f % 46 not in (5, 6, 7):
            b.rechteck(x, y - 3, 2, 2, (255, 255, 255))
            b.setze(x + 1, y - 2, (16, 20, 50))
        else:
            b.rechteck(x, y - 2, 2, 1, (16, 90, 50))
        if (f // 7) % 3 == 0:
            b.rechteck(x + 3, y, 2, 1, ZUNGE)
        if medaille:                                    # Band und goldene Scheibe
            b.linie(x - 6, y - 1, x - 3, y + 2, ZUNGE)
            b.linie(x - 2, y + 1, x - 3, y + 2, ZUNGE)
            b.rechteck(x - 5, y + 3, 4, 4, (255, 205, 30))
            b.rechteck(x - 4, y + 4, 2, 2, (255, 250, 190))


def extra(bild, f, leer):
    # wie es den Stangen gerade geht
    hx = -5 + 74 * (f - HASE) / 44
    bx = -7 + 78 * (f - BAER) / 48
    stehen, bund = [], 0
    for n, x in enumerate(PFLOCK):
        if f < WIEDER1:
            stehen.append("steht" if hx < x - 3 else "liegt")
        elif f < BAER:
            stehen.append("steht" if f >= WIEDER1 + 3 + 2 * n else "liegt")
        elif f < WIEDER2:
            weg = bx > x - 5
            bund += weg
            stehen.append(None if weg else "steht")
        else:
            stehen.append("steht" if f >= WIEDER2 + 2 * n else None)
    kopf = -4 + (ZIEL + 3) * weich(f, SCHLANGE, ANKUNFT)
    if f >= SCHLANGE:
        schlange(bild, kopf, f, True, f >= MEDAILLE + 8)
    for n, s in enumerate(stehen):
        if s:
            stange(bild, n, s == "liegt")
    if f >= SCHLANGE:
        schlange(bild, kopf, f, False, f >= MEDAILLE + 8)
    # der Hase rennt mitten durch
    if HASE <= f < WIEDER1:
        hase(bild, hx, 12 - (f // 3) % 2, f)
        bild.rechteck(round(hx) - 4, 13, 9, 1, BLAU)
        for x in PFLOCK:                                # es kracht
            if 0 <= hx - x + 3 < 7:
                for dx, dy in ((0, 3), (-2, 5), (3, 4), (5, 7)):
                    bild.setze(x + dx, dy, (255, 250, 200))
    # der Bär nimmt alle mit
    if BAER <= f < WIEDER2:
        baer(bild, bx, 12 - (f // 4) % 2, f)
        bild.rechteck(round(bx) - 6, 13, 13, 1, (255, 140, 40))
        for n in range(bund):                           # das Bündel im Arm
            x = round(bx) + 4 + 2 * n
            bild.rechteck(x, 3 + n % 2, 1, 8, STANGE)
            bild.rechteck(x + 1, 3 + n % 2, 2, 2, ROT if n % 2 == 0 else GELB)
        if bund:
            bild.rechteck(round(bx) + 3, 8, 3 + 2 * bund, 2, (190, 114, 54))
    # die Maus mit der Medaille
    mx, hoch = 70 - 10 * weich(f, ANKUNFT - 20, ANKUNFT - 2), 0
    if MEDAILLE - 4 <= f < MEDAILLE + 8:                # sie hängt ihr die Medaille um
        hoch = 5 * math.sin(math.pi * (f - MEDAILLE + 4) / 12)
        mx = 60 - 6 * math.sin(math.pi * (f - MEDAILLE + 4) / 12)
        if f < MEDAILLE + 3:
            bild.rechteck(round(mx) - 5, round(9 - hoch), 3, 3, (255, 210, 40))
    elif f >= MEDAILLE + 8:
        hoch = huepft(f, 2, 8)
    maus(bild, mx, 14 - hoch, f, links=True)
    if f >= MEDAILLE + 10:
        herzen(bild, f, MEDAILLE + 10, ((59, 6), (27, 3)), farbe=(255, 90, 140))
        if f % 40 < 14:
            funkeln(bild, f, round(kopf) - 4, round(bahn(kopf)) + 3, (255, 250, 200), 3)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
