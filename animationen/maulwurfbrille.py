"""Der Maulwurf schaut aus seinem Hügel und sieht vom Feuerwerk nur große verschwommene Farbkleckse, und auch der graue Klecks daneben ist ihm ein Rätsel. Da setzt ihm die Maus eine Brille auf, und auf einmal ist jeder Funke gestochen scharf."""
import math

from basis import mischen
from szene import eff, szene
from _buehne import scheibe, weich
from _stell import stell

NAME = "maulwurfbrille"
TITEL = "Die Maulwurfsbrille"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN, NEBEL = (14, 20, 84), (232, 238, 255), (140, 158, 215), (120, 130, 190)
ERDE, ERDE_H = (140, 84, 44), (185, 120, 70)
M = {"m": (96, 92, 150), "d": (70, 66, 118), "n": (255, 130, 160), "k": (10, 10, 24), "w": (255, 255, 255), "h": (255, 170, 180)}
MAUL = ["...mmmmm...", "..mmmmmmm..", ".mmmmmmmmm.", ".mmmmmmmmm.", ".mmmmmmmmnn", ".mmmmmmmmnn", ".mmwwwwwmm.", ".mmwwwwwmm."]
MX = 5                                                  # linke Kante des Maulwurfs
BUNT = [(255, 70, 100), (255, 215, 60), (90, 235, 130), (90, 190, 255), (255, 120, 235), (255, 150, 50)]
SCHUESSE = [(8, 48, 5, 0), (24, 33, 5, 3), (42, 55, 4, 1), (62, 40, 5, 4), (84, 52, 5, 5),
            (108, 38, 5, 1), (120, 54, 5, 0), (134, 40, 4, 3), (148, 55, 4, 4), (160, 37, 5, 2), (174, 53, 5, 1)]
KLECKS, DA, SPRUNG, SCHARF, STAUNT, FREUT, ENDE = 42, 78, 92, 104, 110, 150, 204
PLATZ = 24                                              # hier steht die Maus


def hinten(bild, f, leer):
    unscharf = f < SCHARF
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        if unscharf or b is leer:                       # auch der Boden verschwimmt
            b.rechteck(0, 12, 64, 1, (50, 58, 126))
            b.rechteck(0, 13, 64, 1, NEBEL)
            b.rechteck(0, 14, 64, 2, (185, 196, 235))
        else:
            b.rechteck(0, 13, 64, 1, SCHNEE)
            b.rechteck(0, 14, 64, 2, SCHATTEN)


def feuerwerk(bild, f):
    for t, x, y, c in SCHUESSE:
        u = f - t
        if not 0 <= u < 28:
            continue
        farbe = BUNT[c]
        if f < SCHARF:                                  # nur ein weicher Klecks
            r = min(5.5, 1.5 + u * 0.4)
            hell = 1 if u < 18 else 0.6
            scheibe(bild, x, y, r, mischen(HIMMEL, farbe, 0.35 * hell))
            scheibe(bild, x, y, r - 1.6, mischen(HIMMEL, farbe, 0.6 * hell))
        else:                                           # jeder Funke einzeln
            r = min(6, 1 + u * 0.5)
            hell = 1 if u < 18 else 0.6 if u < 23 else 0.3
            for k in range(12):
                w = k * math.pi / 6 + t
                bild.setze(x + r * 1.1 * math.cos(w), y + r * 0.85 * math.sin(w), mischen(HIMMEL, farbe, hell))
                if u > 6 and k % 2:
                    bild.setze(x + r * 0.55 * math.cos(w), y + r * 0.45 * math.sin(w), mischen(HIMMEL, (255, 255, 255), hell))
            if u < 20:
                bild.setze(x, y, (255, 255, 255))


def huegel(bild):
    for k, (a, b) in enumerate(((3, 15), (1, 19), (0, 22), (0, 24))):
        bild.rechteck(a, 12 + k, b, 1, ERDE)
    for x, y in ((4, 13), (9, 14), (15, 13), (19, 15), (2, 15), (12, 12)):
        bild.setze(x, y, ERDE_H)


def maulwurf(bild, f):
    brille = f >= SPRUNG + 8
    huepft = 1 if f >= FREUT and (f // 6) % 2 else 0
    y = 4 - huepft
    if f < 10:
        y += round(6 * (1 - f / 10))
    bild.figur(MX, y, MAUL, M)
    if not brille:                                      # er kneift die Augen zusammen
        q = 1 if (f // 20) % 3 == 1 else 0
        bild.rechteck(MX + 4, y + 3 - q, 2, 1, M["k"])
        bild.rechteck(MX + 7, y + 3 - q, 2, 1, M["k"])
        bild.rechteck(MX + 6, y + 6, 3, 1, (150, 40, 70))
    else:
        for dx in (2, 6):                               # die Brille mit großen Gläsern
            bild.rechteck(MX + dx, y + 1, 4, 4, (255, 205, 50))
            bild.rechteck(MX + dx + 1, y + 2, 2, 2, (255, 255, 255))
            schaut_maus = STAUNT + 8 > f
            bild.setze(MX + dx + 2, y + (3 if schaut_maus or f % 40 > 30 else 2), M["k"])
        if f >= STAUNT:
            bild.rechteck(MX + 6, y + 6, 3, 2 if (f // 10) % 3 else 1, (150, 30, 60))
        else:
            bild.rechteck(MX + 6, y + 6, 3, 1, (150, 30, 60))
    huegel(bild)
    for hx in (MX - 2, MX + 10):                        # die großen rosa Hände auf dem Erdrand
        bild.rechteck(hx, 11, 3, 2, M["h"])
        bild.setze(hx + 1, 11, M["n"])


def maus(bild, f):
    if f < KLECKS:
        return
    x = 68 - (68 - PLATZ) * weich(f, KLECKS, DA)
    y = 13
    if SPRUNG <= f < SPRUNG + 8:
        y -= round(6 * math.sin(math.pi * (f - SPRUNG) / 8))
        x -= 4 * math.sin(math.pi * (f - SPRUNG) / 8)
    if f < SCHARF:                                      # ein grauer Klecks mit rosa Fleckchen
        w = (f // 5) % 2 if f < DA else 0
        scheibe(bild, x, y - 2.5 - w, 3.8, (96, 98, 140))
        scheibe(bild, x, y - 2.5 - w, 2.4, (150, 150, 175))
        bild.rechteck(round(x) - 1, round(y) - 6 - w, 2, 1, (190, 120, 160))
        if f < SPRUNG + 8:                              # er hält etwas Gelbes
            bild.rechteck(round(x) - 6, round(y) - 5 - w, 3, 2, (220, 180, 70))
    else:
        if f >= FREUT:
            y -= (f // 6 + 1) % 2
        stell(bild, "maeuschen", x, y, "steht", 0, STAUNT + 14 > f or f >= FREUT and (f // 20) % 2 == 0)


def extra(bild, f, leer):
    feuerwerk(bild, f)
    maulwurf(bild, f)
    maus(bild, f)
    if SCHARF - 4 <= f < SCHARF + 4:                    # blitz, alles wird klar
        for k in range(8):
            w = k * math.pi / 4
            r = 3 + (f - SCHARF + 4)
            bild.setze(MX + 6 + r * 1.3 * math.cos(w), 6 + r * math.sin(w), (255, 255, 255))


bilder = szene("kammer", [], [eff("frage", 22, 14, 22, 2), eff("frage", DA, 14, 20, 1), eff("herz", FREUT + 4, 26, 24, 3)], ende=ENDE, hinten=hinten, extra=extra)
