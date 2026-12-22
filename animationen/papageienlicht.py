"""Der Leuchtturm dreht seinen weißen Strahl über das dunkle Meer, da setzt sich der Papagei vor die Lampe und spannt seine bunten Flügel auf. Auf einmal streicht ein Regenbogen über den Nachthimmel, und das kleine Schiff tutet vor Freude."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _form import mal
from _raffen import gerafft

NAME = "papageienlicht"
TITEL = "Das Papageienlicht"
MODELL = "Opus 5.6"

NACHT, MEER, MEER_H = (10, 14, 62), (18, 60, 140), (60, 120, 210)
STRAHL = (196, 190, 140)
REGENBOGEN = ((235, 40, 50), (255, 130, 30), (250, 215, 50), (60, 200, 80), (50, 130, 250), (160, 70, 230))
TURM_W, TURM_R, LAMPE, DACH = (245, 245, 255), (225, 40, 55), (255, 250, 200), (120, 130, 180)
LX, LY = 21, 4
SITZT = ["...rrrrr...", "bg.wkokw.gb", "bgyyrrryygb", ".bgyrrrygb.", "...yrrry...", "....b.b...."]
FLIEGT = [["..by....", "..bgy...", ".krrrrbb", "orrrrr.."], [".krrrrbb", "orrrrr..", "..bgy...", "..by...."]]
PF = {"r": (245, 50, 60), "w": (255, 255, 255), "k": (20, 16, 40), "o": (255, 200, 60), "b": (60, 140, 255), "g": (70, 210, 90), "y": (255, 220, 60)}
KOMMT, DA, SPANNT, TUTET, ENDE = 50, 82, 92, 132, 252
SCHIFF = ["...o.....", "...o.w...", ".wwwwww..", ".wywyww..", "rrrrrrrrr", ".rrrrrrr."]
SF = {"o": (255, 140, 40), "w": (245, 245, 255), "y": (255, 220, 90), "r": (215, 50, 70)}


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)
        for x, y in ((3, 2), (45, 2), (60, 6)):
            b.setze(x, y, (130, 140, 205))
    strahl(bild, f)
    for b in (bild, leer):
        b.rechteck(0, 13, 64, 3, MEER)
        b.rechteck(0, 13, 64, 1, MEER_H)
        b.rechteck(LX - 7, 13, 15, 3, (90, 96, 140))    # Felsen
        b.rechteck(LX - 5, 12, 11, 1, (120, 128, 176))


def strahl(bild, f):
    """Kegel nach rechts oder links; er wird kurz, wenn er auf uns zu zeigt."""
    w = f * 0.1 + 0.5
    c = math.cos(w)
    if abs(c) < 0.12:
        return
    lang = 60 * abs(c)
    s = 1 if c > 0 else -1
    bunt = f >= SPANNT + 4
    for d in range(3, int(lang) + 1):
        x = LX + s * d
        if not 0 <= x < 64:
            break
        halb = 0.8 + 0.2 * d
        o, u = LY - halb, LY + halb
        for y in range(max(0, round(o)), min(13, round(u) + 1)):
            bild.setze(x, y, REGENBOGEN[min(5, max(0, int((y - o) / (u - o + 0.01) * 6)))] if bunt else STRAHL)


def extra(bild, f, leer):
    # der Turm
    for y in range(7, 13):
        b = 2 + (y > 9)
        bild.rechteck(LX - b, y, 2 * b + 1, 1, TURM_R if (y // 2) % 2 else TURM_W)
    bild.rechteck(LX - 3, 6, 7, 1, DACH)
    bild.rechteck(LX - 2, 3, 5, 3, LAMPE)
    bild.rechteck(LX - 2, 2, 5, 1, DACH)
    bild.rechteck(LX - 1, 1, 3, 1, DACH)
    # das Schiff schaukelt heran
    jubel = f >= TUTET
    x = 58 - 9 * weich(f, 4, TUTET)
    y = 13 + (1 if (f // 16) % 2 else 0) - (huepft(f, 1, 8) if jubel else 0)
    mal(bild, x, y, SCHIFF, SF, True)
    if jubel and (f - TUTET) % 40 < 26:                 # tut, tut: Dampfkringel
        for k in range(3):
            u = ((f - TUTET) % 40) - 6 * k
            if 0 <= u < 16:
                bild.rechteck(round(x) + 1 + u // 4, y - 6 - u // 4, 2, 2, (235, 238, 250))
    # der Papagei
    if KOMMT <= f < DA:
        p = weich(f, KOMMT, DA)
        mal(bild, 68 - 47 * p, 5 + 3 * math.sin(math.pi * p) - 0 * p, FLIEGT[(f // 3) % 2], PF)
    elif f >= DA:
        z = list(SITZT)
        if f < SPANNT:                                  # noch mit angelegten Flügeln
            z = ["...rrrrr...", "...wkokw...", "...brrrb...", "...brrrb...", "...yrrry...", "....b.b...."]
        elif (f // 7) % 2 and f >= TUTET:               # er schwingt die Flügel
            z[1], z[2], z[3] = "...wkokw...", "bgyyrrryygb", "bgbyrrrybgb"
        mal(bild, LX + 0.5, 6, z, PF)


bilder = gerafft(szene("kammer", [], [eff("ausruf", SPANNT + 6, 14, 9, 7), eff("herz", TUTET + 50, 24, 33, 9)], ende=ENDE, hinten=hinten, extra=extra), 253)
