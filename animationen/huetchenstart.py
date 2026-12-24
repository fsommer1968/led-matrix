"""Maus, Pinguin und Bär tragen spitze Partyhütchen, da schlägt es Mitternacht, und aus den Hütchen sprüht es, und sie heben ab wie Raketen. Das erste platzt rot, das zweite blau, doch das dritte fliegt bis zum Mond und setzt sich ihm auf den Kopf, und er strahlt."""
import math

from szene import szene
from _buehne import weich
from _figurinen import zittern
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _sammelsurium import baerchen, mond
from _schwenk import Blick
from _setzkasten import SCHATTEN, SCHNEE, feuerblume, pingu, sternenfeld

NAME = "huetchenstart"
TITEL = "Hütchen, hebt ab"
MODELL = "Opus 5.6"

HIMMEL = (14, 20, 80)
STERNE = [(x, y) for x, y in sternenfeld(26, -34, 8) if not (22 < x < 42 and y < -14)]
HUT = ["..w..", "..c..", ".cdc.", ".ccc.", "ccdcc"]
FARBEN = (((255, 80, 100), (255, 226, 110)), ((80, 180, 255), (240, 246, 255)), ((180, 110, 255), (255, 226, 110)))
KOEPFE = ((10, 8), (31, 5), (53, 6))                    # Mitte und unterste Zeile der Hütchen
MONDX, MONDY = 32, -24
START, DREI, SITZT, ENDE = (42, 78, 118), 118, 180, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)


def hut(b, x, y, n):
    c, d = FARBEN[n]
    mal(b, x + 0.5, y, HUT, {"w": (255, 255, 255), "c": c, "d": d})


def glut(b, x, y, f, lang):
    """Funken sprühen unten aus dem Hütchen."""
    for k in range(lang):
        b.setze(x - 1 + (k * 2 + f) % 3, y + 1 + k, ((255, 255, 220), (255, 214, 60), (255, 130, 40), (220, 70, 40))[min(3, k * 4 // max(1, lang))])


def drittes(f):
    """Ort des dritten Hütchens auf dem Weg vom Bären zum Mond."""
    x, y = KOEPFE[2]
    ziel = MONDY - 5
    p = min(1, (f - DREI) / (SITZT - DREI))
    if p < 0.8:
        q = p / 0.8
        return x + (MONDX + 7 - x) * weich(q, 0.2, 1), y + (ziel - 3 - y) * q ** 1.4
    q = (p - 0.8) / 0.2                                 # oben neigt es sich herüber und setzt sich
    return MONDX + 7 * (1 - q), ziel - 3 + 3 * q * q


def extra(bild, f, leer):
    kam = max(-33, min(0, drittes(f)[1] - 7)) if f >= DREI else 0      # der Blick folgt dem dritten Hütchen hinauf
    b = Blick(bild, 0, kam)
    for x, y in STERNE:
        b.setze(x, y, (190, 200, 250))
    b.rechteck(0, 14, 64, 1, SCHNEE)
    b.rechteck(0, 15, 64, 1, SCHATTEN)
    weg = [f >= t for t in START]
    maus(b, 10, 13, f, zu_=False)
    pingu(b, 31, 13, f)
    baerchen(b, 53, 13, f, staunt=any(weg))
    # die Hütchen sitzen, zittern und heben ab
    for n, (x, y) in enumerate(KOEPFE):
        t = START[n]
        if f < t:
            sprueht = f >= t - 14
            hut(b, x + (zittern(f) if sprueht else 0), y, n)
            if sprueht:
                for s in (-1, 1):
                    b.setze(x + s * (3 + f % 2), y - (f // 2) % 2, (255, 214, 60))
        elif n < 2:                                     # schräg hinauf in die Lücke rechts daneben, dort platzt es
            u = f - t
            zx, zy = x + 11, 4
            if u < 16:
                p = u / 16
                hx, hy = x + (zx - x) * p * p, max(4, y - (y - 5) * p - math.sin(p * math.pi))
                hut(b, hx, hy, n)
                glut(b, hx, hy, f, 3)
            feuerblume(b, u - 16, zx, zy, FARBEN[n][0], 4, 30)
            feuerblume(b, u - 20, zx, zy, FARBEN[n][1], 2, 20)
        else:
            hx, hy = drittes(f)
            hut(b, hx, hy, n)
            if (f - t) / (SITZT - t) < 0.8:
                glut(b, hx, hy, f, 5)
    if kam < -2:
        froh = f >= SITZT
        mond(b, MONDX, MONDY, 4.3, f, zu_=froh and (f // 14) % 3 == 0, mund="froh" if froh else "zu")
        if f >= SITZT + 4:                            # er strahlt
            for k in range(8):
                w = k * math.pi / 4 + 0.39
                if (f // 6 + k) % 2:
                    b.setze(MONDX + 7.4 * math.cos(w), MONDY + 6.4 * math.sin(w), (255, 236, 150))
            for n, (x, c) in enumerate(((10, (255, 80, 100)), (54, (80, 180, 255)), (12, (120, 240, 130)), (52, (255, 130, 220)))):
                feuerblume(b, f - SITZT - 6 - 15 * n, x, MONDY - 1, c, 4, 30)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 185)
