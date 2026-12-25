"""Der dicke Schneemann hat noch gar kein Gesicht. Da steht am Himmel eine 3, und plopp, hat er drei Haare auf dem Kopf. Bei der 2 bekommt er zwei Augen und bei der 1 eine Möhre als Nase. Zuletzt fliegt die Null herüber und wird sein Mund, und er lacht und reißt die Arme hoch, denn das Feuerwerk platzt."""
import math

from szene import szene
from _brotdose import ZIFFERN, himmelsfeuer
from _buehne import scheibe
from _gestalten import huepft, maus
from _kramkiste import winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft
from _stell import zu

NAME = "schneegesicht_zaehlt_herunter"
TITEL = "Das Schneegesicht zählt herunter"
MODELL = "Opus 5.6"

HIMMEL = (24, 38, 116)
SCHNEE, SCHATTEN, K, GOLD, HAAR = (250, 252, 255), (176, 196, 244), (40, 90, 220), (255, 214, 60), (255, 150, 60)
KX, KY = 16, 9
DREI, HAARE, ZWEI, AUGEN, EINS, NASE, NULL, FLIEGT, MUND, KNALL, ENDE = 18, 36, 70, 88, 122, 140, 172, 186, 216, 228, 312


def grosse_ziffer(b, z, x, y, c=GOLD):
    """Ziffer doppelt so groß, 10 breit und 14 hoch, linke obere Ecke (x, y)."""
    for r, zeile in enumerate(ZIFFERN[z]):
        for s, a in enumerate(zeile):
            if a != ".":
                b.rechteck(x + 2 * s, y + 2 * r, 2, 2, c)


def ring(b, x, y, rx, ry, dick, c, innen=None):
    for py in range(16):
        for px in range(64):
            d = math.hypot((px - x) / (rx + 0.2), (py - y) / (ry + 0.2))
            if d <= 1:
                if math.hypot((px - x) / max(0.3, rx - dick + 0.2), (py - y) / max(0.3, ry - dick + 0.2)) > 1:
                    b.setze(px, py, c)
                elif innen:
                    b.setze(px, py, innen)


def plopp(b, f, t, orte):
    """Kurzes Aufblitzen, wenn etwas dazukommt."""
    if 0 <= f - t < 6:
        for x, y in orte:
            b.setze(x, y, (255, 246, 170))


def extra(bild, f, leer):
    winternacht(bild, leer, ((29, 2), (62, 1)), HIMMEL)
    for y, h in ((12, 9), (13, 11), (14, 12)):          # Schultern und zwei Arme aus Zweigen
        bild.rechteck(KX - h, y, 2 * h + 1, 1, SCHATTEN if y == 14 else SCHNEE)
    jubelt = (f // 6) % 2 if f >= KNALL else 0
    for s in (-1, 1):
        bild.linie(KX + 10 * s, 12, KX + 13 * s, 8 - jubelt, (196, 130, 88))
        bild.setze(KX + 11 * s, 8 - jubelt, (196, 130, 88))
        bild.setze(KX + 14 * s, 7 - jubelt, (196, 130, 88))
    scheibe(bild, KX, KY, 6.4, SCHATTEN)                # der runde Schneekopf
    for y in range(16):
        for x in range(KX - 7, KX + 8):
            if math.hypot(x - KX, y - KY) <= 6.6 and math.hypot(x - KX + 1.1, y - KY + 0.8) <= 6.4:
                bild.setze(x, y, SCHNEE)
    wackelt = 1 if any(0 <= f - t < 5 for t in (HAARE, AUGEN, NASE, MUND)) else 0
    froh = f >= KNALL
    if f >= HAARE:                                      # drei Haare
        for k, (dx, schief) in enumerate(((-2, -1), (0, 0), (2, 1))):
            bild.setze(KX + dx, 2, HAAR)
            bild.setze(KX + dx + schief, 1, HAAR)
            bild.setze(KX + dx + schief * (1 + (f // 9) % 2), 0, HAAR)
        plopp(bild, f, HAARE, ((KX - 6, 1), (KX + 6, 1), (KX - 7, 3), (KX + 7, 3)))
    if f >= AUGEN:                                      # zwei Augen
        for s in (-1, 1):
            x = KX + 2 * s - (s < 0)
            if zu(f, 52, 14):
                bild.rechteck(x, 6, 2, 1, K)
            else:
                bild.rechteck(x, 5, 2, 2, K)
        if f >= MUND:                                   # rosa Backen
            bild.rechteck(KX - 5, 8, 2, 1, (255, 176, 190))
            bild.rechteck(KX + 4, 8, 2, 1, (255, 176, 190))
        plopp(bild, f, AUGEN, ((KX - 9, 6), (KX + 9, 6), (KX - 9, 8), (KX + 9, 8)))
    if f >= NASE:                                       # eine Möhre
        bild.rechteck(KX - 1, 7, 5, 1, (255, 130, 30))
        bild.rechteck(KX - 1, 8, 3, 1, (255, 130, 30))
    if f >= MUND:                                       # die Null ist sein runder Mund
        if f < KNALL + 6:
            bild.rechteck(KX - 1, 10, 3, 5, GOLD)
            bild.rechteck(KX - 2, 11, 5, 3, GOLD)
            bild.rechteck(KX - 1, 11, 3, 3, (206, 60, 100))
        else:                                           # und dann lacht er
            bild.rechteck(KX - 3, 10, 7, 1, (206, 60, 100))
            bild.rechteck(KX - 2, 11, 5, 1, (206, 60, 100))
            bild.rechteck(KX - 1, 12, 3, 1, (255, 150, 170))
    # die Ziffer am Himmel
    for z, a, e in (("3", DREI, ZWEI), ("2", ZWEI, EINS), ("1", EINS, NULL), ("0", NULL, FLIEGT)):
        if a <= f < e:
            grosse_ziffer(bild, z, 38, 0, (255, 246, 170) if f - a < 5 else GOLD)
    if FLIEGT <= f < MUND:                              # die Null fliegt herüber und wird kleiner
        p = wegpunkt(f, ((FLIEGT, 0), (MUND, 1)))
        ring(bild, 43 + (KX - 43) * p, 7 + 5 * p - 5 * p * (1 - p), 4.6 - 2.6 * p, 6.6 - 4.6 * p, 2 - p, GOLD)
    hop = huepft(f, 2, 10) if froh else 3 * wackelt
    maus(bild, 58, 13 - hop, f, links=True, schal=(255, 90, 160))
    himmelsfeuer(bild, f, tuple((KNALL + 16 * k, (38, 48, 36, 43, 51, 37)[k], (5, 4, 7, 8, 5, 4)[k], 4, ((255, 90, 120), (120, 220, 255), (255, 214, 60), (130, 240, 130), (255, 140, 230), (255, 90, 120))[k]) for k in range(5)), HIMMEL)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
