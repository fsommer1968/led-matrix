"""Die Maus faltet einen Bogen Goldpapier, erst wird daraus ein Hut, dann ein Schiff und zuletzt ein Vogel. Der schlägt mit den Flügeln, fliegt einmal durch die Stube und setzt sich als Spitze auf den Christbaum."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import kugel
from _form import glanz, tannenbaum
from _gestalten import maus
from _raffen import gerafft
from _stell import zimmer

NAME = "faltvogel"
TITEL = "Der Faltvogel"
MODELL = "Opus 5.6"

WAND = (56, 24, 92)
BOGEN = ["aaaaaaaaaaa", "aaaaaaaaaab", "aaaaaaaaaaa", "baaaaaaaaaa", "aaaaaaaaaaa", "aaaaaaaaaab", "aaaaaaaaaaa", "aaaaaaaaaaa", "aabaaaaaaaa"]
HUT = [".......c.......", "......cab......", ".....caabb.....", "....caaabbb....", "...caaaabbbb...", "..caaaaabbbbb..", ".caaaaaabbbbbb.", "ddddddddddddddd"]
SCHIFF = [".......c.......", "......cab......", "c....caabb....d", "ac..caaabbb..dd", "aacccccccccccdd", ".aaaaaaaaaaadd.", "..aaaaaaaaadd..", "...aaaaaaadd..."]
VOGEL1 = ["...cc..........", "...ccc.........", "....caa........", "d...caaa..aa...", "dd...aaaaaaakaa", ".ddbbbbbbbaa...", "..dbbbbbbb.....", "....bbbbb......"]
VOGEL2 = ["d.........aa...", "dd...bbbbaakaa.", ".ddbbbbbbbaa...", "..dcaaabbb.....", "...caaabb......", "..caa..........", "..cc..........."]
SITZT = ["d......aa..", "dd.ccaaakaa", ".dccaabbb..", "..dbbbbb...", "....bb....."]
PF = {"a": (255, 205, 50), "b": (225, 140, 25), "c": (255, 245, 170), "d": (170, 95, 20), "k": (40, 20, 40)}
KUGELN = ((50, 7, (240, 40, 60)), (54, 9, (70, 160, 255)), (48, 11, (255, 90, 190)), (56, 12, (240, 40, 60)), (52, 12, (70, 160, 255)))
BX, PX = 52, 28                                         # Baum und Falttisch
F1, HUT_AUF, HUT_AB, F2, FAEHRT, F3, FLIEGT, SITZ, ENDE = 22, 44, 66, 76, 92, 124, 146, 206, 254


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(160, 92, 48), dunkel=(98, 52, 28))


def knick(f, t):
    """Beim Falten klappt das Papier zusammen: Breite 1 → 0,15 → 1."""
    return abs(1 - 2 * min(1, max(0, (f - t) / 12))) * 0.85 + 0.15


def papier(bild, x, y, zeilen, breit=1.0):
    """Papierfigur, waagrecht auf breit gestaucht; Mitte x, unterste Zeile y."""
    n = len(zeilen[0])
    w = max(1, round(n * breit))
    for dy, z in enumerate(zeilen):
        for k in range(w):
            c = z[min(n - 1, int((k + 0.5) * n / w))]
            if c != ".":
                bild.setze(round(x - w / 2) + k, round(y) - len(zeilen) + 1 + dy, PF[c])


def extra(bild, f, leer):
    tannenbaum(bild, BX, 5, 12)
    for x, y, c in KUGELN:
        kugel(bild, x, y, c, kappe=False) if y < 12 else bild.rechteck(x - 1, y - 1, 2, 2, c)
    # wohin die Maus gerade gehört
    mx, my, faltet = 16 - 12 * (1 - weich(f, 0, 14)), 13, False
    for t in (F1, F2, F3):
        if t - 4 <= f < t + 14:
            faltet = True
    if faltet:
        my -= huepft(f, 2, 6)
        mx += 1
    if f < F1 + 6:                                      # der glatte Bogen
        papier(bild, PX, 13, BOGEN, knick(f, F1))
        maus(bild, mx, my, f)
    elif f < F2 + 6:                                    # der Hut – viel zu groß für die Maus
        hebt = weich(f, HUT_AUF - 8, HUT_AUF) * (1 - weich(f, HUT_AB, HUT_AB + 6))
        x = PX - 11 * weich(f, HUT_AUF - 8, HUT_AUF) + 11 * weich(f, HUT_AB, HUT_AB + 8)
        y = 13
        if HUT_AUF <= f < HUT_AB:
            wackelt = f < HUT_AB - 6
            x += round(1.2 * math.sin(f * 0.7)) if wackelt else 0
        else:
            y = 13 - 6 * math.sin(math.pi * weich(f, HUT_AUF - 8, HUT_AUF)) - 6 * math.sin(math.pi * weich(f, HUT_AB, HUT_AB + 8))
        maus(bild, mx, my, f)
        papier(bild, x, y, HUT, max(knick(f, F1), 0) if f < F1 + 13 else knick(f, F2) if f >= F2 else 1)
    elif f < F3 + 6:                                    # das Schiff, sie schaukelt darin
        faehrt = weich(f, FAEHRT, FAEHRT + 8) * (1 - weich(f, F3 - 12, F3 - 4))
        wiegt = round(2 * math.sin((f - FAEHRT) * 0.35)) if FAEHRT + 6 <= f < F3 - 12 else 0
        if faehrt > 0:
            maus(bild, mx + (PX - 3 - mx) * faehrt + wiegt, 13 - 5 * faehrt - 3 * math.sin(math.pi * faehrt), f)
        else:
            maus(bild, mx, my, f)
        papier(bild, PX + wiegt, 13, SCHIFF, knick(f, F2) if f < F2 + 13 else knick(f, F3) if f >= F3 else 1)
    else:
        fl = VOGEL1 if (f // 4) % 2 else VOGEL2
        froh = f >= SITZ
        maus(bild, mx, my - (huepft(f, 3, 8) if froh else 0), f)
        if f < FLIEGT:                                  # er reckt sich
            papier(bild, PX, 13 if fl is VOGEL1 else 13, fl, knick(f, F3) if f < F3 + 13 else 1)
        elif f < SITZ:                                  # eine Runde durch die Stube
            p = (f - FLIEGT) / (SITZ - FLIEGT)
            w = [(0, PX, 13), (0.16, 34, 9), (0.32, 24, 7), (0.5, 10, 7), (0.66, 18, 8), (0.84, 38, 7), (1, BX, 5)]
            for (p0, x0, y0), (p1, x1, y1) in zip(w, w[1:]):
                if p <= p1:
                    q = (p - p0) / (p1 - p0)
                    x, y = x0 + (x1 - x0) * q, y0 + (y1 - y0) * q
                    links = x1 < x0
                    break
            z = [r[::-1] for r in fl] if links else fl
            papier(bild, x, y + math.sin(f * 0.4), z)
        else:
            papier(bild, BX, 5, SITZT)
            for x, y in ((45, 3), (59, 2), (47, 0)):
                glanz(bild, f, x, y, (255, 245, 180))


bilder = gerafft(szene("kammer", [], [eff("frage", HUT_AUF + 4, 14, 6, 1), eff("ausruf", FLIEGT, 14, 16, 1), eff("herz", SITZ + 6, 24, 24, 4)], ende=ENDE, hinten=hinten, extra=extra), 240)
