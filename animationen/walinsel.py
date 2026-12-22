"""Zwei Pinguine entdecken eine kleine dunkle Insel und stecken stolz ihre Fahne hinein. Da geht in der Insel ein Auge auf, der Wal bläst eine Fontäne, und die beiden fahren jubelnd auf ihm davon."""
import math

from szene import eff, szene
from _buehne import weich

NAME = "walinsel"
TITEL = "Die Walinsel"
MODELL = "Opus 5.6"

HIMMEL, WOLKE, MEER, MEER_D, SCHAUM = (70, 160, 235), (235, 245, 255), (0, 80, 180), (0, 50, 130), (190, 225, 255)
WAL, WAL_H, AUGE, WEISS = (44, 52, 92), (80, 92, 140), (8, 8, 16), (255, 255, 255)
MAST, TUCH, TROPFEN = (150, 90, 30), (255, 60, 150), (225, 245, 255)
F = {"k": (16, 18, 44), "w": (255, 255, 255), "o": (255, 130, 0), "r": (230, 20, 40), "g": (255, 210, 0)}
PINGU = ["..m..", ".mmm.", ".kkk.", "kwkoo", "kwwk.", "kwwk.", ".oo.."]
HOCH = ["..m..", ".mmm.", "kkkkk", ".wkoo", ".wwk.", ".wwk.", ".oo.."]
MX, RUND = 34, 17                                       # Mitte und halbe Breite des Walrückens
SPRUNG1, SPRUNG2, TRAGEN, STECKT, STOLZ, AUGE_T, SCHRECK, BLAEST, FAEHRT, ENDE = 22, 34, 48, 62, 72, 96, 108, 124, 146, 246


def hinten(bild, f, leer):
    weg = 0 if f < FAEHRT else 18 * weich(f, FAEHRT, FAEHRT + 60) + max(0, f - FAEHRT - 60) * 0.5
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 11, HIMMEL)
        for x0, y in ((8, 2),):                 # die Wolken ziehen vorbei, wenn der Wal schwimmt
            x = round((x0 + weg) % 80) - 8
            b.rechteck(x, y, 9, 1, WOLKE)
            b.rechteck(x + 2, y - 1, 5, 1, WOLKE)
        b.rechteck(0, 11, 64, 5, MEER)
        b.rechteck(0, 14, 64, 2, MEER_D)


def ruecken(x, f):
    """Oberkante des Walrückens an der Stelle x."""
    d = abs(x - MX) / RUND
    hebt = weich(f, AUGE_T - 4, BLAEST) * 1.0
    wiegt = 0.6 * math.sin((f - FAEHRT) * 0.17) if f >= FAEHRT else 0
    return 11 - 3.6 * math.sqrt(max(0, 1 - d * d)) - hebt * (1 if d < 0.9 else 0) + wiegt


def wal(bild, f):
    for x in range(MX - RUND, MX + RUND + 1):
        y = round(ruecken(x, f))
        bild.rechteck(x, y, 1, max(0, 13 - y), WAL)
    if f >= AUGE_T:                                     # links geht ein Auge auf
        u = f - AUGE_T
        lacht = f >= FAEHRT
        zu = u < 4 or (f % 47 < 3)
        ax = MX - 13
        if lacht:
            for dx, y in ((0, 11), (1, 10), (2, 11)):
                bild.setze(ax + dx, y, WEISS)
        elif zu:
            bild.rechteck(ax, 11, 3, 1, WAL_H)
        else:
            bild.rechteck(ax, 10, 3, 2, WEISS)
            bild.rechteck(ax + 1 + (1 if u % 40 > 14 else 0), 10, 1, 2, AUGE)
    if f >= BLAEST - 6:                                 # und rechts taucht die Schwanzflosse auf
        p = weich(f, BLAEST - 6, BLAEST + 8)
        s = round(0.9 * math.sin(f * 0.25)) if f >= FAEHRT else 0
        y = round(13 - 7 * p) + s
        for k, z in enumerate(("ww.....ww", ".wwwwwwww", "..wwwww..", "...www...", "...ww....", "..ww.....")):
            if y + k < 13:
                for dx, c in enumerate(z):
                    if c != ".":
                        bild.setze(MX + RUND + 2 + dx, y + k, WAL)


def wellen(bild, f):
    v = f * (0.12 if f < FAEHRT else 0.45)
    for k in range(4):
        x = round((k * 17 + v) % 68) - 2
        bild.rechteck(x, 12 if k % 2 else 13, 3, 1, SCHAUM)
    if f >= FAEHRT:                                     # die Bugwelle
        for k in range(3):
            bild.setze(MX - RUND - 1 - k, 11 - (k + f // 3) % 2, WEISS)


def fahne(bild, f):
    if f < TRAGEN:
        return None
    if f < STECKT:
        p = weich(f, TRAGEN, STECKT)
        x, y = 30 + 5 * p, 7
    else:
        x, y = 35, round(ruecken(35, f)) - 1
    h = 7
    x = round(x)
    bild.rechteck(x, y - h + 1, 1, h, MAST)
    schnell = f >= FAEHRT
    for dx in range(1, 7):
        w = (f // (4 if schnell else 9)) % 2 * (dx > 3)
        bild.rechteck(x + dx, max(0, y - h + 1 + w), 1, 3, TUCH)
    return x


def pinguine(bild, f):
    for k, (t, ziel, farbe) in enumerate(((SPRUNG1, 28, (0, 170, 80)), (SPRUNG2, 22, (255, 200, 0)))):
        if f < t:                                       # sie schwimmen heran, nur der Kopf schaut heraus
            x = -6 + 20 * weich(f, 0, SPRUNG1) - 7 * k
            if x > -5:
                bild.figur(round(x), 9 + (f // 6) % 2, PINGU[:4 - (f // 6) % 2], {**F, "m": farbe})
            continue
        p = min(1, (f - t) / 12)
        x = 14 - 7 * k + (ziel - 14 + 7 * k) * p
        boden = round(ruecken(x + 2, f)) - 1
        y = 12 + (boden - 12) * p - 12 * p * (1 - p)
        z = PINGU
        jubelt = STOLZ <= f < AUGE_T or f >= FAEHRT + 6
        if jubelt:
            y -= round(1.6 * abs(math.sin((f + 5 * k) * 0.3)))
            z = HOCH if (f // 5 + k) % 2 else PINGU
        elif SCHRECK <= f < FAEHRT:                     # huch, es wackelt!
            x += (f // 2) % 2
            z = HOCH
        bild.figur(round(x), max(0, round(y) - 6), z, {**F, "m": farbe})


def fontaene(bild, f):
    if f < BLAEST:
        return
    u = f - BLAEST
    hoch = min(8, u * 1.2) if f < FAEHRT + 10 else 4 + 3 * abs(math.sin(f * 0.12))
    x = 43
    unten = round(ruecken(x, f)) - 1
    for k in range(round(hoch)):
        if unten - k >= 1:
            bild.rechteck(x - (k % 2), unten - k, 2, 1, TROPFEN)
    oben = max(0, round(unten - hoch))
    for k in range(8):                                  # oben fällt das Wasser nach beiden Seiten
        v = (f * 0.7 + k * 2.3) % 9
        s = -1 if k % 2 else 1
        y = oben + 0.16 * v * v
        if u > 6 and y < 10:
            bild.setze(x + s * (1 + v * 0.8), y, TROPFEN)


def extra(bild, f, leer):
    pinguine(bild, f)
    fahne(bild, f)
    wal(bild, f)
    fontaene(bild, f)
    wellen(bild, f)


bilder = szene("kammer", [], [eff("ausruf", SCHRECK, 13, 17, 1), eff("herz", FAEHRT + 20, 26, 10, 5)], ende=ENDE, hinten=hinten, extra=extra)
