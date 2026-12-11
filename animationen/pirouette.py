"""Die Eiskunstläuferin dreht sich immer schneller, bis das Eis sprüht. Danach ist ihr schwindlig, und sie sitzt auf dem Po."""
import math

from basis import GELB, WEISS
from szene import L, P, R, eff, fig, szene, zwischen

NAME = "pirouette"
TITEL = "Die Pirouette"
MODELL = "Opus 5.5"

GLEITET = ["....bb...", "....hhk..", "....hhh..", "pppppp...", "....pppph", "..pppp...", ".ppppp...", "hh..h....", "h...h....", "w...ww..."]
VORN = ["...h.h...", "...h.h...", "...bbb...", "...khk...", "...hhh...", "...ppp...", "...ppp...", "..ppppp..", "...h.h...", "...w.w..."]
SEITE = ["....h....", "....h....", "...bb....", "...hhk...", "...hh....", "...pp....", "...pp....", "..pppp...", "...hh....", "...ww...."]
HINTEN = ["...h.h...", "...h.h...", "...bbb...", "...bbb...", "...bbb...", "...ppp...", "...ppp...", "..ppppp..", "...h.h...", "...w.w..."]
SITZT = ["...bbb...", "...khk...", "...hhh...", ".hppppph.", "...ppp...", "..ppppp..", "..hhhhhww"]
KNICKS = ["...bbb...", "...khk...", "...hhh...", "hhpppppphh"[:9], "...ppp...", ".ppppppp.", "..ppppp..", "...h.h...", "...w.w..."]
FARBEN = {"b": (255, 170, 0), "h": (214, 173, 143), "k": (20, 10, 10), "p": (255, 40, 150), "w": WEISS}


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 13, 64, 3, (70, 130, 190))
        b.rechteck(0, 13, 64, 1, (150, 205, 245))
    if f > 10:                                  # Spur im Eis
        bild.rechteck(0, 14, round(min(32, max(0, zwischen(f, 6, 60, -8, 32)))), 1, (190, 225, 250))


def extra(bild, f, leer):
    if f < 60:
        x = zwischen(f, 6, 60, -8, 32)
        bild.figur(round(x) - 5, 3, GLEITET, FARBEN)
        return
    if f < 168:
        tempo = 7 if f < 78 else 4 if f < 96 else 2 if f < 116 else 1
        if f >= 154:
            tempo = 3
        k = f // tempo % 4
        bild.figur(28, 3, (VORN, SEITE, HINTEN, SEITE)[k], FARBEN, spiegeln=k == 3)
        if 96 <= f < 158:                       # das Eis sprüht
            for k in range(14):
                u = (f * 2 + k * 5) % 15
                s = -1 if k % 2 else 1
                bild.setze(32 + s * (2 + u), 13 - u * 0.5 + u * u * 0.04 - k % 3, WEISS if k % 3 else (140, 210, 255))
        return
    if f < 222:                                 # schwindlig
        wack = round(2 * math.sin(f / 2)) if f < 180 else 0
        if f < 180:
            bild.figur(28 + wack, 3, VORN, FARBEN)
        else:
            bild.figur(28, 7, SITZT, FARBEN)
            for k in range(3):
                w = f / 4 + k * 2.1
                bild.setze(32 + 5 * math.cos(w), 4 + 1.6 * math.sin(w), GELB)
        return
    bild.figur(28, 4 + (f // 8 % 2 if f < 246 else 0), KNICKS, FARBEN)


bilder = szene("schneefeld", [
    fig("pinguin", P(0, 8, y=12, **R), P(120, 8, y=12, haltung="jubelt", bewegung="huepfen", **R), P(168, 8, y=12, **R), P(224, 8, y=12, haltung="jubelt", bewegung="huepfen", **R), P(250, 8, y=12)),
    fig("pinguin_blau", P(0, 56, y=12, **L), P(120, 56, y=12, haltung="jubelt", bewegung="huepfen", **L), P(168, 56, y=12, **L), P(224, 56, y=12, haltung="jubelt", bewegung="huepfen", **L), P(250, 56, y=12))],
    [eff("ausruf", 182, 16, 8, 0), eff("ausruf", 184, 16, 56, 0), eff("herz", 228, 22, 20, 4), eff("herz", 232, 20, 44, 4)], ende=250, hinten=hinten, extra=extra)
