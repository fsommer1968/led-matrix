"""Die Fledermaus ist mitten im Winter aufgewacht und friert im Flug zum Eiszapfen. Der Hase haucht sie wieder warm."""
import math

from basis import WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "fledermaus"
TITEL = "Zu früh aufgewacht"
MODELL = "Opus 5.5"

AUF = ["w.........w", "ww..b.b..ww", "www.bbb.www", ".wwwkbkwww.", "..wwbnbww..", "....bbb...."]
AB = ["....b.b....", "....bbb....", "..wwkbkww..", ".wwwbnbwww.", "www.bbb.www", "w.........w"]
FARBEN = {"w": (140, 60, 210), "b": (200, 125, 75), "k": (255, 255, 120), "n": (255, 120, 130)}
EIS = {"w": (90, 165, 240), "b": (190, 230, 255), "k": (20, 60, 130), "n": (230, 245, 255)}
FRIERT, UNTEN, WARM, WEG = 108, 132, 190, 206


def hinten(bild, f, leer):
    for b in (bild, leer):                      # Dach mit Luke
        for k in range(8):
            b.rechteck(0, 6 + k, 4 + k * 2, 1, (130, 45, 25))
        b.rechteck(2, 9, 6, 5, (20, 8, 10))
        b.kreis(46, 5, 5, (255, 220, 120))


def extra(bild, f, leer):
    if f < 20:
        return
    if f < FRIERT:
        p = (f - 20) / (FRIERT - 20)
        x, y = 5 + 33 * p, 8 - 7 * math.sin(min(1, p * 1.3) * math.pi / 2) + 2 * math.sin(f / 9)
        schlag = f // (4 if f < 84 else 8) % 2
        zitter = f % 2 if f > 84 else 0
        bild.figur(round(x) - 5 + zitter, round(y), AUF if schlag else AB, FARBEN)
    elif f < WARM:                              # als Eiszapfen fällt sie in den Schnee
        p = min(1, (f - FRIERT - 8) / 14) if f > FRIERT + 8 else 0
        y = 1 + 7 * p * p
        zitter = 1 if f >= 164 and f // 3 % 2 else 0
        bild.figur(33 + zitter, round(y), AB, EIS)
        if f >= UNTEN:
            bild.rechteck(31, 13, 15, 1, WEISS)
    elif f < WEG:
        bild.figur(33, 8 - (f // 4 % 2), AB if f // 4 % 2 else AUF, FARBEN)
    else:
        p = zwischen(f, WEG, 240, 0, 1)
        if p < 1:
            bild.figur(round(33 - 33 * p), round(7 - 6 * math.sin(p * math.pi)), AUF if f // 4 % 2 else AB, FARBEN)


bilder = szene("schneefeld", [
    fig("hase", P(128, 72, **L), P(152, 53, haltung="maennchen", **L), P(162, 50, haltung="maennchen", bewegung="wackeln", **L), P(WARM, 50, haltung="maennchen", **L), P(254, 50))],
    [eff("frage", 66, 22, 30, 8), eff("funken", FRIERT, 14, 38, 6), eff("rauch", UNTEN, 16, 38, 11), eff("frage", 146, 16, 52, 0), eff("herz", 166, 22, 46, 4), eff("stern", WARM, 16, 32, 4), eff("herz", WEG + 10, 26, 46, 2)], wetter="schnee", hinten=hinten, extra=extra)
