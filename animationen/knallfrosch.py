"""Der große Frosch hüpft durch den Schnee, und bei jedem Satz knallt es unter ihm bunt, der kleine Frosch hüpft hinterher, doch unter ihm macht es nur pff. Traurig setzt er sich hin, bekommt Schluckauf, und der wird das allergrößte Feuerwerk."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import SCHATTEN, SCHNEE, draussen, weich
from _form import mal, oval
from _raffen import gerafft
from _strahlen import strahlen

NAME = "knallfrosch"
TITEL = "Der kleine Knallfrosch"
MODELL = "Opus 5.6"

NACHT = (18, 22, 88)
GROSS = [".ww...ww..", ".wk...wk..", "ggggggggg.", "ggggggggg.", "grrrrrrrg.", "gghhhhhgg.", ".ghhhhhg..", "ggg...ggg."]
SPRUNG = [".....ww.ww", "....gwkgwk", "...ggggggg", "..gggrrrrg", ".ggghhhhg.", "gg.ghhh...", "g..gg.g...", "...g..g..."]
KLEIN = [".w.w..", "gkgkg.", "ggggg.", "ghhhg.", "gg.gg."]
KSPRUNG = ["...w.w", "..gkgk", ".ggggg", "gghhg.", "g.g.g."]
TRAURIG = ["......", ".g.g..", "gkgkg.", "ggmgg.", "gg.gg."]
F1 = {"g": (60, 205, 80), "h": (190, 240, 130), "w": (255, 255, 255), "k": (16, 24, 40), "r": (220, 60, 80)}
F2 = {"g": (150, 235, 70), "h": (225, 250, 160), "w": (255, 255, 255), "k": (16, 24, 40), "m": (50, 110, 40)}
FARBEN = (((255, 215, 70), (255, 80, 120)), ((120, 235, 255), (90, 130, 255)), ((255, 130, 220), (255, 240, 200)), ((140, 240, 140), (255, 215, 70)))
# große Sätze: (Absprung, von, nach)
SAETZE = ((6, -8, 12), (26, 12, 32), (46, 32, 52))
KSAETZE = ((66, -6, 5), (82, 5, 15), (98, 15, 25))
TRAURIG_T, HICK1, HICK2, KNALL, ENDE = 116, 142, 158, 176, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT)
    for b in (bild, leer):
        for x, y in ((9, 3), (24, 1), (44, 2), (59, 5)):
            b.setze(x, y, (150, 155, 215))


def extra(bild, f, leer):
    # die Knaller unter dem großen
    for n, (t, a, b) in enumerate(SAETZE):
        strahlen(bild, f, t + 13, b, 9, FARBEN[n], 6, NACHT, 26)
    # das allergrößte Feuerwerk
    if f >= KNALL:
        for n, (dt, x, y, r) in enumerate(((0, 25, 5, 9), (8, 9, 5, 6), (14, 41, 4, 6), (24, 25, 5, 8), (34, 57, 5, 5), (36, 10, 5, 6), (46, 38, 5, 7))):
            strahlen(bild, f, KNALL + dt, x, y, FARBEN[n % 4], r, NACHT, 32)
    bild.rechteck(0, 14, 64, 1, SCHNEE)                 # die Strahlen enden am Schnee
    bild.rechteck(0, 15, 64, 1, SCHATTEN)
    # der große Frosch
    x, y, z, links = -20, 13, GROSS, False
    for t, a, b in SAETZE:
        if t <= f < t + 13:
            p = (f - t) / 13
            x, y, z = a + (b - a) * p, 13 - 5 * math.sin(math.pi * p), SPRUNG
        elif f >= t + 13:
            x, y, z = b, 13, GROSS
    links = f > SAETZE[-1][0] + 20
    if any(t + 13 <= f < t + 17 for t, _, _ in SAETZE):
        y = 12
    z = list(z)
    if f % 54 in (30, 31, 32) and z[1] == GROSS[1]:
        z[0], z[1] = ".gg...gg..", ".gk...gk.."
    if f >= KNALL:                                      # ihm bleibt der Mund offen, er plumpst um
        z = [".ww...ww..", ".wk...wk..", "ggggggggg.", "grrrrrrrg.", "grrrrrrrg.", "gghhhhhgg.", ".ghhhhhg..", "ggg...ggg."]
        y = 13 - (2 * math.sin(math.pi * (f - KNALL) / 8) if f < KNALL + 8 else 0) - (round(1.5 * abs(math.sin(f * math.pi / 9))) if f > KNALL + 24 else 0)
    mal(bild, x, y, z, F1, links)
    # der kleine
    if f >= KSAETZE[0][0]:
        x, y, z = 25, 13, KLEIN
        for t, a, b in reversed(KSAETZE):
            if f >= t:
                p = min(1, (f - t) / 10)
                x, y = a + (b - a) * p, 13 - 3.5 * math.sin(math.pi * p)
                z = KSPRUNG if p < 1 else KLEIN
                u = f - t - 10
                if 0 <= u < 16:                         # pff: nur ein graues Wölkchen
                    c = (170, 176, 215) if u < 9 else (96, 102, 160)
                    for q in (-1, 1):
                        wx = b + q * (4 + u / 5)
                        bild.rechteck(round(wx) - 1, 12 - u // 5, 3, 2, c)
                        bild.setze(wx, 11 - u // 5, c)
                break
        z = list(z)
        if TRAURIG_T <= f < HICK1:
            z = TRAURIG
            if (f - TRAURIG_T) % 13 < 9:
                bild.setze(28, 10 + (f - TRAURIG_T) % 13 // 3, (150, 220, 255))
        for t in (HICK1, HICK2):                        # hicks, ein paar Funken springen heraus
            if t <= f < t + 9:
                y = 13 - 2 * math.sin(math.pi * (f - t) / 9)
                for k in range(3 if t == HICK1 else 6):
                    w = -math.pi / 2 + (k - (1 if t == HICK1 else 2.5)) * 0.5
                    q = 3 + (f - t) * (0.5 if t == HICK1 else 0.8)
                    bild.setze(25 + q * math.cos(w), 8 + q * math.sin(w), FARBEN[k % 4][0])
                ausruf(bild, 33, 3)
        if HICK2 + 9 <= f < KNALL:                      # er bläht sich auf
            d = weich(f, HICK2 + 9, KNALL)
            wx, r = 25 + (f // 2) % 2, 2.6 + 2 * d
            oval(bild, wx, 13.4 - r, r, r, F2["g"])
            oval(bild, wx, 13.6 - r * 0.7, r * 0.6, r * 0.5, F2["h"])
            for q in (-2, 1):                           # Glupschaugen obenauf
                bild.rechteck(wx + q, round(13.4 - 2 * r) - 1, 2, 1, F2["w"])
                bild.rechteck(wx + q, round(13.4 - 2 * r), 2, 1, F2["w"])
                bild.setze(wx + q + (q < 0), round(13.4 - 2 * r), F2["k"])
        else:
            if f >= KNALL:
                y = 13 - round(3 * abs(math.sin((f - KNALL) * math.pi / 10)))
                z = [".w.w..", "gkgkg.", "gmmmg.", "ghhhg.", "gg.gg."]
            mal(bild, x, y, z, F2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 236)
