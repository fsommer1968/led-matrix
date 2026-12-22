"""Aus dem Eisloch schaut ein Haken mit einem leckeren Bonbon, der Pinguin schnappt zu und verschwindet, denn unten sitzt ein dicker Fisch mit Hut und Angel. Der misst ihn mit dem Zollstock, schüttelt den Kopf, viel zu klein, und wirft ihn wieder hinauf."""
import math

from szene import szene
from _buehne import huepft, weich
from _form import mal, strich
from _raffen import gerafft
from _schwenk import Blick
from _stell import zu

NAME = "angelfisch"
TITEL = "Der angelnde Fisch"
MODELL = "Opus 5.6"

HIMMEL, WASSER, WASSER_H = (92, 164, 240), (16, 74, 176), (60, 140, 230)
EIS, EIS_D, SAND, SAND_D = (248, 251, 255), (160, 206, 250), (220, 180, 110), (160, 120, 70)
PINGU = ["..kkkk.", ".kkkkk.", ".kwkwoo", "kkwwwk.", "kwwwwwk", "kwwwwwk", ".wwwww.", ".oo.oo."]
PF = {"k": (40, 46, 104), "w": (255, 255, 255), "o": (255, 150, 30), "r": (255, 110, 120)}
FISCH = ["....hhhhh......", "....hrrrh......", "..hhhhhhhhh....", "...oooooooo...o", "..owkoooooooo.o", ".oowkooooooooo.", "oooooooowoooooo", ".rrooooowwoooo.", "..oooooooooo..o", "...oooooooo....", "....ooo.oo....."]
FF = {"o": (255, 140, 50), "h": (120, 90, 60), "r": (240, 50, 70), "w": (255, 250, 230), "k": (20, 14, 40)}
LOCH = 22                                               # Mitte des Eislochs
EIS_Y, GRUND = 13, 31                                   # Bühnenzeilen: Eis, Meeresgrund
FX = 50                                                 # der dicke Fisch
BISS, UNTEN, MISST, NEIN, WIRFT, OBEN, ENDE = 62, 92, 104, 140, 168, 194, 254


def hinten(bild, f, leer):
    leer.rechteck(0, 0, 64, 16, HIMMEL)
    leer.rechteck(0, EIS_Y, 64, 1, EIS)
    leer.rechteck(0, EIS_Y + 1, 64, 2, EIS_D)
    leer.rechteck(LOCH - 4, EIS_Y, 9, 3, WASSER)


def blick_y(f):
    return round(16 * (weich(f, BISS + 6, UNTEN) - weich(f, WIRFT + 2, OBEN - 4)))


def bonbon(b, x, y):
    x, y = round(x), round(y)
    b.rechteck(x - 1, y - 1, 3, 3, (255, 70, 120))
    b.setze(x, y, (255, 230, 240))
    b.setze(x - 2, y - 1, (255, 170, 200))
    b.setze(x - 2, y + 1, (255, 170, 200))
    b.setze(x + 2, y - 1, (255, 170, 200))
    b.setze(x + 2, y + 1, (255, 170, 200))


def pinguin_ort(f):
    """(x, y der Füße, Kopf nach unten?)"""
    if f < 26:
        return -6 + 18 * weich(f, 2, 24), EIS_Y - 1, False
    if f < BISS - 10:
        return 12, EIS_Y - 1, False
    if f < BISS:                                        # springt zum Bonbon
        p = (f - BISS + 10) / 10
        return 12 + 10 * p, EIS_Y - 1 - 5 * 4 * p * (1 - p) * 0.6, False
    if f < UNTEN:                                       # wird hinuntergezogen
        return LOCH, EIS_Y - 1 + 15 * weich(f, BISS, UNTEN), False
    if f < WIRFT:
        return LOCH + (0.8 * math.sin(f * 0.2)), 27, False
    if f < OBEN:                                        # fliegt in hohem Bogen wieder hinaus
        p = (f - WIRFT) / (OBEN - WIRFT)
        y = 27 - 15 * min(1, p * 1.7) - (5 * math.sin(math.pi * max(0, (p - 0.55) / 0.45)))
        return LOCH - 12 * max(0, (p - 0.5) / 0.5), y, False
    return 10, EIS_Y - 1, False


def extra(bild, f, leer):
    b = Blick(bild, 0, blick_y(f))
    b.rechteck(0, 0, 64, EIS_Y, HIMMEL)
    b.rechteck(0, EIS_Y, 64, 1, EIS)
    b.rechteck(0, EIS_Y + 1, 64, 2, EIS_D)
    b.rechteck(LOCH - 4, EIS_Y, 9, 3, WASSER)
    b.rechteck(0, EIS_Y + 3, 64, 16, WASSER)
    b.rechteck(0, GRUND - 1, 64, 1, SAND)
    b.rechteck(0, GRUND, 64, 1, SAND_D)
    for x, h, s in ((4, 6, 0), (8, 4, 2), (36, 5, 1)):  # Wasserpflanzen
        for k in range(h):
            b.setze(x + round(0.9 * math.sin(f * 0.07 + k * 0.8 + s)), GRUND - 2 - k, (60, 210, 130))
    for k in range(3):                                  # Luftblasen vom Fisch
        u = (f + 17 * k) % 50
        if u < 30:
            b.setze(FX - 10 + k, 24 - u // 3, (170, 220, 255))
    # der dicke Fisch sitzt auf seinem Stein
    b.rechteck(FX - 4, GRUND - 2, 10, 1, (130, 130, 170))
    z = list(FISCH)
    schuettelt = NEIN <= f < WIRFT - 6
    dx = (0, 1, 0, -1)[(f // 3) % 4] if schuettelt else 0
    if schuettelt or zu(f, 44, 10):
        z[4], z[5] = "..oooooooooooo.o"[:15], ".ookkoooooooo o".replace(" ", "o")[:15]
    if f > OBEN:
        dx = 0
    mal(b, FX + dx, GRUND - 3, z, FF)
    # Angel: von der Flosse zur Spitze über dem Loch, die Schnur geht zum Haken
    ruck = 2 if BISS <= f < BISS + 12 or WIRFT <= f < WIRFT + 8 else 0
    spitze = (LOCH + 3, 19 - ruck)
    strich(b, [(FX - 6, 25), (32, 21 - ruck), spitze], (240, 200, 110))
    px, py, _ = pinguin_ort(f)
    if f < BISS:                                        # Bonbon über dem Loch, es lockt
        hy = 15 - 6 * weich(f, 22, 38) + 0.8 * math.sin(f * 0.25)
        if f > 20:
            strich(b, [(LOCH, hy + 2), (LOCH, 18), spitze], (225, 235, 255))
            bonbon(b, LOCH, hy)
    elif f < WIRFT + 6:
        strich(b, [spitze, (px + 3, py - 5)], (225, 235, 255))
    # der Pinguin
    z = list(PINGU)
    if f < 26 and (f // 4) % 2:
        z[-1] = "..oo.oo"
    haengt = BISS <= f < WIRFT
    if haengt:
        z[-1] = ".oo.oo." if (f // 5) % 2 else "oo...oo"
        z[3] = "kkwwwkk" if (f // 5) % 2 else ".kwwwk."
        if f > UNTEN:
            z[2] = ".kwkwoo"
    froh = f > OBEN + 10
    if zu(f, 50, 34) or froh and (f // 10) % 2:
        z[2] = ".kwwwoo"
    if WIRFT + 8 < f < OBEN:                            # überschlägt sich in der Luft
        if (f // 4) % 2:
            z = z[::-1]
    mal(b, px, py - (huepft(f, 2, 8) if froh else 0), z, PF, links=f >= OBEN and f < OBEN + 14)
    if 40 < f < BISS - 10:                              # Herzchen für das Bonbon
        for dx2, dy in ((0, 0), (2, 0), (0, 1), (1, 1), (2, 1), (1, 2)):
            b.setze(11 + dx2, 1 - (f - 40) // 6 + dy + 1, (255, 40, 90))
    # der Zollstock: viel länger als der Pinguin
    if MISST <= f < WIRFT:
        h = round(12 * weich(f, MISST, MISST + 12))
        for k in range(h):
            b.rechteck(LOCH - 8, GRUND - 2 - k, 2, 1, (255, 225, 70) if k % 3 else (190, 60, 50))
        if schuettelt and (f // 5) % 2:                 # so groß müsste er sein
            for s in (0, 1, 2):
                b.setze(LOCH - 5 + s, GRUND - 1 - h, (255, 90, 90))
    if BISS <= f < BISS + 14 or OBEN - 14 <= f < OBEN - 2:      # es spritzt am Eisloch
        u = f - BISS if f < BISS + 14 else f - OBEN + 14
        for k in range(-2, 3):
            b.setze(LOCH + k * (1 + u * 0.3), EIS_Y - 5 * math.sin(math.pi * min(1, u / 13)) + abs(k), WASSER_H if k % 2 else EIS)
    if f > OBEN + 16:                                   # der Fischhut schaut aus dem Loch und grüßt
        p = weich(f, OBEN + 16, OBEN + 26)
        y = EIS_Y + 3 - round(6 * p)
        for k, zeile in enumerate(["..hhhhh..", "..hrrrh..", "hhhhhhhhh", ".owkowko.", ".ooooooo.", "..oooooo."]):
            for x, c in enumerate(zeile):
                if c != "." and y + k < EIS_Y + 2:
                    b.setze(LOCH - 4 + x, y + k, FF[c])


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 236)
