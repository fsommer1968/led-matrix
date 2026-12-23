"""Die Maus kommt nicht an die hohe Tanne heran, da schwingt sie die Lichterkette wie ein Lasso über dem Kopf und wirft. Die Schlinge legt sich um die Spitze, die Maus rennt rund um den Baum, und Runde um Runde wickelt sich die Kette herum, bis die Tanne von oben bis unten leuchtet."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import draussen, weich
from _fundus import faden
from _form import halbbreit, tannenbaum
from _gestalten import huepft, maus
from _naehkaestchen import funkelstern
from _raffen import gerafft

NAME = "lichterlasso"
TITEL = "Das Lasso aus Lichtern"
MODELL = "Opus 5.6"

HIMMEL = (20, 30, 100)
BAUM, OBEN, UNTEN, START = 44, 1, 12, 12
LICHT = ((255, 70, 80), (255, 215, 60), (90, 180, 255), (255, 120, 220))
SCHWINGT, WIRFT, HAENGT, RENNT, RUNDE, N, ENDE = 18, 70, 86, 96, 26, 4, 254
FERTIG = RENNT + N * RUNDE                              # 200


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b in (bild, leer):
        for x, y in ((3, 1), (22, 3), (31, 1), (60, 3)):
            b.setze(x, y, (130, 145, 210))


def kette(b, punkte, f, an):
    """Bunte Lämpchen auf einer dunklen Schnur."""
    for k, (x, y) in enumerate(punkte):
        if k % 2:
            b.setze(x, y, (70, 90, 170))
        else:
            c = LICHT[(k // 2) % 4]
            b.setze(x, y, c if an and (f // 8 + k // 2) % 4 else tuple(v * 3 // 4 for v in c))


def schlinge(b, x, y, rx, ry, w, f):
    kette(b, [(x + rx * math.cos(w + k * math.pi / 8), y + ry * math.sin(w + k * math.pi / 8)) for k in range(16)], f, True)


def reihe(n):
    """Zeile der n-ten Windung am linken Rand des Baumes."""
    return 3 + 2.4 * n


def extra(bild, f, leer):
    # wo ist die Maus?
    if f < RENNT:
        x, vorn, links, laeuft = START, True, False, False
        if f >= HAENGT:
            x, laeuft = START + (BAUM - 14 - START) * weich(f, HAENGT, RENNT), True
        u = -1
    elif f < FERTIG:
        u = (f - RENNT) / RUNDE
        w = 2 * math.pi * u
        x, vorn, laeuft = BAUM - 14 * math.cos(w), (u % 1) < 0.5, True
        links = not vorn
    else:
        u = N
        x = BAUM - 14 - 14 * weich(f, FERTIG, FERTIG + 22)
        vorn, links, laeuft = True, f < FERTIG + 22, f < FERTIG + 22
    froh = f >= FERTIG + 26
    hoch = huepft(f, 2, 11) if froh else (f // 3) % 2 if laeuft else 0
    if not vorn:
        maus(bild, x, 13, f, links=links)
    tannenbaum(bild, BAUM, OBEN, UNTEN, (0, 120, 56), (40, 176, 90))
    an = f >= FERTIG + 8
    # die Windungen am Baum, von oben nach unten
    ende = (BAUM, OBEN + 2)
    if f >= HAENGT:
        schlinge(bild, BAUM, 2.6, 2, 0.8, 0, f)
        for n in range(N):
            p = 0 if u < n else min(1, (u - n) * 2)
            y0 = reihe(n)
            if p > 0:
                h0 = halbbreit(y0, OBEN)
                punkte = []
                for k in range(2 * h0 + 1):
                    if k <= p * 2 * h0:
                        punkte.append((BAUM - h0 + k, y0 + 1.8 * k / max(1, 2 * h0)))
                kette(bild, punkte, f, an)
                if punkte:
                    ende = punkte[-1]
                if u - n > 0.5:                         # hinten herum zum Anfang der nächsten Reihe
                    q = min(1, (u - n) * 2 - 1)
                    ende = (BAUM + halbbreit(y0, OBEN) * (1 - 2 * q), y0 + 2)
    if vorn:
        maus(bild, x, 13 - hoch, f, links=links)
    pfote = (round(x) + (2 if not links else -3), 10 - hoch)
    # die Schnur und die Schlinge
    if f < SCHWINGT:
        for k in range(9):
            bild.setze(x + 4 + k % 5, 13 - k // 5, LICHT[k % 4])
    elif f < WIRFT:
        w = (f - SCHWINGT) * 0.42
        r = 5.5 * weich(f, SCHWINGT, SCHWINGT + 12)
        cx, cy = x + 1 + 1.5 * math.cos(w), 3.4
        faden(bild, *pfote, cx, cy + 1, (180, 200, 255))
        schlinge(bild, cx, cy, r, 1.7, w, f)
    elif f < HAENGT:
        p = (f - WIRFT) / (HAENGT - WIRFT)
        cx, cy = x + (BAUM - x) * p, 3.4 - 0.8 * p - 1.2 * math.sin(p * math.pi)
        faden(bild, *pfote, cx - 4 * (1 - p), cy + 1, (180, 200, 255))
        schlinge(bild, cx, cy, 5.5 - 3.5 * p, 1.7 - 0.7 * p, p * 6, f)
    elif f < FERTIG and vorn:
        faden(bild, *pfote, *ende, (180, 200, 255))
    if an:
        funkelstern(bild, BAUM, OBEN)
        bild.setze(BAUM, OBEN - 1, (255, 240, 150))
    if froh:
        herz(bild, 23, 6 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 200)
