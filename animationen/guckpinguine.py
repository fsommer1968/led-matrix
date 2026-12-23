"""Vier Pinguine schauen einem Flugzeug nach, das über sie hinwegfliegt, sie lehnen sich weiter und weiter zurück und fallen alle vier auf den Rücken, beim nächsten Flugzeug geht es ihnen genauso. Doch beim dritten Mal liegen sie schon in vier Liegestühlen bereit und winken hinauf."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import weich
from _form import mal
from _manege import herzen
from _raffen import gerafft
from _stell import zu
from _werkbank import gedreht

NAME = "guckpinguine"
TITEL = "Pinguine schauen dem Flugzeug nach"
MODELL = "Opus 5.6"

HIMMEL, EIS, EIS_D = (64, 130, 226), (244, 250, 255), (150, 190, 246)
PING = [".kkk..", "kkkkk.", "kwkwoo", "kwwwk.", "kwwwwk", "kwwwwk", ".wwww.", ".oo.oo"]
PF = {"k": (40, 44, 100), "w": (255, 255, 255), "o": (255, 150, 30)}
FLUG = ["r.......wwww......", "rrwwwwwwwwwwwww...", "rwwwwkwkwkwkwwccw.", ".wwwwwwwwwwwwwwwww", ".......aaaa......."]
FF = {"r": (240, 50, 70), "w": (255, 255, 255), "k": (40, 60, 130), "c": (90, 200, 255), "a": (190, 206, 240)}
LIEGE = ["y........", "ry.......", ".ry......", "..yryryry", "..n.....n"]
LF = {"r": (240, 60, 80), "y": (255, 220, 90), "n": (190, 120, 80)}
RUECKEN = ["..oo.....o.", ".kkww...wo.", "kkwkwwwwwwo", "kkkwwwwwwwo", ".kkkkkkkkk."]    # auf dem Rücken, die Füße rechts
ORTE = (9, 23, 37, 51)
# Beginn der drei Überflüge
F1, F2, F3 = 14, 86, 178
DAUER, STUEHLE, ENDE = 46, 146, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        b.rechteck(0, 13, 64, 1, EIS)
        b.rechteck(0, 14, 64, 2, EIS_D)


def neigung(f, k):
    """0 = steht, 1 = liegt auf dem Rücken; erst lehnt er sich zurück, dann kippt er, dann rappelt er sich auf."""
    for start in (F1, F2):
        u = f - start - 2 * k
        if 6 <= u < 34:
            return 0.32 * weich(u, 6, 32)
        if 34 <= u < 40:
            return 0.32 + 0.68 * ((u - 34) / 6) ** 1.6
        if 40 <= u < 56:
            return 1.0
        if 56 <= u < 62:
            return 1 - (u - 56) / 6
    return 0


def liegt(b, x, f, k):
    """Pinguin im Liegestuhl, schaut hinauf und winkt."""
    mal(b, x, 13, LIEGE, LF)
    z = ["..kkk....", ".kwkwo...", ".kwwwkk..", "..kwwwwoo", "...wwww.o"]
    if zu(f, 50, 9 + 9 * k):
        z[1] = ".kkkwo..."
    mal(b, x, 10, z, PF)
    if f > F3:                                          # eine Flosse winkt
        h = (f // 5 + k) % 2
        b.rechteck(round(x) + 1 + h, 6 - h, 1, 3, PF["k"])
    b.rechteck(round(x) - 3, 7, 3, 1, (20, 14, 40))     # Sonnenbrille


def extra(bild, f, leer):
    if f < STUEHLE:
        for k, x in enumerate(ORTE):
            p = neigung(f, k)
            z = list(PING)
            if zu(f, 50, 8 + 9 * k):
                z[2] = "kwwwoo"
            if p == 0:
                mal(bild, x + 2, 12, z, PF)
            elif p >= 1:                                # plumps, da liegen sie und sehen Sternchen
                z = list(RUECKEN)
                if (f // 5 + k) % 3 == 0:
                    z[2] = "kkwwwwwwwwo"
                mal(bild, x - 1.5, 12, z, PF)
                bild.setze(x - 7 + (f // 4 + k) % 3 * 2, 5 + (f // 4 + k) % 2, (255, 230, 90))
            else:                                       # um die Füße nach hinten (links) gekippt
                w = p * math.pi / 2
                cx = x + 2 - 4.0 * math.sin(w)
                cy = 12 - 3.5 * math.cos(w) - 2.0 * math.sin(w)
                gedreht(bild, cx, cy, z, PF, -w)
    else:
        for k, x in enumerate(ORTE):
            p = min(1, max(0, (f - STUEHLE - 5 * k) / 10))
            if p < 1:
                if p == 0:
                    mal(bild, x + 2, 12, PING, PF)
                else:
                    mal(bild, x, -2 + 15 * p, LIEGE, LF)
                    mal(bild, x + 2, 12 - 5 * math.sin(p * math.pi), PING, PF)
            else:
                liegt(bild, x, f, k)
        if STUEHLE - 6 <= f < STUEHLE + 8:
            ausruf(bild, 32, 1)
    # das Flugzeug, von rechts nach links über sie hinweg
    for start in (F1, F2, F3):
        u = f - start
        if 0 <= u < DAUER + 10:
            x = 74 - 88 * u / DAUER
            mal(bild, x, 4, FLUG, FF, True)
            for q in range(4):
                bild.rechteck(round(x) + 11 + 4 * q, 2, 2, 1, (214, 232, 255))
    if f > F3 + 40:
        herzen(bild, f, F3 + 40, ((16, 4), (30, 4), (44, 4)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
