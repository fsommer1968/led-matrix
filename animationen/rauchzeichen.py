"""Zwei kleine Häuser unterhalten sich mit Rauchzeichen, das eine schickt Kringel, das andere Sterne. Dann pustet jedes ein halbes Herz in den Himmel, die beiden Hälften finden sich, und die Häuser werden rot um die Fenster."""
import math

from szene import eff, szene
from _buehne import huepft, weich
from _stell import zu

NAME = "rauchzeichen"
TITEL = "Die Rauchzeichen"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (34, 40, 118), (232, 238, 255), (140, 156, 215)
FENSTER, PUPILLE, TUER, KAMIN = (255, 226, 110), (30, 20, 50), (110, 50, 40), (176, 84, 66)
HAEUSER = ((9, (240, 130, 70), (190, 80, 50)), (54, (80, 170, 220), (40, 110, 170)))
RING = [".xxx.", "x...x", "x...x", "x...x", ".xxx."]
STERN = ["..x..", "xxxxx", ".xxx.", ".x.x."]
HERZ = [".xxx...xxx.", "xxxxx.xxxxx", "xxxxxxxxxxx", "xxxxxxxxxxx", ".xxxxxxxxx.", "..xxxxxxx..", "...xxxxx...", "....xxx....", ".....x....."]
RAUCH, RAUCH_W, ROSA, ROT = (214, 224, 250), (255, 236, 170), (255, 150, 185), (255, 70, 110)
# (Beginn, von links?, Zeichen, Farbe)
ZEICHEN_ = ((14, True, RING, RAUCH), (28, True, RING, RAUCH), (56, False, STERN, RAUCH_W), (70, False, STERN, RAUCH_W), (98, True, RING, RAUCH), (98, False, STERN, RAUCH_W))
FLUG, HAELFTE, TRIFFT, ROT_T, ENDE = 40, 142, 180, 188, 250


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        for x, y in ((3, 1), (31, 11), (60, 1), (24, 13), (41, 12)):
            b.setze(x, y, (130, 142, 210))
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def haus(bild, f, n):
    """Kleines Haus mit Fensteraugen; es zieht sich zusammen, bevor es pustet."""
    x, wand, dach = HAEUSER[n]
    links = n == 0
    pustet = any(t - 7 <= f < t for t, l, _, _ in ZEICHEN_ if l == links) or HAELFTE - 8 <= f < HAELFTE
    hoch = 1 if pustet else 0
    froh = f >= ROT_T
    if froh:
        hoch = -huepft(f + 6 * n, 1, 9)
    y = 9 + hoch                                        # oberste Wandzeile
    bild.rechteck(x - 6, y, 13, 14 - y, wand)
    for k in range(3):                                  # Dach mit Schnee
        b = 8 - 2 * k
        bild.rechteck(x - b, y - 1 - k, 2 * b + 1, 1, dach)
    bild.rechteck(x - 4, y - 3, 9, 1, SCHNEE)
    kx = x + 3 if links else x - 5                      # der Schornstein steht innen
    bild.rechteck(kx, y - 6, 3, 4, KAMIN)
    bild.rechteck(kx, y - 6, 3, 1, SCHNEE)
    s = 1 if links else -1
    for e in (-4, 2):                                   # Fensteraugen schauen hinüber
        if froh or pustet or zu(f, 53, 10 + 24 * n):
            bild.rechteck(x + e, y + 1, 3, 2, wand)
            bild.rechteck(x + e, y + 2, 3, 1, PUPILLE)
        else:
            bild.rechteck(x + e, y + 1, 3, 2, FENSTER)
            bild.setze(x + e + 1 + s, y + 2, PUPILLE)
            bild.setze(x + e + 1 + s, y + 1, PUPILLE)
    if froh:                                            # rot um die Fenster
        bild.rechteck(x - 5, y + 3, 2, 1, ROT)
        bild.rechteck(x + 4, y + 3, 2, 1, ROT)
    bild.rechteck(x - 1, 14 - 2, 3, 2, TUER if not froh else (150, 30, 60))
    return kx + 1, y - 7


def mal_mitte(bild, x, y, zeilen, farbe, p=1):
    """Zeichen mit der Mitte bei (x, y); p < 1: noch klein."""
    h, b = len(zeilen), len(zeilen[0])
    for dy, z in enumerate(zeilen):
        for dx, c in enumerate(z):
            u, v = dx - (b - 1) / 2, dy - (h - 1) / 2
            if c == "x" and math.hypot(u, v) <= 9 * p:
                bild.setze(round(x + u * min(1, 0.4 + p)), round(y + v * min(1, 0.4 + p)), farbe)


def extra(bild, f, leer):
    muendung = [haus(bild, f, n) for n in range(2)]
    for t, links, z, farbe in ZEICHEN_:
        u = (f - t) / FLUG
        if 0 <= u < 1:
            a, b = muendung[0] if links else muendung[1]
            ziel = 41 if links else 22
            x = a + (ziel - a) * u
            y = max(2, b - 6 * u) + 0.8 * math.sin(f * 0.3)
            y = max(2 if len(z) > 4 else 1.5, y)
            if (t == 98):                               # die beiden begegnen sich in der Mitte
                y += 4.6 * math.sin(math.pi * u) * (1 if links else 0)
            if u < 0.86 or (f // 2) % 2:                # verweht am Ende
                mal_mitte(bild, x, y, z, farbe, min(1, 0.2 + u * 5))
    # die beiden Herzhälften
    if f >= HAELFTE:
        p = weich(f, HAELFTE, TRIFFT)
        ganz = f >= TRIFFT
        puls = 1 if ganz and (f // 8) % 3 == 0 else 0
        for dy, z in enumerate(HERZ):
            for dx, c in enumerate(z):
                if c != "x":
                    continue
                for links in (True, False):
                    if (dx <= 5) != links if dx != 5 else not links:
                        continue
                    a, b = muendung[0] if links else muendung[1]
                    ox = (a - 28 if links else a - 35) * (1 - p)
                    x, y = 26 + dx + ox, 1 + dy + (b - 7) * (1 - p) * 0.4
                    if p < 0.35 and math.hypot(dx - (2.5 if links else 7.5), dy - 4) > 1 + 12 * p:
                        continue
                    farbe = (ROT if not puls else ROSA) if ganz else RAUCH if p < 0.6 else ROSA
                    if ganz and dy in (1, 2) and dx in (2, 3):
                        farbe = (255, 220, 235)
                    bild.setze(x, y, farbe)


bilder = szene("kammer", [], [eff("frage", 46, 9, 22, 4), eff("stern", TRIFFT, 12, 22, 9), eff("stern", TRIFFT, 12, 41, 9)], ende=ENDE, hinten=hinten, extra=extra)
