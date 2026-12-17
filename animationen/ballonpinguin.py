"""Das kleine Pinguinkind hält auf der Silvesterfeier drei Luftballons fest, hebt plötzlich ab und schwebt mitten ins Feuerwerk. Ein Ballon nach dem anderen platzt, und mit flatternden Flügeln sinkt es sanft zurück zu den beiden Großen, die es jubelnd empfangen."""
import math

from basis import WEISS
from szene import eff, gestalt, szene, blume
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "ballonpinguin"
TITEL = "Mit Ballons ins Feuerwerk"
MODELL = "Opus 5.5"

FARBEN = {"f": (255, 110, 0), "k": (10, 10, 40), "m": (255, 0, 0), "o": (255, 150, 0), "s": (45, 65, 150), "w": (255, 255, 255)}
HAELT = ["s.mm.", "sssss", ".swko", ".swws", ".sww.", ".f.f."]          # ein Flügel hoch, hält die Schnüre
FLATTERT = (["..mm.", ".ssss", "sswko", ".swws", ".sww.", ".f.f."],
            ["..mm.", "sssss", ".swko", "sswws", ".sww.", ".f.f."])
JUBELT = ["s.mm.", "sssss", ".swko", ".swwss", ".sww.", ".f.f."]
GROSS = (gestalt("pinguin"), gestalt("pinguin", "jubelt"))
BLAU = (gestalt("pinguin_blau"), gestalt("pinguin_blau", "ausholen"))
SCHNUR = (150, 150, 165)
# Ballons: Versatz zur Hand, Farbe, Bild, in dem er platzt
BALLONS = [(-3, (255, 210, 0), 140), (1, (255, 0, 160), 176), (5, (0, 200, 255), 104)]
AB, LANDET = 36, 214
# Weg des Kleinen: (Bild, linke Kante, Fußzeile)
WEG = [(0, 23, 15), (AB, 23, 15), (60, 30, 12), (84, 39, 11), (104, 41, 11), (108, 41, 12), (140, 40, 12), (144, 39, 13),
       (176, 38, 13), (180, 37, 13), (LANDET, 23, 15), (240, 23, 15)]
# Raketen: Bild des Platzens, x, y, Farbe, Radius
RAKETEN = [(22, 52, 4, (0, 220, 90), 4), (70, 56, 5, (255, 90, 0), 3), (104, 49, 2, (0, 220, 90), 4),
           (140, 31, 2, (255, 210, 0), 3), (176, 33, 2, (170, 0, 255), 5), (206, 54, 4, (255, 0, 160), 4),
           (226, 44, 3, (0, 200, 255), 3)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=15)


def feuerwerk(bild, f):
    for t, x, y, farbe, r in RAKETEN:
        u = f - (t - 10)
        if 0 <= u < 10:                                 # Leuchtspur steigt auf
            bild.setze(x, round(14 - (14 - y) * u / 10), (255, 220, 140))
        if f >= t:                                      # beginnt gleich mit Radius 2
            blume(bild, f, t - 2, x, y, farbe, r)


def ballons(bild, f, hx, hy):
    for dx, farbe, platzt in BALLONS:
        x = hx + dx
        if f < platzt + 4:                              # Ballon an der Schnur, er schaukelt leicht
            w = round(math.sin(f / 9 + dx) * 0.6)
            bild.rechteck(x - 1 + w, hy - 6, 3, 2, farbe)
            bild.setze(x + w, hy - 4, farbe)
            bild.linie(x + w, hy - 3, hx, hy - 1, SCHNUR)
        u = f - platzt
        if 0 <= u < 4:                                  # Knall: heller Stern
            for sx, sy in ((0, 0), (-2, -2), (2, -2), (-2, 2), (2, 2), (0, -3)):
                bild.setze(x + sx, hy - 5 + sy, WEISS)
        elif 4 <= u < 16:                               # Fetzen trudeln herab
            for k in (-1, 1):
                bild.setze(x + k * (1 + u // 5), hy - 5 + u // 2, farbe)


def extra(bild, f, leer):
    feuerwerk(bild, f)
    for i, ((steht, jubelt), x) in enumerate(((GROSS, 2), (BLAU, 11))):
        froh = (f < AB - 6 or f >= LANDET + 4) and (f // 7 + i) % 2
        bild.figur(x, 6, *(jubelt if froh else steht))
    x, y = pfad(f, WEG)
    x, y = round(x), round(y) - 5
    if f >= LANDET + 4 and (f // 7) % 2:
        bild.figur(x, y, JUBELT, FARBEN)
    elif f >= BALLONS[1][2] + 2 and f < LANDET:       # ohne Ballons: flattert hinab
        bild.figur(x, y, FLATTERT[(f // 3) % 2], FARBEN)
    else:
        bild.figur(x, y, HAELT if f < LANDET else FLATTERT[1], FARBEN)
    if f < BALLONS[1][2] + 16:
        ballons(bild, f, x, y)


bilder = szene("kammer", [],
    [eff("ausruf", AB + 8, 14, 6, 1), eff("ausruf", AB + 10, 14, 15, 1), eff("ausruf", 106, 10, 44, 4),
     eff("frage", 180, 24, 6, 1), eff("herz", LANDET + 8, 40, 20, 3)],
    ende=240, hinten=hinten, extra=extra)
