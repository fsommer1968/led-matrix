"""Der Waschbär findet einen schönen Schneeball und wäscht ihn ordentlich im Bach, da ist er weg, verdutzt holt er einen zweiten, und auch der verschwindet. Nun schleicht er zum Schneemann, der sich vorsichtshalber den Kopf festhält, doch er nimmt nur die Möhre und bringt sie blitzblank zurück."""
import math

from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import draussen, weich
from _form import mal, oval, strich
from _raffen import gerafft
from _stell import zu

NAME = "waschbaerball"
TITEL = "Der reinliche Waschbär"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCH_D = (30, 40, 120), (228, 236, 255), (140, 158, 215)
WASSER, WASSER_H = (40, 130, 235), (150, 215, 255)
BAER = [".g...g...", "ggggggg..", "wkewekw..", "kwwwwwk..", ".gwkwg...", ".gggggg..", ".gwwwgg.s", ".gwwwgg.d", ".ggggggss", ".kk.kk.dd"]
BF = {"e": (255, 255, 255), "g": (150, 156, 190), "w": (240, 242, 255), "k": (34, 26, 60), "s": (150, 156, 190), "d": (60, 52, 96)}
W, KANTE, KOHLE, MOEHRE = (255, 255, 255), (184, 200, 242), (24, 18, 50), (255, 130, 20)
HX, BACH, SX = 5, (22, 34), 54                          # Haufen, Bach, Schneemann
UFER = 17                                               # hier hockt er am Bach


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT, SCHNEE, SCH_D)
    for b in (bild, leer):
        for x, y in ((27, 4),):
            b.setze(x, y, (165, 175, 230))
        b.rechteck(BACH[0], 14, BACH[1] - BACH[0], 2, WASSER)
        b.setze(BACH[0] - 1, 15, WASSER)
        b.setze(BACH[1], 15, WASSER)
    for k in range(3):                                  # der Bach glitzert
        bild.rechteck(BACH[0] + (4 * k + f // 5) % 11, 14, 2, 1, WASSER_H)


def schneeball(bild, x, y, r):
    if r >= 2:
        oval(bild, x, y, 2, 2, KANTE)
        oval(bild, x - 0.3, y - 0.3, 1.7, 1.7, W)
    elif r >= 1:
        bild.rechteck(round(x) - 1, round(y) - 1, 3, 3, W)
        bild.setze(x + 1, y + 1, KANTE)
    elif r > 0:
        bild.rechteck(round(x), round(y), 2, 1, W)


def schneemann(bild, f, angst, nase):
    x = SX + ((f // 2) % 2 if angst else 0)
    oval(bild, x, 10, 4.6, 3.4, KANTE)
    oval(bild, x, 9.7, 4.3, 3.1, W)
    oval(bild, x, 4.6, 3.1, 2.7, W)
    if angst:                                           # reißt die Augen auf und hält sich den Kopf
        bild.rechteck(x - 2, 3, 2, 2, KOHLE)
        bild.rechteck(x + 1, 3, 2, 2, KOHLE)
        for s in (-1, 1):
            strich(bild, [(x + s * 5, 9), (x + s * 6, 6), (x + s * 4, 2), (x + s * 3, 1)], (170, 104, 60))
        bild.rechteck(x - 1, 7, 3, 1, KOHLE)
    else:
        if not zu(f, 50, 10):
            bild.setze(x - 1, 4, KOHLE)
            bild.setze(x + 2, 4, KOHLE)
        bild.rechteck(x - 1, 7, 3, 1, KOHLE)
        bild.setze(x - 2, 6, KOHLE)
        for s in (-1, 1):
            strich(bild, [(x + s * 4, 9), (x + s * 7, 7)], (170, 104, 60))
    if nase:
        bild.rechteck(x - 4, 5, 4, 1, MOEHRE if nase == 1 else (255, 170, 40))
    bild.setze(x, 9, KOHLE)
    bild.setze(x, 11, KOHLE)


# Ablauf: (Beginn, was)
HOLT1, WAESCHT1, WEG1, HOLT2, WAESCHT2, WEG2, SCHLEICHT, NIMMT, ZURUECK, WAESCHT3, BRINGT, FROH, ENDE = 6, 22, 42, 58, 78, 98, 114, 140, 154, 172, 194, 214, 254


def extra(bild, f, leer):
    for n, (x, y, r) in enumerate(((HX - 3, 12, 2), (HX + 2, 12, 2), (HX, 9, 2))):     # der Vorrat
        if n == 2 and f >= HOLT1 + 6 or n == 1 and f >= HOLT2 + 8:
            continue
        schneeball(bild, x, y, r)
    angst = SCHLEICHT + 8 <= f < NIMMT + 8
    schneemann(bild, f, angst, 0 if NIMMT + 6 <= f < FROH else 1 if f < FROH else 2)
    # wo ist der Waschbär?
    y, links, ball, geht = 13, False, 0, False
    if f < HOLT1 + 6:
        x, links = 12, True
    elif f < WAESCHT1:
        x, ball, geht = 12 + (UFER - 12) * weich(f, HOLT1 + 6, WAESCHT1), 2, True
    elif f < HOLT2:
        x = UFER
    elif f < HOLT2 + 8:
        x, links, geht = UFER - 5 * weich(f, HOLT2, HOLT2 + 8), True, True
    elif f < WAESCHT2:
        x, ball, geht = 12 + (UFER - 12) * weich(f, HOLT2 + 8, WAESCHT2), 2, True
    elif f < SCHLEICHT:
        x = UFER
    elif f < NIMMT:                                     # hüpft über den Bach und schleicht heran
        if f < SCHLEICHT + 12:
            p = (f - SCHLEICHT) / 12
            x, y = UFER + 21 * p, 13 - 3.4 * math.sin(math.pi * p)
        else:
            x, geht = 38 + 4 * weich(f, SCHLEICHT + 12, NIMMT), True
    elif f < ZURUECK:
        x = 42
    elif f < WAESCHT3:                                  # mit der Möhre an den Bach
        x, links, geht, ball = 42 - 3 * weich(f, ZURUECK, ZURUECK + 10), True, True, -1
    elif f < BRINGT:
        x, links = 39, True
    elif f < FROH:
        x, geht, ball = 39 + 3 * weich(f, BRINGT, BRINGT + 14), True, -2
    else:
        x = 42
    waescht = next((f - t for t, e in ((WAESCHT1, WEG1), (WAESCHT2, WEG2), (WAESCHT3, BRINGT)) if t <= f < e), None)
    z = list(BAER)
    if zu(f, 44, 30):
        z[2] = "wkkkkkw.."
    if geht and (f // 4) % 2:
        z[-1] = "..kkk..dd"
    if waescht is not None:                             # beugt sich vor und rubbelt
        x += (-1 if links else 1) * (1 + (f // 3) % 2)
        y = 14 - 1
    if f >= FROH:
        y -= round(1.5 * abs(math.sin(f * math.pi / 9)))
    mal(bild, x, y, z, BF, links=not links)
    s = -1 if links else 1
    hand = x + 6 * s
    if ball > 0:
        schneeball(bild, hand, 9, 2)
    elif ball == -1:
        bild.rechteck(round(hand) - 1, 9, 4, 1, (190, 90, 30))
    elif ball == -2:
        bild.rechteck(round(hand) - 1, 9, 4, 1, (255, 170, 40))
        if (f // 4) % 2:
            bild.setze(hand + 2, 7, W)
            bild.setze(hand - 1, 11, W)
    if waescht is not None:                             # die Arme reichen ins Wasser, der Ball schmilzt
        ax = round(x + 5 * s)
        strich(bild, [(x + 3 * s, 10), (ax, 12 + (f // 3) % 2)], BF["g"], 2)
        if f < SCHLEICHT:
            schneeball(bild, ax + 2, 12, 2 if waescht < 6 else 1 if waescht < 12 else 0.5 if waescht < 16 else 0)
        else:
            bild.rechteck(ax - 3, 13, 4, 1, (190, 90, 30) if waescht < 10 else (255, 170, 40))
        for k in range(3):                              # Seifenblasen und Spritzer
            u = (f + 5 * k) % 14
            if u < 11:
                bild.setze(ax + (-2, 3, 1)[k], 11 - u // 2, WASSER_H if k % 2 else W)
    for t in (WEG1, WEG2):
        if t <= f < t + 16:
            frage(bild, 23, 1)
    if SCHLEICHT + 8 <= f < SCHLEICHT + 22:
        ausruf(bild, 46, 0)
    if NIMMT <= f < NIMMT + 6:                          # greift nach der Möhre
        strich(bild, [(45, 9), (48, 6)], BF["g"])
    if f >= FROH:
        if (f // 5) % 2:                                # die Möhre blitzt
            bild.setze(48, 4, W)
            bild.setze(49, 7, W)
        if f > FROH + 8:
            herz(bild, 34, 2 + (f // 12) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 236)
