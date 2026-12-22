"""Der kleine Astronaut stellt auf dem Mond einen Christbaum auf, nur die Spitze fehlt noch. Da geht hinter den Mondbergen die blaue Erde auf, steigt höher und höher und bleibt genau auf der Baumspitze sitzen."""
import math

from szene import eff, szene
from _buehne import weich
from _figurinen import kugel
from _form import glanz, mal, oval, tannenbaum
from _raffen import gerafft

NAME = "mondbaum"
TITEL = "Der Mondbaum"
MODELL = "Opus 5.6"

ALL_, MOND, MOND_H, KRATER = (8, 8, 36), (168, 172, 196), (214, 218, 236), (112, 116, 146)
ANZUG, SCHATTEN, VISIER, GLANZ = (248, 248, 255), (170, 180, 215), (255, 170, 40), (255, 240, 170)
MEER, LAND, EIS = (40, 120, 255), (70, 210, 90), (240, 250, 255)
ASTRO = [".wwwww..", "wwwwwww.", "wwvvvvv.", "wwvvggv.", "wwvvvvv.", ".wwwww..", "swwwwwww", "swwrbwww", "swwwwww.", ".ww.ww..", ".ss.ss.."]
A = {"w": ANZUG, "s": SCHATTEN, "v": VISIER, "g": GLANZ, "r": (240, 50, 60), "b": (60, 130, 255)}
BAUM_X, SPITZE = 34, 7
KUGELN = ((33, 9, (255, 60, 80)), (36, 10, (255, 215, 60)), (32, 11, (90, 190, 255)), (35, 12, (255, 120, 210)), (30, 12, (255, 215, 60)))
STELLT, SCHMUECKT, RATLOS, AUF, SITZT, ENDE = 46, 58, 104, 124, 186, 252


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, ALL_)
        for x, y in ((4, 2), (13, 7), (46, 1), (59, 4)):
            b.setze(x, y, (190, 195, 235))


def boden(bild):
    for x in range(64):                                 # Mondberge: links flach, rechts ein Hügel
        h = 13 if x < 44 else max(9, 13 - round(4 * math.sin(math.pi * (x - 44) / 24)))
        bild.rechteck(x, h, 1, 16 - h, MOND)
        bild.setze(x, h, MOND_H)
    for x, y, b in ((5, 14, 5), (54, 12, 5)):
        bild.rechteck(x, y, b, 1, KRATER)


def erde(bild, x, y, f):
    """Die Erde, 7 breit; ihre Länder wandern langsam."""
    x, y = round(x), round(y)
    for dy in range(-3, 4):
        halb = (1, 2, 3, 3, 3, 2, 1)[dy + 3]
        for dx in range(-halb, halb + 1):
            u = (dx + f // 9) % 11
            land = (dy in (-1, 0) and u in (1, 2, 3)) or (dy == 1 and u in (2, 3)) or (dy in (-2, 1) and u in (7, 8)) or (dy == 0 and u == 8)
            bild.setze(x + dx, y + dy, EIS if abs(dy) == 3 else LAND if land else MEER)


def extra(bild, f, leer):
    # die Erde geht hinter dem Hügel auf und zieht zur Baumspitze
    if f >= AUF:
        p = weich(f, AUF, SITZT)
        x = 57 + (BAUM_X - 57) * p
        y = 14 + (3 - 14) * math.sin(min(1, p * 1.25) * math.pi / 2)
        erde(bild, x, y, f)
        if f >= SITZT + 4:                              # sie strahlt wie ein Christbaumstern
            for k in range(8):
                w = k * math.pi / 4 + math.pi / 8
                r = 5 + (f // 6 + k) % 2
                bild.setze(BAUM_X + r * math.cos(w), 3 + r * math.sin(w), (150, 215, 255))
    boden(bild)
    # Baum: erst trägt er ihn, dann steht er
    if f < STELLT:
        p = weich(f, 4, STELLT - 6)
        ax = -6 + 28 * p
        ay = 13 - round(4 * abs(math.sin(math.pi * 2.5 * p)))    # weite, langsame Mondsprünge
        bx, by = ax + 9, ay - 6
        tannenbaum(bild, round(bx), by, by + 5)
    else:
        ax, ay = 22, 13
        tannenbaum(bild, BAUM_X, SPITZE, 12)
    if f >= STELLT:
        for k, (x, y, c) in enumerate(KUGELN):          # Kugeln erscheinen nacheinander
            if f >= SCHMUECKT + 8 * k:
                an = f >= SITZT and (f // 7 + k) % 3 == 0
                bild.rechteck(x, y, 1, 1, (255, 255, 255) if an else c)
                if f < SCHMUECKT + 8 * k + 5:
                    glanz(bild, 0, x, y, c)
    if f >= SITZT:                                      # Freudensprung in Zeitlupe
        ay = 13 - round(3.4 * abs(math.sin(math.pi * (f - SITZT) / 33)))
    z = list(ASTRO)
    if RATLOS - 6 <= f < AUF + 16 and (f // 10) % 2 == 0:
        z[3] = "wwvvvgg."                               # schaut hinauf
    if f >= SITZT:                                      # Arme hoch
        z[5] = "w" + z[5][1:7] + "w"
        z[4] = z[4][:7] + "w"
    mal(bild, ax, ay, z, A)
    if SCHMUECKT <= f < SCHMUECKT + 40 and (f // 4) % 2:
        bild.rechteck(ax + 4, ay - 4, 4, 1, ANZUG)


bilder = gerafft(szene("kammer", [], [eff("frage", RATLOS, 18, 27, 1), eff("ausruf", AUF + 22, 14, 25, 0), eff("herz", SITZT + 16, 24, 14, 2), eff("herz", SITZT + 38, 22, 46, 3)], ende=ENDE, hinten=hinten, extra=extra), 246)
