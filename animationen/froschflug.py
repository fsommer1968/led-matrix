"""Der frierende Frosch will in den Süden, da nehmen zwei Wildgänse einen Stock zwischen die Schnäbel, und er hält sich mit dem Maul daran fest. Doch als ihm von unten der Hase winkt, will er grüßen, macht das Maul auf und plumpst genau auf dessen Schlitten."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import weich
from _figurinen import hase
from _form import mal
from _raffen import gerafft
from _schwenk import Blick, flaeche

NAME = "froschflug"
TITEL = "Der Frosch fliegt mit"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCH_D, WOLKE = (30, 60, 150), (230, 238, 255), (140, 160, 215), (96, 130, 215)
# Gans im Flug, schaut nach rechts: Flügel oben, Flügel unten
GANS = (["...gg.....", "...ggg....", "....ggg..w", ".ggggggwwo", "..gwwww..."], ["..........", "..........", "........ww", ".gggggwwwo", "..ggwww...", "..ggg.....", "..gg......"])
STEHT = ["......ww.", "......wwo", "......w..", ".gggggw..", "gggggww..", ".gwwww...", "...o.o..."]
GF = {"g": (176, 184, 210), "w": (250, 250, 255), "o": (255, 150, 40)}
HAENGT = ["..m...", ".gggg.", "wkggwk", "gggggg", ".hhhh.", ".g..g.", "g....g"]
SITZT = [".wk.wk.", "ggggggg", "gmmmmmg", ".hhhhh.", "gg.g.gg"]
FF = {"g": (70, 205, 80), "h": (190, 240, 130), "w": (255, 255, 255), "k": (16, 24, 30), "m": (200, 50, 70)}
STOCK, KUFE = (214, 142, 84), (240, 60, 70)
KOMMEN, GREIFT, HEBT, OBEN, HASE_T, RUFT, LANDET, ENDE = 28, 58, 68, 92, 126, 142, 156, 244
FX = 30                                                 # der Frosch wartet hier
HX = 130                                                # hier steht der Hase mit dem Schlitten


def hinten(bild, f, leer):
    flaeche(leer, HIMMEL)
    bild.rechteck(0, 0, 64, 16, HIMMEL)


def extra(bild, f, leer):
    # die Kamera fliegt mit
    flug = 0 if f < HEBT + 8 else (f - HEBT - 8) * 1.32
    blick = min(flug, HX - 40)
    b = Blick(bild, blick)
    for x0, y in ((16, 2), (62, 5), (104, 1), (150, 4)):    # Wolken ziehen langsamer
        x = x0 + blick * 0.45
        b.rechteck(round(x), y, 9, 2, WOLKE)
        b.rechteck(round(x) + 2, y - 1, 5, 1, WOLKE)
    for x in range(round(blick) - 1, round(blick) + 66):
        b.setze(x, 14, SCHNEE)
        b.setze(x, 15, SCH_D)
    for x in (58, 78, 100):                             # kleine Tannen unterwegs
        for k in range(4):
            b.rechteck(x - k // 2 - (k > 0), 10 + k, 1 + 2 * (k // 2 + (k > 0)), 1, (20, 130, 80))
        b.setze(x, 10, SCHNEE)
    # Hase mit Schlitten, er winkt
    if f >= OBEN:
        rutscht = 26 * weich(f, LANDET + 34, ENDE - 6)
        sx = HX + rutscht
        b.rechteck(round(sx) - 9, 12, 17, 1, (255, 190, 70))
        b.rechteck(round(sx) - 9, 13, 18, 1, KUFE)
        b.setze(round(sx) + 9, 12, KUFE)
        winkt = HASE_T - 12 <= f < LANDET
        y = 11 - ((f // 6) % 2 if winkt else 0) - (2 if LANDET <= f < LANDET + 6 else 0)
        hase(b, sx + 4, y, f, froh=f > LANDET + 20)
        if winkt:                                       # hochgereckte Pfote
            b.rechteck(round(sx) + 7, y - 4 - (f // 6) % 2, 1, 3, (246, 246, 255))
    # die beiden Gänse mit dem Stock
    gy = 12 if f < HEBT else 12 - 7 * weich(f, HEBT, OBEN)
    gx = FX + flug
    if f >= RUFT:                                       # ohne ihn sind sie auf einmal ganz leicht
        gy -= (f - RUFT) * 0.45
    if f < HEBT:
        for n, s in ((0, -11), (1, 11)):
            hopp = (f // 4) % 2 if f < KOMMEN + 16 else 0
            if f >= KOMMEN - 14:
                mal(b, gx + s + (1 if n else -1) * 46 * (1 - weich(f, KOMMEN - 14, KOMMEN + 16)) - (1 if n == 0 else -1), 13 - hopp, STEHT, GF, links=n == 1)
        if f >= KOMMEN + 16:
            b.rechteck(FX - 7, 8, 16, 1, STOCK)
    else:
        b.rechteck(round(gx) - 9, round(gy) - 3, 25, 1, STOCK)
        for n, s in ((0, -13), (1, 13)):
            schlag = (f // 6 + n) % 2
            mal(b, gx + s - 2, round(gy) - 7 + (7 if schlag else 5), GANS[schlag], GF)
    # der Frosch
    zittert = (f // 2) % 2 if f < KOMMEN + 6 else 0
    if f < GREIFT:
        z = list(SITZT)
        if f % 50 in (20, 21, 22):
            z[0] = ".gg.gg."
        z[2] = "ggmmmgg"
        mal(b, FX + zittert, 13 - (2 * (f // 5 % 2) if KOMMEN + 20 < f < GREIFT - 4 else 0), z, FF)
        if f < KOMMEN and (f // 8) % 2:
            b.setze(FX + 6, 8, (200, 215, 255))
            b.setze(FX + 7, 7, (200, 215, 255))
    elif f < RUFT:                                      # hängt mit dem Maul am Stock
        unten = 14 if f < HEBT else round(gy) + 3
        w = round(math.sin(f * 0.25)) if f > HEBT else 0
        z = list(HAENGT)
        z[5], z[6] = (z[5], z[6]) if w == 0 else (".gg...", "g.g...") if w < 0 else ("...gg.", "...g.g")
        mal(b, (gx if f >= HEBT else FX) + 0.5, min(13, unten) if f >= HEBT else 13, z[:7] if f >= HEBT else z[:6], FF)
    elif f < LANDET:                                    # Quak! Und schon fällt er
        p = (f - RUFT) / (LANDET - RUFT)
        x0 = FX + (RUFT - HEBT - 8) * 1.32
        z = list(SITZT)
        z[1] = "ggmmmgg"
        mal(b, x0 + (HX - 5 - x0) * p, 8 + 3 * p * p, z, FF)
    else:
        rutscht = 26 * weich(f, LANDET + 34, ENDE - 6)
        z = list(SITZT)
        if f < LANDET + 16:
            z = ["wk...wk", "ggggggg", "gmmmmmg"] if f < LANDET + 5 else z
        mal(b, HX - 5 + rutscht, 11 - (1 if LANDET + 5 <= f < LANDET + 9 else 0), z, FF)
        if f >= LANDET + 14:
            herz(b, round(HX + rutscht) - 1, 0 + (f // 12) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 220)
