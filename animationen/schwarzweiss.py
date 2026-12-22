"""Um Mitternacht wünschen sich der schwarze Schornsteinfeger und der weiße Schneemann ein gutes neues Jahr und fallen sich in die Arme. Als sie sich loslassen, ist der eine vorne weiß und der andere vorne schwarz."""
import math

from szene import eff, szene
from _buehne import draussen, rakete, weich

NAME = "schwarzweiss"
TITEL = "Schwarz und Weiß"
MODELL = "Opus 5.6"

HIMMEL = (34, 52, 160)
SCHWARZ, GRAU, WEISS, SCHATTEN, HAUT, GOLD, ROT, MOEHRE, RUSS = (14, 14, 26), (70, 72, 100), (255, 255, 255), (190, 203, 238), (255, 205, 165), (255, 210, 60), (230, 40, 60), (255, 130, 20), (26, 26, 40)
FEGER = ["...kkkk..", "...kkkk..", "..kkkkkk.", "...hhhh..", "...hhah..", "...hhhhh.", "...hmmh..", "..rrrrr..", ".kkkkkkk.", ".kkkkgkkk", ".kkkkkkkk", ".kkkkgkk.", "..kkkkk..", "..kk.kk.."]
MANN = ["...kkkk...", "..kkkkkk..", "...wwww...", "..wwwaww..", ".wwwwwoooo", "..wwwwww..", "..rrrrrr..", ".wwwwwwww.", "wwwwwwkwww", "wwwwwwwwww", "wwwwwwkwww", ".wwwwwwww.", "..wwwwww.."]
C1 = {"k": SCHWARZ, "h": HAUT, "a": SCHWARZ, "m": (200, 60, 70), "r": ROT, "g": GOLD}
C2 = {"k": SCHWARZ, "w": WEISS, "a": SCHWARZ, "o": MOEHRE, "r": (60, 170, 90)}
LX, RX = 12, 52                                         # Plätze vor der Umarmung (Mitten)
KNALL, LAEUFT, TRIFFT, LOEST, FREI, MERKT, LACHT, ENDE = 34, 52, 78, 124, 142, 152, 184, 246


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for t, x, y, c in ((KNALL - 12, 32, 4, (255, 215, 60)), (KNALL + 60, 8, 4, (255, 90, 150)), (KNALL + 66, 57, 4, (90, 220, 255)), (LACHT - 6, 32, 5, (255, 90, 150)), (LACHT + 22, 32, 4, (120, 240, 120))):
        rakete(bild, f, t, x, y, c, 4)


def abstand(f):
    """Wie weit jeder schon zur Mitte gelaufen ist, in Pixeln."""
    return 16 * (weich(f, LAEUFT, TRIFFT) - weich(f, LOEST, FREI) * 0.62)


def leiter(bild, x, y):
    """Die Leiter über der hinteren Schulter."""
    bild.rechteck(x - 8, y + 2, 1, 11, GOLD)
    bild.rechteck(x - 5, y + 2, 1, 11, GOLD)
    for k in range(3, 12, 3):
        bild.rechteck(x - 7, y + k, 2, 1, GOLD)


def feger(bild, f, x, y):
    leiter(bild, x, y)
    bild.figur(x - 4, y, FEGER, C1)
    umarmt = TRIFFT - 6 <= f < LOEST + 4
    if f >= LOEST - 10 and not umarmt or f >= LOEST:    # vorne ganz weiß vom Schnee
        for dy in range(7, 13):
            for dx in range(5, 9):
                if FEGER[dy][dx] != ".":
                    bild.setze(x - 4 + dx, y + dy, WEISS if (dx, dy) != (5, 9) and (dx, dy) != (5, 11) else GOLD)
        bild.rechteck(x + 1, y + 6, 1, 1, WEISS)
    if umarmt:
        bild.rechteck(x + 1, y + 9, 6, 2, SCHWARZ)
        bild.rechteck(x + 7, y + 9, 1, 2, HAUT)
    elif LAEUFT <= f < TRIFFT:                          # mit offenen Armen
        bild.rechteck(x + 3, y + 8, 4, 2, SCHWARZ)
        bild.rechteck(x + 7, y + 8, 1, 2, HAUT)
    elif f >= LACHT and (f // 6) % 2:
        bild.rechteck(x + 3, y + 5, 2, 4, WEISS)
    if MERKT <= f < LACHT or f % 60 in (3, 4, 5):       # er schaut an sich herunter
        bild.setze(x + 1, y + 4, HAUT)
        bild.setze(x + 1, y + 5, SCHWARZ)


def mann(bild, f, x, y):
    """Der Schneemann, nach links schauend."""
    bild.figur(x - 5, y, MANN, C2, spiegeln=True)
    umarmt = TRIFFT - 6 <= f < LOEST + 4
    if f >= LOEST:                                      # vorne ganz schwarz vom Ruß
        for dy in range(7, 13):
            for dx in range(6, 10):
                if MANN[dy][dx] != ".":
                    bild.setze(x + 4 - dx, y + dy, RUSS)
        bild.rechteck(x - 3, y + 5, 2, 1, RUSS)
    arm = (150, 95, 50)
    if umarmt:
        bild.rechteck(x - 8, y + 8, 8, 1, arm)
    elif LAEUFT <= f < TRIFFT:
        bild.rechteck(x - 9, y + 8, 5, 1, arm)
        bild.setze(x - 9, y + 7, arm)
    else:
        hoch = f >= LACHT and (f // 6) % 2 == 0
        for k in range(4):
            bild.setze(x + 4 + k, y + 8 - (k if hoch else -k // 2), arm)
    if MERKT <= f < LACHT or f % 60 in (33, 34, 35):
        bild.setze(x - 1, y + 3, WEISS)
        bild.setze(x - 1, y + 4, SCHWARZ)


def extra(bild, f, leer):
    d = abstand(f)
    hop = 0                                             # nur der Schneemann hüpft, der Zylinder braucht den Platz oben
    if LAEUFT <= f < TRIFFT - 4:
        hop = (f // 4) % 2
    elif f >= LACHT:
        hop = (f // 6) % 2
    mann(bild, f, round(RX - d), 1 - hop)
    feger(bild, f, round(LX + d), 0)


bilder = szene("kammer", [], [eff("herz", TRIFFT + 4, 24, 32, 4), eff("ausruf", MERKT, 18, 32, 4)], ende=ENDE, hinten=hinten, extra=extra)
