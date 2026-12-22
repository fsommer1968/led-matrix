"""Die kleine Lok zieht einen Christbaum vorbei, Wagen um Wagen, und der Baum hört gar nicht mehr auf, erst auf dem letzten Wagen kommt die Spitze. Als er aufgestellt ist, reicht er bis zum Mond, der sich als Kugel daran hängt."""
import math

from szene import eff, gestalt, szene
from _buehne import huepft, scheibe, weich
from _gestalten import maus
from _raffen import gerafft
from _schwenk import Blick
from _stell import zu

NAME = "langer_baum"
TITEL = "Der allerlängste Christbaum"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCHATTEN, STERN = (16, 24, 96), (225, 232, 250), (120, 136, 192), (180, 190, 240)
TANNE, TANNE_H, STAMM = (0, 135, 55), (60, 200, 100), (150, 88, 44)
MOND = (255, 232, 130)
BUNT = ((250, 50, 60), (255, 215, 60), (80, 170, 255), (255, 100, 200))
LOK, LF = gestalt("lok")
LOK2 = gestalt("lok", "geht")[0]
BLANG, TEMPO = 118, 1.55                                # Länge des liegenden Baums, Fahrt je Bild
AB, STEHT, HINAUF, OBEN, MONDKOMMT, HAENGT, ENDE = 2, 128, 146, 194, 190, 212, 254
FX = 32                                                 # hier steht der Baum später
HOCH = 66                                               # so viele Zeilen ist er hoch


def hinten(bild, f, leer):
    leer.rechteck(0, 0, 64, 14, NACHT)
    leer.rechteck(0, 14, 64, 1, SCHNEE)
    leer.rechteck(0, 15, 64, 1, SCHATTEN)
    bild.rechteck(0, 0, 64, 16, NACHT)
    dy = kamera(f)
    v = Blick(bild, 0, dy)
    v.rechteck(0, 14, 64, 1, SCHNEE)
    v.rechteck(0, 15, 64, 1, SCHATTEN)
    for x, y in ((5, 2), (58, 3), (12, -12), (54, -9), (4, -26), (60, -22), (10, -40), (52, -36), (6, -51), (22, -54)):
        v.setze(x, y, STERN)


def kamera(f):
    return -(HOCH - 9) * weich(f, HINAUF, OBEN)


def halb(q):
    """Halbe Breite des Baums im Abstand q von der Spitze: Stufen von Zweigen."""
    return min(3.4, 1 + 0.55 * (q // 11)) + (q % 11) * 0.26


def zug(bild, f):
    x = -14 + TEMPO * (f - AB)                          # Mitte der Lok
    y = 13
    z = LOK if (f // 3) % 2 else LOK2
    bild.figur(round(x - 9), y - len(z) + 1, z, LF)
    for k in range(3):                                  # Dampf
        u = (f + 6 * k) % 18
        if x < 70:
            bild.rechteck(round(x + 3 - u * 0.9), 3 - u // 6, 2, 2, (190, 200, 240) if u < 10 else (110, 122, 190))
    # die Wagen mit dem Baum: vorn der Stamm, hinten die Spitze
    vorn = round(x - 11)
    for n in range(9):
        wx = vorn - 14 * n
        if -14 < wx < 78:
            bild.rechteck(wx - 12, 11, 13, 1, (235, 60, 70) if n % 2 else (60, 130, 245))
            for r in (-10, -3):
                bild.rechteck(wx + r, 12, 2, 2, (180, 190, 230) if (f // 3) % 2 else (130, 140, 190))
    bild.rechteck(vorn - 5, 6, 5, 3, STAMM)
    for q in range(BLANG):
        px = vorn - 5 - (BLANG - q)
        if 0 <= px < 64:
            h = halb(q)
            o, u = round(6.5 - h), round(6.5 + h)
            bild.rechteck(px, o, 1, min(10, u) - o + 1, TANNE)
            if q % 11 == 10:
                bild.setze(px, o, TANNE_H)
            if q % 9 == 4 and q > 6:
                bild.rechteck(px, 7 + (q // 9) % 3 - 1, 1, 1, TANNE_H)
    # ganz hinten sitzt die Maus
    maus(bild, vorn - 5 - BLANG - 1, 10, f, links=False)


def baum(bild, f):
    """Der stehende Baum: Spitze bei Zeile 13 - HOCH, die Zweige werden nach unten breiter."""
    b = Blick(bild, 0, kamera(f))
    spitze = 11 - HOCH
    steigt = round(20 * (1 - weich(f, STEHT, STEHT + 12)))
    b.rechteck(FX - 2, 12, 5, 2, STAMM)
    for q in range(HOCH + 1):
        y = spitze + q
        if not b.dy <= y < b.dy + 16:
            continue
        h = round(1 + q * 0.2 + (q % 8) * 0.9)
        b.rechteck(FX - h, y + steigt, 2 * h + 1, 1, TANNE)
        if q % 8 == 7:
            b.setze(FX - h, y + steigt, TANNE_H)
            b.setze(FX + h, y + steigt, TANNE_H)
        if q > 6 and q % 4 == 3:                        # bunte Lichter
            lx = FX + round(h * 0.7 * math.sin(q * 1.9))
            c = BUNT[(q // 4) % 4]
            an = (f // 8 + q) % 3
            b.rechteck(lx, y + steigt, 2, 1, c if an else tuple(v // 2 for v in c))
    # der Mond kommt näher und hängt sich als Kugel an den Zweig
    if f >= MONDKOMMT - 40:
        p = weich(f, MONDKOMMT, HAENGT)
        mx, my = 58 - 11 * p, spitze + 3 + 5 * p
        if f >= HAENGT:
            mx += 0.8 * math.sin((f - HAENGT) * 0.25)
        scheibe(b, mx, my, 4.2, MOND)
        rx, ry = round(mx), round(my)
        froh = f >= HAENGT and (f // 12) % 2 or zu(f, 50, 10)
        for s in (-2, 1):
            b.rechteck(rx + s, ry - 1, 2, 1, (110, 60, 40)) if froh else b.rechteck(rx + s, ry - 2, 1, 2, (60, 34, 40))
        b.rechteck(rx - 1, ry + 2, 3, 1, (200, 80, 70))
        b.setze(rx - 2, ry + 1, (200, 80, 70))
        b.setze(rx + 2, ry + 1, (200, 80, 70))
        if f >= HAENGT:
            b.rechteck(rx, ry - 5, 1, 1, (255, 240, 200))
            b.rechteck(FX + 2, ry - 6, rx - FX, 1, TANNE)
            b.rechteck(rx + 2, ry - 7, 1, 1, TANNE_H)
    # die Maus ist mit hinaufgeklettert und winkt an der Spitze
    if f >= OBEN - 30:
        maus(b, FX - 12, 14 - HOCH + 8 - huepft(f, 2, 8) * (f >= HAENGT), f)
        b.rechteck(FX - 16, 15 - HOCH + 8, 14, 1, TANNE)
        b.setze(FX - 16, 15 - HOCH + 8, TANNE_H)
    for dx, dy in ((0, -2), (-1, -1), (0, -1), (1, -1), (-2, 0), (-1, 0), (0, 0), (1, 0), (2, 0)):
        b.setze(FX + dx, spitze + dy + steigt, (255, 220, 70))


def extra(bild, f, leer):
    if f < STEHT:
        zug(bild, f)
    else:
        baum(bild, f)


bilder = gerafft(szene("kammer", [], [eff("herz", HAENGT + 6, 24, 14, 4)], ende=ENDE, hinten=hinten, extra=extra), 236)
