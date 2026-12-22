"""Der Tausendfüßler will eislaufen und schlüpft in einen Schlittschuh nach dem anderen, und die Sonne wandert dabei über den ganzen Himmel. Erst als der Mond aufgeht, hat er alle an und saust überglücklich über das Eis."""
import math

from szene import szene
from _buehne import scheibe, weich

NAME = "tausendfuessler"
TITEL = "Der Tausendfüßler läuft Eis"
MODELL = "Opus 5.6"

TAG, ABEND, NACHT = (80, 155, 235), (235, 120, 95), (14, 20, 78)
EIS, EIS_D = (222, 238, 255), (175, 205, 245)
HELL, DUNKEL, FUSS, SCHUH, KUFE = (130, 230, 60), (60, 180, 60), (255, 165, 60), (235, 25, 60), (60, 80, 150)
SONNE, MOND, AUGE, MUETZE = (255, 230, 60), (255, 245, 190), (15, 20, 40), (255, 205, 0)
N, ABST, LINKS, KOPF = 8, 5, 8, 49                       # Glieder, Abstand, Mitte des letzten Glieds, Kopfmitte
ERSTER, TAKT = 14, 14
FERTIG = ERSTER + N * TAKT                              # 126
MONDAUF, JUBEL, LOS, WEG, WIEDER, DA, ENDE = 122, 140, 160, 178, 186, 214, 246


def farbe(f):
    return TAG if f < ERSTER + 5 * TAKT else ABEND if f < FERTIG - 8 else NACHT


def hinten(bild, f, leer):
    for b, c in ((bild, farbe(f)), (leer, TAG if f < 100 else NACHT)):
        b.rechteck(0, 0, 64, 13, c)
        b.rechteck(0, 13, 64, 3, EIS)
    if f < FERTIG - 8:                                  # die Sonne zieht von rechts nach links und versinkt
        p = f / (FERTIG - 8)
        x = 40 - 37 * min(1, p * 1.25)
        y = 2 + max(0, p - 0.72) * 46
        for yy in range(5):
            for xx in range(5):
                if (xx in (0, 4)) + (yy in (0, 4)) < 2 and round(y) - 2 + yy < 13:
                    bild.setze(round(x) - 2 + xx, round(y) - 2 + yy, SONNE)
    else:
        y = round(13 - 10 * weich(f, MONDAUF, MONDAUF + 22))
        for yy, z in enumerate(("..mm.", ".mm..", ".mm..", ".mmm.", "..mmm")):
            for xx, c in enumerate(z):
                if c == "m" and y - 2 + yy < 13:
                    bild.setze(58 + xx + 1, y - 2 + yy, MOND)
        for n, (sx, sy) in enumerate(((6, 2), (17, 0), (28, 3), (38, 1))):
            if (f // 10 + n) % 4:
                bild.setze(sx, sy, (200, 210, 255))


def glied(n):
    """Mitte des n-ten Glieds, das vorderste hat n = 0."""
    return LINKS + ABST * (N - 1 - n)


def schuh(bild, x, y):
    bild.rechteck(x - 1, y, 2, 1, SCHUH)
    bild.rechteck(x - 1, y + 1, 3, 1, SCHUH)
    bild.rechteck(x - 1, y + 2, 3, 1, KUFE)


def tier(bild, f):
    lauf = f >= LOS
    dx = 0
    if LOS <= f < WEG:
        u = f - LOS
        dx = -round(3 * weich(f, LOS, LOS + 6)) + round(0.42 * max(0, u - 5) ** 2)
    elif WEG <= f < WIEDER:
        return
    elif f >= WIEDER:
        dx = round(-62 + 62 * math.sin(min(1, (f - WIEDER) / (DA - WIEDER)) * math.pi / 2))
    froh = JUBEL <= f < LOS or f >= DA
    for n in range(N - 1, -1, -1):
        x = glied(n) + dx
        t = ERSTER + n * TAKT
        y = 7
        an = f >= t + 8
        if t <= f < t + 10:                             # das Glied hebt sich und schlüpft hinein
            y -= (0, 1, 1, 1, 1, 1, 1, 1, 0, 0)[f - t]
        if lauf:                                        # beim Laufen läuft eine Welle hindurch
            y -= 1 if math.sin(f * 0.5 - n * 1.1) > 0.3 and not froh else 0
        if froh and (f // 5 + n) % 2:
            y -= 1
        scheibe(bild, x, y, 2.1, HELL if n % 2 else DUNKEL)
        if an:
            schuh(bild, x, y + 3)
        else:
            bild.rechteck(x, y + 3, 1, 2, FUSS)
            bild.rechteck(x, y + 5, 2, 1, FUSS)
            if f < t:
                schuh(bild, x, 13)                      # hier wartet er noch auf dem Eis
            else:
                schuh(bild, x, 13 - 3 * (f - t) // 8)
    # Kopf
    x = KOPF + dx
    hoch = 1 if froh and (f // 5) % 2 else 0
    y = 6 - hoch
    scheibe(bild, x, y, 4.1, HELL)
    bild.rechteck(x - 3, y + 3, 7, 1, HELL)
    bild.rechteck(x - 3, y - 4, 7, 2, MUETZE)
    bild.rechteck(x - 1, y - 5, 3, 1, MUETZE)
    blick = -1 if f < FERTIG + 4 else 1
    for ax in (x - 2, x + 2):
        if froh:
            bild.rechteck(ax - 1 + (ax > x), y - 1, 2, 1, AUGE)
        else:
            bild.rechteck(ax - 1 + (ax > x), y - 1, 2, 2, (255, 255, 255))
            bild.setze(ax - 1 + (ax > x) + (1 if blick > 0 else 0), y + (0 if f < FERTIG else -1), AUGE)
    if froh or lauf:
        bild.rechteck(x - 1, y + 2, 4, 1, (190, 20, 60))
        bild.rechteck(x, y + 3, 2, 1, (190, 20, 60))
    else:
        bild.rechteck(x - 1, y + 2, 3, 1, (30, 110, 40))
    if LOS + 5 <= f < WEG:                              # Fahrtwind
        for k in range(3):
            bild.rechteck(max(0, dx + 1 - 5 - 3 * k), 4 + 4 * k, 5, 1, EIS_D)


def extra(bild, f, leer):
    tier(bild, f)
    if f >= WIEDER:                                     # Kufenspuren
        w = round(40 * weich(f, WIEDER, DA))
        bild.rechteck(4, 14, w, 1, EIS_D)


bilder = szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra)
