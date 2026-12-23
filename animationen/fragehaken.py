"""Der Pinguin steht mit leeren Flügeln auf dem Eis und möchte so gern Hockey spielen, da erscheint neben ihm ein großes Fragezeichen. Es fällt herunter, er dreht den Haken um und hat einen Schläger, der Punkt ist der Puck, und er schießt ihn mitten ins Tor."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import weich
from _figurinen import bogen, pinguin, zittern
from _gestalten import huepft
from _raffen import gerafft
from _werkbank import gedreht

NAME = "fragehaken"
TITEL = "Vom Fragezeichen zum Tor"
MODELL = "Opus 5.6"

HIMMEL, EIS, EIS_D = (40, 92, 196), (206, 232, 255), (150, 190, 240)
GELB = (255, 220, 50)
HAKEN = [".yyyy.", "yyyyyy", "yy..yy", "....yy", "...yy.", "..yy..", "..yy..", "..yy.."]
SCHLAEGER = ["yy....", "yy....", "yy....", "yy....", "yy....", "yy....", "yy...y", "yyyyyy", ".yyyy."]
KOMMT, FAELLT, LIEGT, DREHT, HAT, ZIELT, SCHUSS, TOR, ENDE = 14, 48, 60, 76, 100, 132, 148, 168, 254
X, HX = 12, 24
TORX = 53


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        b.rechteck(0, 13, 64, 1, EIS)
        b.rechteck(0, 14, 64, 2, EIS_D)
        for x in (7, 21, 34, 47, 58):
            b.rechteck(x, 14, 3, 1, EIS)


def tor(b, beult=0):
    """Eishockeytor von der Seite: roter Rahmen, weißes Netz."""
    for x in range(TORX, 63):
        for y in range(5, 13):
            if (x + y) % 3 == 0:
                b.setze(x, y, (200, 214, 250))
    for y in range(4, 14):
        b.rechteck(TORX - 1, y, 2, 1, (240, 40, 60))
    b.rechteck(TORX, 4, 9, 1, (240, 40, 60))
    for k in range(10):
        b.setze(TORX + 8 + k // 5 + beult, 4 + k, (240, 40, 60))


def extra(bild, f, leer):
    tor(bild, 1 if TOR <= f < TOR + 8 else 0)
    froh = f >= TOR + 6
    y = 13 - (huepft(f, 2, 10) if froh else 0)
    pinguin(bild, X + (1 if SCHUSS <= f < SCHUSS + 6 else 0), y, f, froh=froh)
    # das große Fragezeichen fällt herunter
    if KOMMT <= f < DREHT:
        p = weich(f, KOMMT, KOMMT + 10)
        fall = weich(f, FAELLT, LIEGT)
        wackel = zittern(f) if FAELLT - 12 <= f < FAELLT else 0
        n = round(8 * p)
        hy = 0 + 5 * fall ** 2
        for k in range(n):
            bild.figur(HX - 3 + wackel, round(hy) + k, [HAKEN[k]], {"y": GELB})
        if p >= 1:
            py = 9 + 3 * min(1, fall * 1.4) ** 2
            bild.rechteck(HX - 1 + wackel + round(4 * weich(f, LIEGT, LIEGT + 8)), round(py), 2, 2, GELB)
    elif f >= DREHT:                                    # umgedreht ist der Haken ein Schläger
        p = weich(f, DREHT, HAT)
        if f < HAT:                                     # eine halbe Drehung in der Luft, auf ihn zu
            gedreht(bild, HX - 5 * p, 8.5 - 2.6 * math.sin(math.pi * p), HAKEN, {"y": GELB}, -math.pi * p)
        else:                                           # der Schaft streckt sich, er hält ihn vor sich
            aus = 0.75 * weich(f, ZIELT, SCHUSS - 5) - 1.25 * weich(f, SCHUSS - 5, SCHUSS + 1) + 0.5 * weich(f, SCHUSS + 5, SCHUSS + 16)
            hub = huepft(f, 2, 10) if froh else 0
            z = SCHLAEGER if f >= HAT + 5 else SCHLAEGER[1:]
            ax, ay = X + 5.5, 8 - hub                   # hier hält ihn der Flügel, um diesen Punkt schwingt er
            dx, dy = 1.5, 13 - (len(z) - 1) / 2 - 8     # Mitte des Musters, bezogen auf die Hand
            c, s = math.cos(aus), math.sin(aus)
            gedreht(bild, ax + dx * c - dy * s, ay + dx * s + dy * c, z, {"y": GELB}, aus)
            bild.rechteck(X + 3, 8 - hub, 3, 1, (52, 62, 122))
        # der Punkt ist der Puck
        px = HX - 1
        c = tuple(round(a + (b - a) * weich(f, DREHT, HAT)) for a, b in zip(GELB, (30, 30, 90)))
        if f < SCHUSS:
            bild.rechteck(round(HX + 3 - 4 * weich(f, HAT, ZIELT)), 12, 2, 2, c)
        else:
            q = min(1, (f - SCHUSS) / (TOR - SCHUSS))
            zx, zy = bogen(q, px, 12, TORX + 5, 8, 0.6)
            if f >= TOR:
                zy = 8 + 4 * min(1, (f - TOR) / 8) ** 2
            bild.rechteck(round(zx), round(zy), 2, 2, c)
            if q < 1:
                bild.rechteck(round(zx) - 5, round(zy), 3, 1, (255, 255, 255))
    if TOR <= f:
        for k in range(9):                              # Jubel um das Tor
            u = f - TOR
            if u < 60:
                a = k * 2 * math.pi / 9
                r = 2 + min(7, u * 0.5)
                sx, sy = TORX + 4 + 1.3 * r * math.cos(a), 4 + r * 0.5 * math.sin(a) + 0.03 * u
                if (f // 4 + k) % 3 and sy < 4 or u < 10:
                    bild.setze(sx, min(3, sy), ((255, 220, 70), (255, 110, 160), (120, 240, 160))[k % 3])
    if froh:
        herz(bild, 26, 2 + (f // 9) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 190)
