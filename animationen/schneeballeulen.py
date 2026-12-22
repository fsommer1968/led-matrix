"""Das Kind nimmt den obersten Schneeball vom Haufen und wirft ihn, da schlägt der Ball mitten in der Luft die Augen auf und flattert davon. Einer nach dem anderen bekommt gelbe Augen, und der ganze Haufen fliegt als Schar kleiner Schneeeulen in den Himmel."""
import math

from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import draussen
from _figurinen import bogen
from _form import mal
from _raffen import gerafft
from _stell import stell

NAME = "schneeballeulen"
TITEL = "Die Schneeball-Eulen"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCH_D = (26, 30, 108), (222, 232, 255), (140, 158, 215)
W, D, GELB, K, SCHNABEL = (255, 255, 255), (178, 194, 240), (255, 220, 40), (24, 16, 44), (255, 150, 40)
BALL = [".www.", "wwwww", "wwwww", "wwwwd", ".ddd."]
EULE = [".www.", "ygwgy", "ygogy", "wwwww", ".wdw."]
EULE_ZU = [".www.", "wwwww", "wdodw", "wwwww", ".wdw."]
HOCH = ["w.......w", "ww.www.ww", ".wygwgyw.", "..ygogy..", "..wwwww..", "...wdw..."]
RUNTER = ["...www...", "..ygwgy..", "..ygogy..", ".wwwwwww.", "ww.wdw.ww", "w.......w"]
FARBEN = {"w": W, "d": D, "y": GELB, "g": K, "o": SCHNABEL}
KX = 26
PLATZ = ((5, 13), (10, 13), (15, 13), (7.5, 9), (12.5, 9), (10, 5))      # Haufen: drei, zwei, einer
NIMMT, WIRFT, AUGEN, WEG1, BLINZELT, FLIEGEN, LANDET, ENDE = 24, 52, 66, 92, 112, 142, 200, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT, SCHNEE, SCH_D)
    for b in (bild, leer):
        for x, y in ((20, 1), (46, 2)):
            b.setze(x, y, (150, 160, 220))


def fliegt(bild, x, y, f, n):
    mal(bild, x, y, HOCH if (f // 4 + n) % 2 else RUNTER, FARBEN)


def extra(bild, f, leer):
    # der Schneemann als Ziel
    stell(bild, "schneemann", 56, 13)
    # der Haufen
    for n, (x, y) in enumerate(PLATZ):
        if n == 5 and f >= NIMMT:
            continue
        t = FLIEGEN + 7 * (4 - n)
        if f < t:
            z = BALL
            auf = BLINZELT + 5 * n
            if f >= auf:
                z = EULE_ZU if (f - auf) % 34 in (12, 13, 14) else EULE
            dy = -1 if f >= auf and f < auf + 4 else 0
            mal(bild, x, y + dy, z, FARBEN)
        elif n < 4:                                     # in hohem Bogen davon
            u = f - t
            px = x + u * (0.55 + 0.12 * n) + 2 * math.sin(u * 0.15 + n)
            py = y - 0.42 * u + 1.2 * math.sin(u * 0.2 + n)
            if py > -2:
                fliegt(bild, px, py, f, n)
        else:                                           # eine bleibt und setzt sich dem Kind auf die Mütze
            p = min(1, (f - t) / 26)
            if p < 1:
                px, py = bogen(p, x, y, KX, 5, 2)
                fliegt(bild, px, max(5, py), f, n)
    # das Kind
    haltung, links = "steht", False
    if f < NIMMT + 6:
        links = True
    if WIRFT - 12 <= f < WIRFT:
        haltung = "ausholen"
    elif WIRFT <= f < WIRFT + 8:
        haltung = "wurf"
    if f >= BLINZELT - 4 and f < FLIEGEN + 40:
        links = True
    if f >= LANDET - 14:
        haltung = "steht"
    stell(bild, "knirps_rot", KX, 13, haltung, links=links)
    if NIMMT <= f < NIMMT + 14:                         # holt sich den obersten Ball
        x, y = bogen((f - NIMMT) / 14, 10, 5, KX - 5, 7, 1)
        mal(bild, x, y, BALL, FARBEN)
    elif NIMMT + 14 <= f < WIRFT:
        if haltung != "ausholen":
            mal(bild, KX - 5, 7, BALL, FARBEN)
        else:
            mal(bild, KX - 5, 5, BALL, FARBEN)
    elif WIRFT <= f < AUGEN:
        x, y = bogen((f - WIRFT) / (AUGEN - WIRFT), KX + 5, 5, 41, 7, 1.4)
        mal(bild, x, y, BALL, FARBEN)
    elif AUGEN <= f < WEG1:                             # bleibt in der Luft stehen: Augen auf!
        if f < AUGEN + 8:
            mal(bild, 41, 7, EULE_ZU if f < AUGEN + 3 else EULE, FARBEN)
        else:
            fliegt(bild, 41, 7 + round(math.sin(f * 0.3)), f, 0)
    elif WEG1 <= f < WEG1 + 30:
        u = f - WEG1
        fliegt(bild, 41 - 0.25 * u, 7 - 0.3 * u, f, 0)
    if AUGEN + 6 <= f < WEG1 + 8:
        frage(bild, 28, 0) if f >= AUGEN + 16 else ausruf(bild, 29, 0)
    if BLINZELT + 8 <= f < FLIEGEN - 4:
        ausruf(bild, 29, 0)
    if f >= FLIEGEN + 26:                               # die Eule auf der Mütze
        z = EULE_ZU if f % 40 in (4, 5, 6) else EULE
        mal(bild, KX, 5, z, FARBEN)
        if f >= LANDET:
            herz(bild, 37, 2 - (f // 12) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 236)
