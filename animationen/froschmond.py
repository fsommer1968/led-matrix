"""Der Frosch schnappt mit seiner langen Zunge eine Schneeflocke nach der anderen, dann schnappt er übermütig den Mond vom Himmel. Es wird stockdunkel, nur sein Bauch leuchtet, und mit einem Rülpser fliegt der Mond zurück."""
import math

from szene import eff, szene
from _buehne import scheibe, weich

NAME = "froschmond"
TITEL = "Der Froschmond"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (26, 40, 126), (228, 235, 252), (130, 148, 208)
DUNKEL, SCHNEE_D, SCHATTEN_D = (4, 6, 26), (44, 50, 86), (26, 30, 58)
GRUEN, GRUEN_D, BAUCH, WEISS, AUGE, ZUNGE, MUND = (60, 200, 70), (25, 130, 50), (205, 245, 140), (255, 255, 255), (14, 16, 30), (255, 90, 130), (130, 20, 50)
MOND, KRATER = (255, 240, 170), (232, 205, 120)
FROSCH = ["..ggg....ggg..", ".gwwwg..gwwwg.", ".gwwwg..gwwwg.", ".gwwwggggwwwg.", "gggggggggggggg", "gggggggggggggg", "gggggggggggggg", ".gbbbbbbbbbbg.", "gggbbbbbbbbggg", "ggggbbbbbbgggg", "dgg.dd..dd.ggd"]
C = {"g": GRUEN, "w": WEISS, "b": BAUCH, "d": GRUEN_D}
FX, FY = 7, 3                                           # der Frosch, linke obere Ecke
MAUL = (FX + 12, FY + 6)
MX, MY = 50, 5                                          # der Mond
FLOCKEN = [(24, 34, 9), (54, 42, 6), (84, 30, 3)]       # (Bild, x, y) der geschnappten Flocken
SCHNAPPT, DRIN, SCHAUT, BLUBB, RUELPS, ZURUECK, ENDE = 112, 126, 140, 172, 184, 206, 246


def dunkel(f):
    return DRIN <= f < ZURUECK - 6


def hinten(bild, f, leer):
    d = dunkel(f)
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, DUNKEL if d and b is bild else HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE_D if d and b is bild else SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN_D if d and b is bild else SCHATTEN)


def flocke(bild, x, y):
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
        bild.setze(x + dx, y + dy, WEISS)


def mond(bild, x, y, r, f):
    scheibe(bild, x, y, r, MOND)
    if r > 3:
        for ax in (x - 2, x + 1):                       # ein verschlafenes Gesicht
            if SCHNAPPT - 6 <= f < DRIN or f >= RUELPS:
                bild.rechteck(round(ax), round(y) - 1, 1, 2, (120, 80, 60))
            else:
                bild.rechteck(round(ax), round(y), 2 if ax > x else 2, 1, (170, 130, 80))
        bild.setze(x, y + 2, (170, 110, 80))


def zungenspitze(f):
    """(x, y) der Zungenspitze oder None."""
    for t, x, y in [*FLOCKEN, (SCHNAPPT, MX - 3, MY + 1)]:
        lang = 14 if t == SCHNAPPT else 9
        u = f - t
        if -4 <= u < lang:
            p = (u + 4) / 4 if u < 0 else 1 - u / lang
            return MAUL[0] + (x - MAUL[0]) * p, MAUL[1] + (y - MAUL[1]) * p, t, u
    return None


def frosch(bild, f):
    dick = DRIN <= f < RUELPS + 4
    huepf = 1 if f >= ZURUECK + 6 and (f // 7) % 2 and f < ENDE - 10 else 0
    wackelt = 1 if BLUBB <= f < RUELPS and (f // 3) % 2 else 0
    x, y = FX + wackelt, FY - huepf
    c = dict(C)
    if dick:                                            # nur der Bauch leuchtet
        c.update(g=(22, 78, 36), d=(12, 44, 24), b=(255, 235, 140) if (f // 8) % 2 else (255, 215, 95), w=(170, 180, 190))
    bild.figur(x, y, FROSCH, c)
    if dick:
        scheibe(bild, x + 6.5, y + 7, 3.6, c["b"])      # darin schläft der Mond weiter
        bild.rechteck(x + 4, y + 8, 2, 1, (150, 100, 50))
        bild.rechteck(x + 8, y + 8, 2, 1, (150, 100, 50))
    # Augen
    for ax in (x + 2, x + 9):
        z = zungenspitze(f)
        if f % 60 in (12, 13, 14) and not dick or RUELPS <= f < RUELPS + 8:
            bild.rechteck(ax, y + 1, 3, 2, c["g"])
            bild.rechteck(ax, y + 3, 3, 1, AUGE)
        elif dick:
            bild.rechteck(ax + (1 if ax < x + 6 else 0), y + 2, 2, 2, AUGE)   # er schielt auf seinen Bauch
        else:
            hoch = 1 if 95 < f < DRIN or f >= RUELPS else 2
            bild.rechteck(ax + 1, y + hoch, 2, 2, AUGE)
    # Maul
    z = zungenspitze(f)
    if z or RUELPS <= f < RUELPS + 10:
        bild.rechteck(x + 8, y + 5, 5, 3, MUND)
    else:
        bild.rechteck(x + 2, y + 6, 10, 1, GRUEN_D if not dick else (10, 36, 20))
        bild.setze(x + 1, y + 5, GRUEN_D if not dick else (10, 36, 20))
        bild.setze(x + 12, y + 5, GRUEN_D if not dick else (10, 36, 20))


def extra(bild, f, leer):
    # der Mond an seinem Platz oder unterwegs
    if f < SCHNAPPT:
        mond(bild, MX, MY, 4.2, f)
    for t, x, y in FLOCKEN:                             # die Flocken schweben herab
        if t - 40 <= f < t:
            v = t - f
            flocke(bild, x + round(1.5 * math.sin(v * 0.2)), round(y - v * 0.3))
    frosch(bild, f)
    z = zungenspitze(f)
    if z:
        zx, zy, t, u = z
        n = max(1, round(abs(zx - MAUL[0])))
        for k in range(n + 1):
            bild.rechteck(round(MAUL[0] + (zx - MAUL[0]) * k / n), round(MAUL[1] + (zy - MAUL[1]) * k / n), 1, 2, ZUNGE)
        if u >= 0:
            if t == SCHNAPPT:
                mond(bild, zx + 3, zy, max(2, 4.2 - u * 0.12), f)
            else:
                flocke(bild, round(zx) + 1, round(zy))
    if RUELPS <= f:                                     # und wieder hinaus damit
        p = min(1, (f - RUELPS) / (ZURUECK - RUELPS))
        x = MAUL[0] + 2 + (MX - MAUL[0] - 2) * p
        y = MAUL[1] + (MY - MAUL[1]) * p - 8 * p * (1 - p)
        if f >= ZURUECK and f < ZURUECK + 14:
            x += (0, 1, 0, -1)[(f // 2) % 4]
        mond(bild, x, y, 2 + 2.2 * p, f)
        if f < RUELPS + 16:
            for k in range(3):
                bild.setze(MAUL[0] + 4 + 3 * k + (f - RUELPS) // 4, MAUL[1] - 3 + 2 * k, (190, 240, 120))


bilder = szene("kammer", [], [eff("ausruf", DRIN + 4, 16, 26, 2), eff("frage", SCHAUT + 14, 18, 27, 2), eff("stern", ZURUECK + 6, 26, 36, 4)], ende=ENDE, hinten=hinten, extra=extra)
