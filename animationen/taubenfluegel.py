"""Dem riesigen Christbaum fehlt oben der Stern, und der kleine Bär hüpft und streckt sich, doch er kommt nicht einmal bis zu den unteren Zweigen. Da setzen sich ihm zwei weiße Tauben auf die Schultern und schlagen mit den Flügeln, und auf einmal kann er fliegen. Höher und höher geht es an allen Lichtern vorbei, bis er den Stern auf die Spitze setzt."""
import math

from szene import szene
from _buehne import weich
from _form import mal
from _gestalten import huepft
from _krimskrams import wegpunkt
from _raffen import gerafft
from _sammelsurium import baerchen, mond
from _setzkasten import SCHATTEN, SCHNEE, sternenfeld
from _wunderkammer import schaubaer

NAME = "taubenfluegel"
TITEL = "Zwei Tauben als Flügel"
MODELL = "Opus 5.6"

HIMMEL, GELB, KERN, WEISS, GRAU = (16, 26, 92), (255, 214, 60), (255, 250, 200), (255, 255, 255), (190, 204, 244)
GRUEN, GRUEN_H, STAMM = (0, 140, 64), (70, 210, 110), (206, 128, 76)
SPITZE, BAUM = -27, 47                                  # Zeile der Baumspitze und Mitte des Baums
HOCH = 33                                               # so viele Zeilen wandert der Blick nach oben
MUEDE, TAUBEN, LANDEN, HEBT, OBEN, STECKT, LEUCHTET, ENDE = 72, 90, 116, 130, 198, 218, 224, 276
STERNE = sternenfeld(20, -32, 9, 65)
BUNT = ((255, 70, 80), (255, 214, 60), (90, 190, 255), (255, 120, 220))
TAUBE = {1: [".w.....", "ww.....", "www....", ".wwwww.", "..wwwko", "..wwww."], 2: [".......", ".......", "....ww.", ".wwwwko", "wwwwww.", ".gg...."]}


def blick(f):
    return round(HOCH * weich(f, HEBT + 6, OBEN))


def halb(y):
    """Halbe Breite des Baums in der Zeile y (Weltzeile, Spitze oben): lauter Zweigstufen."""
    d = y - SPITZE
    if d < 0 or y > 12:
        return -1
    return min(14, 1 + d // 4 + d % 5)


def landschaft(b, kam, f, an):
    b.rechteck(0, 0, 64, 16, HIMMEL)
    for x, y in STERNE:
        b.setze(x, y + round(kam * 0.8), (190, 204, 255))
    for zeile in range(16):
        y = zeile - kam
        h = halb(y)
        if h >= 0:
            b.rechteck(BAUM - h, zeile, 2 * h + 1, 1, GRUEN)
            if h > halb(y + 1) and h > 1:               # hell sind die Enden der Zweige
                b.setze(BAUM - h, zeile, GRUEN_H)
                b.setze(BAUM + h, zeile, GRUEN_H)
        elif y == 13:
            b.rechteck(BAUM - 1, zeile, 3, 1, STAMM)
        if 1 < h and y % 4 == 1:                        # bunte Kugeln
            for k, x in enumerate(range(-h + 2, h, 5)):
                c = BUNT[(y // 4 + k) % 4]
                b.setze(BAUM + x, zeile, c if not an or (f // 7 + k + y) % 3 else WEISS)
    if 14 + kam < 16:
        b.rechteck(0, 14 + kam, 64, 1, SCHNEE)
        b.rechteck(0, 15 + kam, 64, 1, SCHATTEN)


def hinten(bild, f, leer):
    landschaft(bild, blick(f), f, f >= LEUCHTET)
    landschaft(leer, 0, 0, False)                       # Anfang und Ende blenden über dasselbe Bild


def fluegel(b, x, y, seite, oben):
    """Taube, die an der Schulter sitzt und mit ausgebreitetem Flügel schlägt; seite -1 links, 1 rechts."""
    x, y = round(x), round(y)
    b.rechteck(x + (seite if seite > 0 else seite - 1), y - 2, 2, 3, WEISS)      # Leib an der Schulter
    kx = x + seite * 2
    b.rechteck(min(kx, kx + seite), y - 4, 2, 2, WEISS)
    b.setze(kx + (seite > 0), y - 3, (30, 20, 60))
    b.setze(kx + 2 * seite, y - 3, (255, 150, 60))
    for k in range(5):
        fy = y - 1 - k if oben else y - 1 + k // 2
        b.rechteck(x + seite * (3 + k), fy - (k < 3), 1, 3 - (k > 2), WEISS if k < 4 else GRAU)


def stern(b, x, y, gross=False):
    mal(b, x + 0.5, y + 2, ["..s..", "sssss", ".sks.", ".sss.", "s...s"], {"s": GELB, "k": KERN})
    if gross:
        for dx, dy in ((-5, 0), (5, 0), (-4, -3), (4, -3)):
            b.setze(x + dx, y + dy, (255, 240, 160))


def extra(bild, f, leer):
    kam = blick(f)
    if kam > 12:                                        # oben wartet der Mond
        mond(bild, 8, 6 - HOCH + kam, 5, f, blick=1, mund="froh")
    x = wegpunkt(f, ((HEBT, 17), (OBEN - 6, 24), (STECKT - 4, 33), (STECKT + 4, 33), (LEUCHTET + 8, 29)))
    y = 13
    if 14 <= f < MUEDE - 6:                             # er hüpft und hüpft
        y = 13 - huepft(f - 14, 3, 13)
    if f >= HEBT:
        y = 13 - 1.4 * weich(f, HEBT, HEBT + 12) + round(math.sin((f - HEBT) / 7)) * (f > HEBT + 16) * (f < OBEN)
    froh = f >= HEBT + 8
    if froh and f < STECKT - 8 or f >= LEUCHTET:
        baerchen(bild, x, y, f, froh=True)
    else:
        schaubaer(bild, x, y, f, blick=2 if TAUBEN + 4 <= f < LANDEN or 14 <= f < MUEDE - 6 else 1 if f >= HEBT else 0, zu_=MUEDE <= f < TAUBEN)
    # der Stern liegt ihm auf dem Kopf, bis er ihn auf die Spitze setzt
    zx, zy = BAUM, SPITZE - 2 + kam
    if f < STECKT - 6:
        stern(bild, x, y - 9 if y - 9 >= 2 else 2)
    elif f < STECKT:
        q = (f - STECKT + 6) / 6
        stern(bild, x + (zx - x) * q, 3 + (zy - 3) * q)
    else:
        stern(bild, zx, zy, f >= LEUCHTET and (f // 8) % 2 == 0)
    # die beiden Tauben kommen, setzen sich auf seine Schultern und schlagen mit den Flügeln
    if TAUBEN <= f < LANDEN:
        p = weich(f, TAUBEN, LANDEN)
        mal(bild, 17 - (30 - 24 * p), 2 + 8 * p + math.sin(f / 4), TAUBE[1 if (f // 3) % 2 else 2], {"w": WEISS, "g": GRAU, "k": (30, 20, 60), "o": (255, 150, 60)})
        mal(bild, 17 + (56 - 50 * p), 2 + 8 * p + math.sin(f / 4), TAUBE[1 if (f // 3) % 2 else 2], {"w": WEISS, "g": GRAU, "k": (30, 20, 60), "o": (255, 150, 60)}, True)
    elif f >= LANDEN:
        for s in (-1, 1):
            fluegel(bild, x + s * 3, y - 2, s, (f // 5) % 2 == 0 if f >= HEBT - 8 else False)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
