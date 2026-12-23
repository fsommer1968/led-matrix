"""Die grüne Schlange sieht schlecht und verliebt sich in eine wunderschöne rot-weiß geringelte Schlange, sie wirft ihr Herzen zu und bekommt doch keine Antwort. Da setzt ihr die Maus eine Brille auf, und sie sieht, dass es nur der Schal des Schneemanns ist, sie wird ganz rot, doch der Schneemann lacht, und sie wickelt sich als zweiter Schal um seinen Hals."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import draussen, weich
from _figurinen import bogen
from _gestalten import maus
from _manege import herzen, schneemann
from _raffen import gerafft

NAME = "brillenschlange"
TITEL = "Die Brillenschlange"
MODELL = "Opus 5.6"

HIMMEL = (84, 150, 238)
GRUEN, GRUEN_H, ROT = (50, 190, 80), (200, 240, 90), (240, 60, 100)
KOMMT, FLIRT, FRAGT, BRILLE, SIEHT, LACHT, WICKELT, FEST, ENDE = 4, 34, 80, 100, 116, 140, 156, 208, 254
SX = 52                                                 # der Schneemann
LANG = 34


def bahn():
    """Weg der Schlange als Punkte im Abstand eines Pixels: am Boden, zum Hals hinauf, herum und wieder heraus."""
    ecken = [(-60, 12), (38, 12), (47, 9), (57, 9), (57, 10), (46, 11), (24, 11)]
    p = []
    for (x0, y0), (x1, y1) in zip(ecken, ecken[1:]):
        n = max(1, round(math.hypot(x1 - x0, y1 - y0)))
        p += [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n) for k in range(n)]
    return p + [ecken[-1]]


WEG = bahn()
S0 = 78                                                 # Kopf bei x = 18


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def schal(b, f):
    """Der Schal weht nach links und sieht fast aus wie eine Schlange."""
    for k in range(17):
        x = SX - 5 - k
        y = 7 + round(1.1 * math.sin(k * 0.5 - f * 0.16) * min(1, k / 5) - min(1.2, k / 5))
        b.rechteck(x, y, 1, 2, (240, 50, 70) if (k // 2) % 2 == 0 else (255, 255, 255))
    b.rechteck(SX - 5, 8, 9, 1, (240, 50, 70))
    for k in range(4):
        b.setze(SX - 4 + 2 * k, 8, (255, 255, 255))


def kopf(b, x, y, f, links, brille, farbe, zunge):
    x, y = round(x), round(y)
    s = -1 if links else 1
    b.rechteck(x - 2, y - 2, 5, 3, farbe)
    b.rechteck(x - 1, y - 3, 3, 1, farbe)
    if brille:
        a = x + s                                       # ein großes rundes Glas
        b.rechteck(a - 1, y - 3, 3, 3, (255, 220, 60))
        b.setze(a, y - 2, (255, 255, 255) if f % 50 < 46 else (120, 90, 60))
        b.setze(a, y - 2, (20, 20, 50))
        b.setze(a - 1, y - 2, (255, 255, 255))
        b.setze(a + 1, y - 2, (255, 255, 255))
        b.setze(x - 2 * s, y - 2, (255, 220, 60))
    else:
        b.rechteck(x + (0 if links else 0), y - 2, 1, 1, (20, 20, 50))
        b.setze(x + s, y - 2, (20, 20, 50))             # die Augen sind zusammengekniffen
    if zunge:
        b.setze(x + 3 * s, y, (255, 60, 110))
        b.setze(x + 4 * s, y + (f // 4) % 2, (255, 60, 110))


def schlange(b, f, s, brille, rot):
    farbe = tuple(round(a + (c - a) * rot) for a, c in zip(GRUEN, ROT))
    n = len(WEG)
    ort = lambda q: WEG[min(n - 1, max(0, round(q)))]
    hoch = 1 - weich(f, WICKELT - 4, WICKELT + 8)       # vorn hebt sie den Hals
    for k in range(LANG, -1, -1):
        q = s - k
        x, y = ort(q)
        if q > 98 + 21 and x > SX - 6 and y > 9.4:      # hinter dem Schneemann
            continue
        if q < 95:
            y += 0.9 * math.sin(k * 0.55 + f * 0.1) - 0.5
        elif q > 130:
            y += 0.9 * math.sin(q * 0.5 - f * 0.16) * min(1, (q - 130) / 6)
        if k < 9 and hoch > 0:
            y -= 4.5 * hoch * (1 - k / 9)
        c = farbe if (k // 2) % 3 else GRUEN_H if rot < 0.5 else (255, 190, 190)
        b.rechteck(round(x), round(y), 1, 2, c)
    x, y = ort(s)
    if hoch > 0:
        y -= 4.5 * hoch
    if s > 130:
        y += 0.9 * math.sin(s * 0.5 - f * 0.16) * min(1, (s - 130) / 6)
    links = s > 122
    if not (x > SX - 7 and s > 119):
        kopf(b, x + (-2 if links else 2), y + 1, f, links, brille, farbe, (f // 12) % 3 == 0)


def extra(bild, f, leer):
    froh = f >= LACHT
    schneemann(bild, SX, 13, f, froh=froh, wackelt=1 if LACHT <= f < WICKELT else 0)
    schal(bild, f)
    s = S0 - 26 + 26 * weich(f, KOMMT, FLIRT)
    if f >= WICKELT:
        s = S0 + (len(WEG) - 1 - S0) * weich(f, WICKELT, FEST)
    rot = weich(f, SIEHT + 8, SIEHT + 16) - weich(f, WICKELT, WICKELT + 14)
    schlange(bild, f, s, f >= BRILLE + 10, rot)
    # sie wirft Herzen, doch die andere sagt nichts
    for k in range(3):
        u = (f - FLIRT - 14 * k) / 14
        if 0 <= u < 1:
            x = 24 + 9 * u
            for dx, dy in ((0, 0), (2, 0), (0, 1), (1, 1), (2, 1), (1, 2)):
                bild.setze(round(x) + dx, 4 - round(3 * math.sin(u * math.pi)) + dy + 1, (255, 60, 120))
    if FRAGT <= f < BRILLE:
        frage(bild, 26, 1, (255, 240, 120))
    if SIEHT <= f < LACHT:
        ausruf(bild, 27, 0, (255, 240, 120))
    # die Maus reitet auf ihrem Rücken und setzt ihr die Brille auf
    x = 5 - 26 * (1 - weich(f, KOMMT, FLIRT))
    frei = s - LANG > 66                                # die Schlange ist unter ihr davongekrochen
    maus(bild, x, 13 if frei else 11 + round(0.7 * math.sin(f * 0.1)), f, versatz=5)
    if BRILLE - 14 <= f < BRILLE + 10:
        p = min(1, max(0, (f - BRILLE) / 10))
        bx, by = bogen(p, 10, 5, 21, 6, 2)
        bx, by = round(bx), round(by)
        bild.rechteck(bx - 1, by - 1, 3, 3, (255, 220, 60))
        bild.setze(bx, by, (255, 255, 255))
    if f >= FEST:
        herzen(bild, f, FEST, ((21, 4),), farbe=(255, 60, 120))

bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
