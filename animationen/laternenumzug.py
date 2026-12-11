"""Kinder ziehen mit bunten Laternen durch den Schnee. Ein Windstoß bläst die letzte aus – da gibt das Kind davor ihr Licht weiter."""
import math

import baukasten as bk
from basis import mischen
from szene import L, P, R, eff, fig, szene

NAME = "laternenumzug"
TITEL = "Der Laternenumzug"
MODELL = "Opus 5.5"

AUS, AN = 100, 140
ZUG = [("kind_gelb", (255, 30, 30)), ("kind_rot", (0, 220, 90)), ("kind_pink", (255, 190, 0)), ("kind_rot", (0, 140, 255))]


def bahn(k):
    halt = 52 - 14 * k
    mitte = [P(116, halt, **L), P(150, halt, **R)] if k == 2 else []
    return fig(ZUG[k][0], P(4, halt - 62, **R), P(74, halt, **R), *mitte, P(162, halt, **R), P(236, halt + 72, **R))


KINDER = [bahn(k) for k in range(4)]


def extra(bild, f, leer):
    for k, kind in enumerate(KINDER):
        z = bk.zustand(kind, f, 13)
        if z is None:
            continue
        x, links, laeuft = round(z[0]), z[4], z[5]
        s = -1 if links else 1
        farbe = ZUG[k][1]
        aus = k == 3 and AUS <= f < AN
        schwung = 0
        if k == 3 and 84 <= f < AUS + 10:
            schwung = round(2 * math.sin(f * 0.9))
        elif laeuft:
            schwung = round(0.8 * math.sin(f * 0.5 + k))
        bild.linie(x + s * 2, 10, x + s * 5, 6, (110, 60, 15))
        lx = x + s * 6 + schwung
        hell = (45, 48, 62) if aus else farbe
        kern = (45, 48, 62) if aus else mischen(farbe, (255, 255, 255), 0.6)
        bild.rechteck(lx - 1, 7, 3, 4, hell)
        bild.rechteck(lx, 8, 1, 2, kern)
        bild.setze(lx, 6, (110, 110, 120))
        if not aus:                             # Widerschein im Schnee
            for dx in range(-2, 3):
                for y in (14,):
                    if 0 <= lx + dx < 64:
                        bild.px[y][lx + dx] = mischen(bild.px[y][lx + dx], farbe, 0.6 if abs(dx) < 2 else 0.25)
    if 82 <= f < 108:                           # Windstoß
        for k in range(4):
            wx = 40 - (f - 82) * 3 + k * 9
            bild.rechteck(wx, 2 + k * 3, 6, 1, (90, 110, 170))
    if 130 <= f < AN:                           # der Funke springt über
        bild.rechteck(17, 7 - (f // 2 % 2), 2, 2, (255, 230, 120))


bilder = szene("schneefeld", KINDER,
    [eff("ausruf", AUS + 2, 16, 9, 1), eff("herz", AN + 2, 26, 12, 3), eff("note", 174, 24, 34, 2)],
    ende=230, extra=extra)
