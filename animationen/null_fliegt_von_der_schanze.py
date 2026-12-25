"""Die 3 rodelt den Hang herunter, saust über die kleine Schanze und landet weich im Schnee. Dann kommt die 2 und dann die 1, und die Maus duckt sich darunter und jubelt. Zuletzt rollt die Null wie ein Reifen, sie hüpft über die Schanze und fliegt höher und höher, und oben platzt sie zu einem riesigen goldenen Kreis."""
import math

from szene import szene
from _brotdose import ZIFFERN
from _form import mal
from _gestalten import huepft, maus
from _krimskrams import puffchen
from _raffen import gerafft

NAME = "null_fliegt_von_der_schanze"
TITEL = "Die Null fliegt von der Schanze"
MODELL = "Opus 5.6"

HIMMEL = (22, 32, 104)
SCHNEE, WEISS, SCHATTEN = (232, 238, 255), (252, 253, 255), (160, 180, 238)
GOLD, HELL = (255, 214, 60), (255, 250, 210)
STARTS = ((12, "3", (255, 90, 110)), (66, "2", (110, 220, 255)), (120, "1", (140, 240, 130)))
NULL, ABSPRUNG, PLATZT, ENDE = 174, 210, 236, 312
FAHRT = 60                                              # so lange braucht eine Ziffer von links nach rechts
KANTE, LANDET = 31, 57                                  # Ende der Schanze, hier setzt sie wieder auf


def boden(x):
    """Oberste Schneezeile der Piste: Hang, Mulde, Schanze, Tal."""
    if x < 16:
        return 8 + 6 * max(0, x) / 16
    if x < 22:
        return 14
    if x <= KANTE:
        return 14 - 4 * (x - 22) / (KANTE - 22)
    return 14


def bahn(x):
    """Unterste Zeile einer Ziffer an der Spalte x, im Flug im Bogen über die Maus hinweg."""
    if KANTE < x < LANDET:
        p = (x - KANTE) / (LANDET - KANTE)
        return 9 + 4 * p * p - 12 * p * (1 - p)
    return boden(min(63, max(0, x))) - 1


def ziffer(b, z, x, y, c):
    mal(b, x + 0.5, y - 1, ZIFFERN[z], {"y": c})
    b.rechteck(round(x) - 3, round(y), 8, 1, (255, 150, 60))      # der kleine Schlitten
    b.setze(round(x) + 5, round(y) - 1, (255, 150, 60))


def rad(b, x, y, r, winkel, c=GOLD):
    """Die Null als rollender Reifen, zwei Bildpunkte dick, mit wanderndem Glanz."""
    for py in range(16):
        for px in range(64):
            d = math.hypot(px - x, py - y)
            if r - 1.7 < d <= r + 0.3:
                w = (math.atan2(py - y, px - x) - winkel) % (2 * math.pi)
                b.setze(px, py, HELL if w < 0.9 or math.pi < w < math.pi + 0.9 else c)


def extra(bild, f, leer):
    for e in (bild, leer):
        e.rechteck(0, 0, 64, 16, HIMMEL)
        for x, y in ((24, 2), (12, 1), (61, 4)):
            e.setze(x, y, (190, 200, 250))
        for x in range(64):
            o = round(boden(x))
            e.rechteck(x, o, 1, 16 - o, SCHNEE)
            e.setze(x, o, WEISS)
            e.setze(x, 15, SCHATTEN)
    jubel = False
    for t, z, c in STARTS:
        u = f - t
        if 0 <= u < FAHRT:
            x = -6 + 76 * (u / FAHRT) ** 1.15
            y = bahn(x)
            ziffer(bild, z, x, y, c)
            landet = FAHRT * ((LANDET + 6) / 76) ** (1 / 1.15)
            puffchen(bild, LANDET, 13, round(u - landet), WEISS, 5, 10)
            jubel = jubel or KANTE - 4 < x < 66
    # die Null rollt, springt ab und steigt höher und höher
    if NULL <= f < ABSPRUNG:
        p = (f - NULL) / (ABSPRUNG - NULL)
        x = -5 + (KANTE + 5) * p ** 1.15
        rad(bild, x, boden(max(0, x)) - 4, 3.4, x / 3.4)
    elif ABSPRUNG <= f < PLATZT:
        p = (f - ABSPRUNG) / (PLATZT - ABSPRUNG)
        rad(bild, KANTE + (55 - KANTE) * p, 6 - 2.3 * min(1, 2.6 * p), 3.4, (KANTE + 24 * p) / 3.4)
    elif f >= PLATZT:
        u = f - PLATZT
        for start, c in ((0, GOLD), (20, (255, 110, 130)), (40, (120, 230, 255))):
            q = u - start
            if 0 <= q < 34:                             # goldene Kreise laufen auseinander
                r = 3.4 + 0.34 * q
                for k in range(16):
                    w = k * math.pi / 8 + 0.1
                    for d in range(3 if q < 22 else 1):
                        x, y = 55 + 1.2 * (r - d) * math.cos(w), 4 + (r - d) * 0.8 * math.sin(w)
                        if y < 14 and not (35 < x < 49 and y > 5):
                            bild.setze(x, y, HELL if q < 6 or d == 0 and q < 14 else c)
        jubel = True
    # die Maus sitzt unter der Flugbahn und duckt sich
    drueber = any(0 <= f - t < FAHRT and KANTE - 2 < -6 + 76 * ((f - t) / FAHRT) ** 1.15 < LANDET - 2 for t, _, _ in STARTS)
    hop = 0 if drueber else huepft(f, 2, 9) if jubel and f >= PLATZT else huepft(f, 1, 8) if jubel else 0
    maus(bild, 42, 13 - hop, f, links=f < PLATZT and not drueber, schal=(255, 90, 160), zu_=drueber)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
