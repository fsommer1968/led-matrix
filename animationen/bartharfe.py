"""Dem Weihnachtsmann ist auf der langen Fahrt der Bart zu lauter Eissträhnen gefroren, die Maus zupft vorsichtig an einer, da klingt sie. Sie spielt auf dem Bart wie auf einer Harfe, bis er lachen muss und der Bart wieder weich und wollig ist."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, weich
from _form import mal, strich
from _gesichter import KOPF, KOPFF, muetze
from _gestalten import maus
from _raffen import gerafft
from _stell import zu

NAME = "bartharfe"
TITEL = "Die Bartharfe"
MODELL = "Opus 5.6"

NACHT = (30, 40, 124)
CX = 22                                                 # Mitte des großen Gesichts
SAITEN = 8
EIS, EIS_H = (120, 200, 255), (225, 245, 255)
FARBEN = ((255, 70, 80), (255, 150, 50), (255, 225, 60), (90, 225, 110), (70, 200, 255), (110, 130, 255), (200, 110, 255), (255, 120, 200))
LANG = (4, 5, 5, 5, 5, 5, 5, 4)                         # Länge der Strähnen
KOMMT, ENDE = 26, 254
# (Bild, Saite): erst zaghaft, dann ein Lied
ZUPF = ((52, 7), (74, 6), (88, 4)) + tuple((100 + 5 * k, s) for k, s in enumerate((7, 5, 3, 1, 0, 2, 4, 6, 7, 6, 5, 4, 3, 2, 1, 0)))
LACHT, WEICH, HOPS = 186, 200, 216


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)


def saite_x(n):
    return CX - 7 + 2 * n


def noten(bild, f):
    """Von jeder gezupften Strähne steigt eine Note in ihrer Farbe auf und fliegt nach rechts davon."""
    for t, s in ZUPF:
        u = f - t
        if 0 <= u < 26:
            x = 36 + 0.9 * u + (s % 3)
            y = 9 - u * 0.36 + 1.2 * math.sin(u * 0.5 + s)
            if y < 1 or x > 62:
                continue
            c = FARBEN[s]
            bild.rechteck(round(x), round(y) + 2, 2, 2, c)
            bild.rechteck(round(x) + 1, round(y), 1, 3, c)
            bild.setze(round(x) + 2, round(y), c)


def extra(bild, f, leer):
    lacht = f >= LACHT
    weiches = weich(f, WEICH, WEICH + 10)
    dy = (f // 3) % 2 if LACHT <= f < WEICH + 4 else 0
    # das Gesicht
    z = list(KOPF[:7])
    if lacht:
        z[3], z[2] = "..hhkhkhhhkhkhh..", "..hhhkhhhhhkhhh.."
        z[6] = "wwwwwwmmmmmwwwwww"
    elif ZUPF[0][0] <= f < ZUPF[0][0] + 16:             # staunt
        z[2], z[3] = "..hhwwwhhhwwwhh..", "..hhwkwhhhwkwhh.."
    elif zu(f, 58, 30):
        z[3] = "..hhkkhnnnhkkhh.."
    oben = 3 + dy
    farben = dict(KOPFF)
    mal(bild, CX + 0.5, oben + 5, z[:1] + z[2:], farben)
    muetze(bild, CX, oben, 13, 4 if oben < 5 else 5, (225, 35, 50))
    # gefrorene Strähnen: Eis, das in der Farbe des Tons aufleuchtet und schwingt
    if weiches < 1:
        for n in range(SAITEN):
            x, c, dx = saite_x(n), EIS, 0
            for t, s in ZUPF:
                if s == n and 0 <= f - t < 10:
                    c, dx = FARBEN[n], (1 if (f // 2) % 2 else 0) if f - t < 8 else 0
            for k in range(LANG[n] - (0 if not dy else 1)):
                bild.setze(x + (dx if 1 <= k < LANG[n] - 1 else 0), oben + 6 + k, EIS_H if k == 0 else c)
    if weiches > 0:                                     # wieder weich und wollig
        for k, h in enumerate((8, 8, 8, 7, 5)):
            if oben + 6 + k < 14:
                hh = round(h * weiches)
                bild.rechteck(CX - hh, oben + 6 + k, 2 * hh + 1, 1, (250, 250, 255))
        for a, b in ((-5, 1), (5, 1), (-2, 3), (3, 3)):
            bild.setze(CX + a, oben + 6 + b, (196, 206, 240))
        if f < WEICH + 24:                              # das Eis springt ab
            u = f - WEICH
            for k in range(10):
                w = k * math.pi / 5
                bild.setze(CX + (6 + u * 0.7) * math.cos(w) * 1.3, 11 + (3 + u * 0.4) * math.sin(w), EIS_H)
    # die Maus mit ihrem Stöckchen
    mx = 72 - 32 * weich(f, 6, KOMMT) - 4 * weich(f, 84, 96)
    geht = f < KOMMT
    hopp = huepft(f, 3, 8) if f >= HOPS else (1 if geht and (f // 4) % 2 else 0)
    maus(bild, mx, 13 - hopp, f, links=True)
    if f < LACHT + 6:
        spitze_x, spitze_y = mx - 6, 8                  # Ruhelage
        for (t, s), naechste in zip(ZUPF, ZUPF[1:] + ((999, 0),)):
            if t - 6 <= f:
                ziel = saite_x(s) + 1
                a = weich(f, t - 5, t)
                spitze_x, spitze_y = spitze_x + (ziel - spitze_x) * a, spitze_y + (10 - spitze_y) * a
        strich(bild, [(mx - 3, 11), (spitze_x, spitze_y if f < ZUPF[0][0] else 10)], (255, 215, 90))
        bild.rechteck(round(spitze_x) - 1, round(spitze_y if f < ZUPF[0][0] else 10) - 1, 2, 2, (255, 120, 60))
    noten(bild, f)


bilder = gerafft(szene("kammer", [], [eff("frage", 30, 16, 40, 1), eff("ausruf", ZUPF[0][0] + 2, 14, 6, 1), eff("herz", HOPS + 4, 26, 50, 5)], ende=ENDE, hinten=hinten, extra=extra), 236)
