"""Der Pinguin steht zum ersten Mal auf Schlittschuhen, wackelt und rudert mit den Flügeln und plumpst auf den Po. Die Robbe hilft ihm hoch und gibt ihm einen kräftigen Schubs, da dreht er sich schneller und schneller im Kreis wie ein richtiger Eiskunstläufer, und die Robbe hält die Zehn hoch."""
import math

from basis import klein_text
from szene import szene
from _form import zeichen
from _gestalten import huepft
from _krimskrams import wegpunkt
from _neubau import WEISS, grosspinguin, robbe
from _raffen import gerafft
from _setzkasten import herzchen

NAME = "pinguin_eislauf"
TITEL = "Die Pirouette"
MODELL = "Opus 5.6"

HIMMEL, EIS, EIS_H, EIS_D = (112, 184, 248), (190, 228, 252), (240, 250, 255), (120, 176, 236)
FAELLT, SITZT, HILFT, STEHT, SCHUB, DREHT, SCHNELL, POSE, ZEHN, ENDE = 48, 54, 70, 88, 100, 108, 126, 170, 176, 212
PX = 42


def eis(b):
    b.rechteck(0, 0, 64, 12, HIMMEL)
    for x, h in ((8, 5), (30, 4), (54, 6)):             # ferne Eisberge
        for k in range(h):
            b.rechteck(x - k, 12 - h + k, 2 * k + 2, 1, (152, 208, 252))
    b.rechteck(0, 12, 64, 4, EIS)
    b.rechteck(0, 12, 64, 1, EIS_H)
    for x, y, n in ((4, 14, 6), (24, 15, 8), (52, 14, 7)):
        b.rechteck(x, y, n, 1, EIS_H)


def schalende(b, x, y, seite, lang):
    """Das rote Schalende fliegt waagerecht im Kreis mit."""
    for k in range(lang):
        b.rechteck(round(x) + seite * (4 + k), y - 8 - (k > 2), 1, 1, (240, 50, 80))


def extra(bild, f, leer):
    eis(bild)
    eis(leer)
    # der Kreis im Eis wächst, je länger er sich dreht
    if DREHT <= f:
        r = round(min(11, 3 + (f - DREHT) * 0.16))
        bild.rechteck(PX - r, 14, 2, 1, EIS_D)
        bild.rechteck(PX + r - 1, 14, 2, 1, EIS_D)
        bild.rechteck(PX - r + 2, 15, 2 * r - 3, 1, EIS_D)
        bild.rechteck(PX - r + 2, 13, 2 * r - 3, 1, EIS_D)
    # die Robbe
    rx = wegpunkt(f, ((SITZT + 4, 9), (HILFT, 27), (STEHT, 27), (SCHUB - 4, 23), (SCHUB, 28), (SCHUB + 20, 9)))
    robbe(bild, rx, 13 - (1 if SCHUB - 2 <= f < SCHUB + 2 else 0), f, froh=f >= POSE, klatscht=DREHT + 20 <= f < ZEHN)
    # der Pinguin
    if f < FAELLT:                                      # wackelig: er kippelt hin und her und rudert
        v = round(2 * math.sin(f * 0.42))
        oben = (f // 4) % 2
        grosspinguin(bild, PX + v, 13, f, "vorn", augen="weit")
        for s in (-1, 1):
            y = 5 if (s > 0) == bool(oben) else 9
            for k in range(3):
                bild.setze(PX + v + s * (5 + k), y + (0 if y == 9 else 2 - k), (66, 90, 200))
    elif f < STEHT:
        tief = min(3, f - FAELLT) if f < STEHT - 6 else max(0, 3 - (f - STEHT + 6) // 2)
        grosspinguin(bild, PX, 13 + tief, f, "vorn", schuhe=False, augen="zu" if FAELLT + 2 <= f < HILFT else "auf")
        bild.rechteck(PX - 6, 14, 14, 2, EIS)
        for s in (-1, 1):                               # die Schlittschuhe ragen nach vorn
            bild.rechteck(PX + s * 3 - 1, 12, 3, 2, (230, 40, 60))
            bild.rechteck(PX + s * 3 - 1, 14, 3, 1, WEISS)
        zeichen(bild, f, "ausruf", FAELLT, 16, PX + 9, 2, (255, 236, 90))
    elif f < DREHT:
        grosspinguin(bild, PX, 13, f, "vorn", arme="aus")
    elif f < POSE:
        u = f - DREHT
        halt = 5 if f < SCHNELL else 3 if f < SCHNELL + 18 else 2
        sicht = ("vorn", "rechts", "hinten", "links")[(u // halt) % 4]
        grosspinguin(bild, PX, 13, f, sicht, augen="froh", arme="hoch" if f >= SCHNELL else "aus" if sicht in ("vorn", "hinten") else "")
        if f >= SCHNELL:
            schalende(bild, PX, 13, 1 if (u // halt) % 4 in (0, 3) else -1, 5)
            for k in range(2):                          # Schwungstriche rundherum
                s = 1 if ((u // 2) + k) % 2 else -1
                for q in range(4):
                    bild.setze(PX + s * (8 + (q in (1, 2))), 3 + q + 5 * k, (60, 90, 200))
            for k in range(3):                          # Eis spritzt
                bild.setze(PX + (-1 if k % 2 else 1) * (4 + (f + 3 * k) % 6), 12 - (f + 2 * k) % 3, WEISS)
    else:
        grosspinguin(bild, PX, 13, f, "vorn", arme="hoch", froh=True)
        herzchen(bild, PX + 13, 1 + (f // 10) % 2)
    if f >= ZEHN:                                       # die Bestnote
        y = 0 if f > ZEHN + 4 else -2
        bild.rechteck(18, y + 0, 11, 7, WEISS)
        klein_text(bild, 20, y + 1, "10", (230, 40, 70))
        bild.rechteck(21, y + 7, 1, 4, (170, 110, 80))
        bild.rechteck(16, 10, 6, 1, (150, 170, 220))    # die Flosse hält das Schild


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 194)
