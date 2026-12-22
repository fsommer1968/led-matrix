"""Die Maus malt mit dem Rauch ihres kleinen roten Flugzeugs einen großen Katzenkopf an den Nachthimmel und ist sehr stolz, da macht die Rauchkatze die Augen auf und schnappt mit der Pfote nach dem Flugzeug. Doch um Mitternacht kitzelt sie eine Rakete, sie muss niesen und zerstiebt in lauter bunte Wölkchen."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import scheibe, weich
from _raffen import gerafft
from _strahlen import strahlen

NAME = "rauchkatze"
TITEL = "Die Katze aus Rauch"
MODELL = "Opus 5.6"

NACHT = (18, 24, 88)
RAUCH, RAUCH_D = (226, 232, 255), (150, 162, 214)
# Umriss des Katzenkopfs, in einem Zug geflogen
ZUG = ((9, 9), (8, 5), (9, 1), (14, 4), (22, 4), (27, 1), (28, 5), (27, 9), (24, 13), (18, 14), (12, 13), (9, 9))
BUNT = ((255, 90, 120), (255, 200, 60), (100, 230, 130), (90, 170, 255), (220, 110, 255))
MALT0, MALT1, STOLZ, WACHT, TATZE1, TATZE2, RAKETE, KITZEL, NIEST, ENDE = 6, 92, 100, 112, 124, 146, 164, 174, 186, 254


def laengen():
    l = [0]
    for (a, b), (c, d) in zip(ZUG, ZUG[1:]):
        l.append(l[-1] + math.hypot(c - a, d - b))
    return l


LAENGE = laengen()


def ort(p):
    """Punkt auf dem Umriss, p von 0 bis 1."""
    s = p * LAENGE[-1]
    for k in range(len(ZUG) - 1):
        if s <= LAENGE[k + 1] or k == len(ZUG) - 2:
            q = (s - LAENGE[k]) / (LAENGE[k + 1] - LAENGE[k])
            return ZUG[k][0] + (ZUG[k + 1][0] - ZUG[k][0]) * q, ZUG[k][1] + (ZUG[k + 1][1] - ZUG[k][1]) * q
    return ZUG[-1]


PUNKTE = [ort(k / 90) for k in range(91)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)
        for x, y in ((3, 13), (34, 2), (41, 13), (61, 1)):
            b.setze(x, y, (170, 180, 236))
    for n, (t, x, y) in enumerate(((NIEST + 10, 10, 6), (NIEST + 20, 26, 9), (NIEST + 34, 11, 7), (NIEST + 44, 27, 6))):
        strahlen(bild, f, t, x, y, ((255, 250, 210), BUNT[n]), 5, NACHT, 24)


def flugzeug(b, x, y, f, links=False):
    """Roter Doppeldecker mit Maus, 11 breit und 7 hoch; Mitte bei (x, y)."""
    s = -1 if links else 1
    x, y = round(x), round(y)

    def p(dx, dy, br, farbe):
        b.rechteck(x + (dx if s > 0 else -dx - br + 1), y + dy, br, 1, farbe)

    rot, gelb = (250, 50, 70), (255, 205, 60)
    p(-5, -1, 1, rot)
    p(-5, 0, 1, rot)
    p(-5, 1, 9, rot)
    p(-4, 2, 8, (180, 30, 60))
    p(-1, 3, 5, gelb)
    p(-3, 0, 3, (200, 203, 228))                        # die Maus mit Schal
    p(-3, -1, 3, (200, 203, 228))
    p(-3, -2, 1, (255, 120, 160))
    p(-1, -1, 1, (16, 12, 30))
    p(0, 0, 1, (255, 120, 160))
    p(-5 - (f // 4) % 2, 0, 2, (90, 230, 120))
    p(1, -2, 4, gelb)
    p(3, -1, 1, (220, 226, 250))
    p(3, 0, 1, (220, 226, 250))
    if (f // 2) % 2:                                    # der Propeller
        for dy in (-1, 0, 1, 2, 3):
            p(5, dy, 1, (230, 236, 255))
    else:
        p(5, 1, 1, (230, 236, 255))


def extra(bild, f, leer):
    # der Rauch
    n = round(90 * weich(f, MALT0, MALT1) * 0.4 + 90 * 0.6 * min(1, max(0, (f - MALT0) / (MALT1 - MALT0))))
    holt = NIEST - 8 <= f < NIEST
    lebt = f >= WACHT
    if f < NIEST:
        w = 1 if lebt and (f // 12) % 2 else 0
        for k in range(n + 1):
            x, y = PUNKTE[k]
            if holt:
                x = 18 + (x - 18) * 1.08
            c = RAUCH if k % 4 else RAUCH_D
            bild.setze(x, y + (w if y > 6 else 0), c)
            if lebt or k % 3 == 0:
                bild.setze(x + 1, y + (w if y > 6 else 0), RAUCH_D if k % 4 else RAUCH)
        if f >= MALT1:                                  # Schnurrhaare und Nase
            for s in (-1, 1):
                for dy in (0, 2):
                    bild.rechteck(18 + s * 7 - (2 if s < 0 else 0), 9 + dy + w, 3, 1, RAUCH_D)
            bild.rechteck(17, 9 + w, 3, 1, (255, 120, 160))
            bild.setze(18, 10 + w, (255, 120, 160))
            if holt or KITZEL <= f:
                bild.rechteck(17, 11 + w, 3, 2, (90, 30, 80))
            else:
                bild.rechteck(16, 12 + w, 2, 1, RAUCH_D)
                bild.rechteck(19, 12 + w, 2, 1, RAUCH_D)
            for ax in (13, 22):
                if not lebt or holt or f % 46 < 3:
                    bild.rechteck(ax - 1, 7, 3, 1, RAUCH)
                else:                                   # sie macht die Augen auf
                    bild.rechteck(ax - 1, 6, 3, 3, (120, 255, 130))
                    bild.rechteck(ax + (1 if f > TATZE1 - 8 else 0), 6, 1, 3, (10, 20, 40))
        for t, zy in ((TATZE1, 5), (TATZE2, 10)):       # die Tatze schnellt vor
            u = f - t
            if 0 <= u < 14:
                weit = 16 * math.sin(u / 13 * math.pi)
                for q in range(round(weit)):
                    bild.rechteck(29 + q, zy + 3 - round(3 * q / 16), 1, 2, RAUCH if q % 4 else RAUCH_D)
                scheibe(bild, 30 + weit, zy, 1.8, RAUCH)
                for d in (-1, 1):
                    bild.setze(32 + weit, zy + d, (255, 120, 160))
    else:                                               # hatschi – lauter bunte Wölkchen
        u = f - NIEST
        for k in range(0, 91, 5):
            x, y = PUNKTE[k]
            p = min(1, u / 40)
            r = 1.8 * (1 - p) + 0.2
            if p < 1:
                scheibe(bild, 18 + (x - 18) * (1 + 1.5 * p), 8 + (y - 8) * (1 + 1.1 * p) - 1 * p, r, BUNT[(k // 5) % 5])
    # die Rakete kitzelt an der Nase
    if RAKETE <= f < NIEST:
        p = weich(f, RAKETE, KITZEL)
        rx, ry = 20 + (f // 3) % 2, 16 - 3 * p
        bild.rechteck(round(rx), round(ry) - 3, 1, 1, (255, 255, 255))
        bild.rechteck(round(rx), round(ry) - 2, 1, 2, (255, 60, 80))
        bild.rechteck(round(rx), round(ry), 1, 2, (255, 200, 60))
    # das Flugzeug
    if f < MALT1:
        k = min(90, n)
        x, y = PUNKTE[k]
        vor = PUNKTE[min(90, k + 2)][0] - PUNKTE[max(0, k - 2)][0]
        if f < MALT0:
            x, y = -8 + 17 * f / MALT0, 9
        flugzeug(bild, x + (4 if vor >= 0 else -4), min(12, max(2, y - 1)), f, links=vor < -0.3)
        return
    x, y, links = 48, 6, True
    if f < STOLZ + 4:
        p = weich(f, MALT1, STOLZ + 4)
        x, y = 13 + 35 * p, 8 - 2 * p - 4 * p * (1 - p) * 3
        links = False
    else:
        y = 6 + round(math.sin(f * 0.15))
        x += 6 * weich(f, TATZE1 - 2, TATZE1 + 5)
        y += 6 * weich(f, TATZE1 - 2, TATZE1 + 6) - 8 * weich(f, TATZE2 - 3, TATZE2 + 5) + 3 * weich(f, NIEST, NIEST + 14)
        if f >= NIEST:
            x = 54 - 6 * weich(f, NIEST + 16, NIEST + 34) + round(2 * math.sin((f - NIEST) * 0.14))
    flugzeug(bild, x, min(12, max(2, y)), f, links)
    if WACHT + 2 <= f < TATZE1 + 6:
        ausruf(bild, 38, 1)
    if f > NIEST + 26:
        herz(bild, 38, 1 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 220)
