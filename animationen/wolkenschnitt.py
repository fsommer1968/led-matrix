"""Eine struppige graue Wolke sieht vor lauter Haaren nichts mehr, da steigt die Maus mit der großen Schere auf die Rollleiter, und das Kind schiebt sie unter der Wolke entlang. Die Schnipsel fallen als Schnee auf die Wiese, und als die Wolke wieder etwas sieht, wird sie rosa und herzförmig vor Freude."""
import math

from basis import mischen
from szene import eff, szene
from _buehne import huepft, weich
from _form import oval
from _figurinen import kind
from _gestalten import maus
from _raffen import gerafft
from _stell import zu

NAME = "wolkenschnitt"
TITEL = "Der Wolkenschnitt"
MODELL = "Opus 5.6"

HIMMEL = (44, 96, 200)
WIESE, WIESE_D, SCHNEE, SCHNEE_D = (60, 150, 80), (36, 100, 60), (245, 248, 255), (170, 190, 240)
HAAR, HAAR_H, WOLKE = (128, 138, 176), (164, 174, 208), (226, 232, 248)
ROSA = (255, 130, 180)
CX, L, R = 38, 24, 52                                   # Wolke: Mitte, linker und rechter Rand
AN, LOS, FERTIG, SIEHT, HERZ, ENDE = 34, 46, 160, 170, 190, 254


def lang(x):
    """Bis zu welcher Zeile hängen die Haare in dieser Spalte?"""
    return (9, 7, 8, 6, 9, 7, 8, 10, 7, 8, 6, 9)[x % 12] - (2 if abs(x - CX) > 11 else 0)


def schere_x(f):
    return 4 + 18 * weich(f, 6, AN) + (R + 3 - 22) * min(1, max(0, (f - LOS) / (FERTIG - LOS))) + 10 * weich(f, FERTIG, HERZ - 6)


def mitte(f):
    """Die fertige Wolke schwebt nach links, dort ist Platz für ein Herz."""
    return CX - round(14 * weich(f, FERTIG, HERZ - 4))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, WIESE)
        b.rechteck(0, 15, 64, 1, WIESE_D)
    if f > LOS:                                         # wo geschnitten ist, liegt Schnee
        bis = round(schere_x(f)) - 1
        if f < FERTIG:
            bild.rechteck(L - 2, 14, max(0, bis - L + 2), 1, SCHNEE)
        else:
            weit = round(14 * weich(f, FERTIG, FERTIG + 20))
            bild.rechteck(L - 2 - 2 * weit, 14, R - L + 5 + 4 * weit, 1, SCHNEE)
            bild.rechteck(L - 2 - 2 * weit, 15, R - L + 5 + 4 * weit, 1, SCHNEE_D)


def herz(bild, cx, cy, gross, farbe):
    """Herz, wächst mit gross (0 bis 1)."""
    s = 0.133 + 0.05 * (1 - gross)
    for y in range(-8, 10):
        for x in range(-11, 12):
            u, v = x * s, -y * s * 1.2 + 0.18
            if (u * u + v * v - 1) ** 3 - u * u * v ** 3 <= 0 and cy + y < 14:
                bild.setze(cx + x, cy + y, farbe)


def extra(bild, f, leer):
    sx = schere_x(f)
    dreht = weich(f, HERZ, HERZ + 12)
    # die Wolke, darüber die Haare, soweit noch nicht geschnitten
    cx = mitte(f)
    if dreht < 1:
        farbe = mischen(WOLKE, ROSA, weich(f, SIEHT + 6, HERZ))
        oval(bild, cx, 2, 13, 2.4, farbe)
        oval(bild, cx - 5, 1, 6, 2.5, farbe)
        oval(bild, cx + 6, 1, 6, 2.5, farbe)
    if dreht > 0:
        herz(bild, cx, 7, dreht, ROSA)
    ay = 2 if dreht < 1 else 4
    offen = not (zu(f, 34, 12) or f > HERZ + 14 and (f // 11) % 2)
    for s in (-1, 1):
        ax = cx + (3 if s > 0 else -4)
        bild.rechteck(ax, ay + (0 if offen else 1), 2, 2 if offen else 1, (30, 24, 60))
        if dreht == 1:                                  # rote Backen
            bild.rechteck(ax + 2 * s, ay + 3, 2, 1, (255, 80, 130))
    if f > SIEHT + 4:
        bild.rechteck(cx - 1, ay + (4 if dreht == 1 else 2), 3, 1, (200, 40, 90))
        if dreht == 1:
            bild.setze(cx - 2, ay + 3, (200, 40, 90))
            bild.setze(cx + 2, ay + 3, (200, 40, 90))
    for x in range(L - 2, R + 3):
        if f < FERTIG and x > sx + 1:
            weht = round(0.8 * math.sin(f * 0.09 + x * 0.5))
            rand = max(0, abs(x - CX) - 9) // 2         # rundlich wie eine Wolke
            for y in range(rand, lang(x) + 1):
                c = HAAR_H if (x + (y + 1) // 2 + (y // 3) % 2) % 3 == 0 else HAAR
                bild.setze(x + (weht if y > 5 else 0), y, c)
    # Schnipsel fallen als Schneeflocken
    if LOS + 6 < f < FERTIG + 24:
        for k in range(7):
            t0 = LOS + 6 + 16 * k
            for r in range(2):
                u = f - t0 - 5 * r
                if 0 <= u < 26:
                    x0 = schere_x(t0 + 5 * r) - 1 - 2 * r
                    y = 6 + u * 0.32
                    if y < 14 and x0 > L - 3:
                        bild.rechteck(round(x0 + 1.2 * math.sin(u * 0.3 + k)), round(y), 2 if r else 1, 1, SCHNEE)
    # das Kind schiebt die Rollleiter mit der Maus
    schiebt = AN > f > 6 or LOS < f < HERZ - 6
    froh = f > HERZ
    lx = sx - 9
    for y in range(9, 13):                              # Leiter auf Rollen
        bild.setze(lx - 2 - (y - 9) // 2, y, (255, 205, 90))
        bild.setze(lx + 2 + (y - 9) // 2, y, (255, 205, 90))
    bild.rechteck(round(lx) - 2, 9, 5, 1, (255, 205, 90))
    bild.rechteck(round(lx) - 2, 11, 5, 1, (255, 205, 90))
    for s in (-4, 3):
        bild.setze(lx + s + 0.5, 13, (90, 60, 110))
    maus(bild, lx, 8 - (huepft(f, 1, 7) if froh else 0), f, schal=(255, 90, 110))
    kind(bild, lx - 8, 13 - (huepft(f, 2, 9) if froh else 0), f, geht=schiebt, froh=froh)
    if f < HERZ:                                        # die große Schere schnappt auf und zu
        auf = (f // 4) % 2 if LOS < f < FERTIG else 0
        x, y = round(lx) + 4, 6
        bild.rechteck(x - 1, y - 1, 2, 1, (255, 70, 80))
        bild.rechteck(x - 1, y + 1, 2, 1, (255, 70, 80))
        bild.setze(x + 1, y, (250, 250, 255))
        for k in range(1, 4):
            bild.setze(x + 1 + k, y - (k // 2 + 1 if auf else 0), (250, 250, 255))
            bild.setze(x + 1 + k, y + (k // 2 + 1 if auf else 0), (250, 250, 255))


bilder = gerafft(szene("kammer", [], [eff("frage", 14, 18, 57, 2), eff("herz", HERZ + 14, 26, 43, 4)], ende=ENDE, hinten=hinten, extra=extra), 236)
