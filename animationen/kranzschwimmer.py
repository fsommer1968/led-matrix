"""Der Pinguin findet im Schnee einen Adventskranz, hält ihn für einen Schwimmreifen und springt damit ins Wasser. Als er mit vier leuchtenden Kerzen um den Bauch dahintreibt, kommen die Robben staunend herangeschwommen."""
import math

from szene import eff, szene
from _buehne import weich

NAME = "kranzschwimmer"
TITEL = "Der Kranzschwimmer"
MODELL = "Opus 5.6"

HIMMEL, WASSER, WASSER_D, WELLE, SCHNEE, SCHATTEN = (58, 66, 160), (20, 120, 190), (12, 84, 150), (140, 215, 245), (236, 242, 255), (150, 168, 220)
P = {"b": (18, 20, 46), "w": (255, 255, 255), "k": (18, 20, 46), "o": (255, 150, 0)}
PINGUIN = ["..bbbbb..", ".bbbbbbb.", ".bwwbwwb.", ".bwkbkwb.", ".bwoooww."[:9], ".bwwowwb.", "bbwwwwwbb", "bbwwwwwbb", "b.wwwww.b", "..wwwww..", ".ooo.ooo."]
PINGUIN[4] = ".bwooowb."
R = {"g": (150, 155, 185), "h": (195, 200, 225), "k": (16, 16, 36), "w": (255, 255, 255)}
ROBBE = ["..ggggg..", ".ggggggg.", ".gkwgkwg.", ".gkkgkkg.", "ghhhkhhhg", ".hhhhhhh."]
GRUEN, GRUEN_D, ROT, GELB, ORANGE, BEERE = (30, 170, 60), (10, 105, 45), (235, 30, 50), (255, 225, 70), (255, 130, 0), (255, 60, 70)
UFER, SEE = 24, 11                                      # Ende des Schnees, Wasserlinie
KRANZX, TREIBX = 19, 44
SIEHT, LAEUFT, DRIN, SPRINGT, PLATSCH, ROBBEN, SINGT, ENDE = 14, 34, 66, 84, 102, 122, 156, 244


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        b.rechteck(UFER, SEE, 64 - UFER, 1, WELLE)
        b.rechteck(UFER, SEE + 1, 64 - UFER, 2, WASSER)
        b.rechteck(UFER, SEE + 3, 64 - UFER, 2, WASSER_D)
        b.rechteck(0, 13, UFER, 1, SCHNEE)
        b.rechteck(0, 14, UFER, 2, SCHATTEN)
        for x, y in ((9, 1), (24, 3), (57, 2)):
            b.setze(x, y, (240, 240, 200))


def wo(f):
    """Mitte und Fußzeile des Pinguins."""
    if f < LAEUFT:
        return 6, 12 - (1 if SIEHT < f and (f // 6) % 2 else 0)
    if f < DRIN:
        p = (f - LAEUFT) / (DRIN - LAEUFT)
        if p < 0.6:
            return 6 + 6 * p / 0.6, 12 - (f // 4) % 2
        q = (p - 0.6) / 0.4                             # hopp, mitten hinein
        return 12 + (KRANZX - 12) * q, 12 - 10 * q * (1 - q)
    if f < SPRINGT:
        return KRANZX, 12 - (1 if (f // 5) % 2 else 0)
    if f < PLATSCH:
        q = (f - SPRINGT) / (PLATSCH - SPRINGT)
        return KRANZX + (TREIBX - KRANZX) * q, 12 + 4 * q - 9 * q * (1 - q)
    u = f - PLATSCH
    return TREIBX, 16 + round(1.6 * math.sin(u * 0.5) * math.exp(-u / 14)) + (1 if (f // 14) % 2 else 0) - 1


def kranz(bild, f, cx, y, vorn):
    """Der Kranz von der Seite: hinten zwei Kerzen, vorn der grüne Wulst mit den beiden anderen."""
    if not vorn:
        for dx in (-7, 6):
            kerze(bild, f, cx + dx, y - 1, dx)
        bild.rechteck(cx - 8, y - 1, 17, 1, GRUEN_D)
        return
    bild.rechteck(cx - 10, y, 21, 2, GRUEN)
    bild.rechteck(cx - 8, y + 2, 17, 1, GRUEN_D)
    for dx in (-5, 0, 5):
        bild.setze(cx + dx, y + 1, BEERE)
    for dx in (-10, 9):
        kerze(bild, f, cx + dx, y, dx)


def kerze(bild, f, x, y, n):
    bild.rechteck(x, y - 3, 2, 3, ROT)
    bild.setze(x + (1 if (f // 8 + n) % 2 else 0), y - 4, ORANGE)
    bild.setze(x + (1 if (f // 8 + n) % 2 else 0), y - 5, GELB)


def pinguin(bild, f, x, y):
    unten = min(len(PINGUIN), len(PINGUIN))
    z = list(PINGUIN[:unten])
    zu = f % 50 in (30, 31, 32) or f >= SINGT and (f // 20) % 2
    if zu:
        z[2] = ".bwwbwwb."
        z[3] = ".bkkbkkb."
    if f >= PLATSCH or SPRINGT <= f:                    # die Flossen rudern fröhlich
        oben = (f // 6) % 2
        z[6] = "bbwwwwwbb" if oben else ".bwwwwwb."
    bild.figur(x - 4, y - len(z) + 1, z, P)


def extra(bild, f, leer):
    x, y = wo(f)
    x, y = round(x), round(y)
    traegt = f >= DRIN
    ky = y - 4 if traegt else 11
    kx = x if traegt else KRANZX
    if f >= PLATSCH:
        ky = min(ky, SEE - 1 + (0 if y < 16 else 0) + (y - 15))
    kranz(bild, f, kx, ky - 0, False)
    if f >= PLATSCH:                                    # im Wasser sieht man nur die obere Hälfte
        z = 11 - (y - (SEE + 1))
        alt = [list(r) for r in bild.px]
        pinguin(bild, f, x, y)
        for yy in range(SEE + 1, 16):
            bild.px[yy] = alt[yy]
    else:
        pinguin(bild, f, x, y)
    kranz(bild, f, kx, ky, True)
    if f >= PLATSCH:
        u = f - PLATSCH
        if u < 16:
            for s in (-1, 1):
                for k in range(4):
                    bild.setze(TREIBX + s * (8 + k + u * 0.5), SEE - 1 - k - u * 0.7 + u * u * 0.07, WELLE)
        for k, dx in enumerate((-9, -6, 6, 9)):         # die Lichter spiegeln sich
            if (f // 9 + k) % 3:
                bild.setze(TREIBX + dx, SEE + 3, (190, 150, 90))
    if f >= ROBBEN:
        for k, (von, ziel) in enumerate(((66, 59), (24, 29))):
            t = ROBBEN + 14 * k
            if f < t:
                continue
            hoch = weich(f, t, t + 16)
            ry = round(16 - 8 * hoch) + (1 if (f // 14 + k) % 2 else 0)
            for dy, r in enumerate(ROBBE):
                if ry + dy <= SEE + 1:
                    bild.figur(ziel - 4 + (0 if k == 0 else 0), ry + dy, [r], R, spiegeln=k == 1)


bilder = szene("kammer", [], [eff("frage", SIEHT, 18, 13, 2), eff("herz", DRIN + 2, 16, 32, 5), eff("note", SINGT, 24, 54, 3), eff("note", SINGT + 26, 24, 34, 3), eff("note", SINGT + 50, 24, 56, 3)], ende=ENDE, hinten=hinten, extra=extra)
