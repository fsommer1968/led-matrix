"""Im Schnee stehen zwei runde Hügel nebeneinander, und die Maus saust mit ihrem Schlitten darüber, hinauf und hinunter und noch einmal zurück. Da wackelt es, und die beiden Hügel heben sich in die Höhe, und der Schnee rutscht herunter. Es ist ein Kamel, das hier geschlafen hat, und die Maus sitzt genau zwischen seinen Höckern."""
import math

from szene import szene
from _form import zeichen
from _gestalten import huepft, maus
from _kramkiste import winternacht
from _krimskrams import wegpunkt
from _raffen import gerafft
from _rappelkiste import rodel
from _setzkasten import SCHNEE, herzchen
from _stell import zu

NAME = "huegel_sind_ein_kamel"
TITEL = "Die zwei Hügel sind ein Kamel"
MODELL = "Opus 5.6"

HIMMEL = (26, 44, 126)
FELL, FELL_D, FELL_H, K = (236, 186, 110), (186, 128, 66), (255, 220, 160), (24, 14, 34)
H1, H2, RUND, HOCHH = 20, 36, 7.5, 6                    # Mitten, halbe Breite und Höhe der Hügel
FAHRT1, HALT1, FAHRT2, HALT2, WACKELT, STEHT, KOPF, FROH, ENDE = 18, 76, 88, 126, 134, 176, 190, 222, 304


def kante(x, hoch=HOCHH):
    """Höhe der beiden Hügel über dem Boden an der Spalte x."""
    a = max((1 - ((x - m) / RUND) ** 2) for m in (H1, H2))
    return hoch * math.sqrt(a) if a > 0 else 0


def extra(bild, f, leer):
    winternacht(bild, leer, ((4, 2), (13, 5), (47, 1), (60, 3)), HIMMEL)
    hebt = wegpunkt(f, ((WACKELT + 16, 0), (STEHT, 5))) if f >= WACKELT else 0
    ruck = (f // 2) % 2 if WACKELT <= f < STEHT else 0
    hebt = round(hebt)
    frei = min(1, max(0, (f - WACKELT - 16) / (STEHT - WACKELT - 16)))
    boden = 13 - hebt
    if hebt:                                            # Beine wachsen aus dem Schnee
        for x in (16, 19, 36, 39):
            bild.rechteck(x + ruck, boden, 2, 14 - boden, FELL_D if x in (19, 36) else FELL)
            bild.rechteck(x + ruck, 13, 3, 1, FELL_D)
        bild.rechteck(13 + ruck, boden - 1, 30, 2, FELL)     # der Bauch
        bild.rechteck(12 + ruck, boden - 2, 1, 5, FELL_D)    # der Schwanz
    for x in range(10, 48):
        h = round(kante(x))
        if not h and hebt and 13 <= x <= 42:
            h = 1
        for k in range(h):
            y = boden - k
            schnee = k >= h - 1 - round(5 * (1 - frei)) if frei < 1 else False
            bild.setze(x + ruck, y, ((250, 252, 255) if k == h - 1 else SCHNEE) if schnee or f < WACKELT + 16 else FELL_H if k == h - 1 else FELL)
    if WACKELT + 16 <= f < STEHT + 6:                   # Schnee rutscht nach beiden Seiten herunter
        for k in range(10):
            u = (f + 3 * k) % 14
            s = -1 if k % 2 else 1
            m = H1 if s < 0 else H2
            px, py = m + s * (4 + 0.6 * u), 6 + u * 0.6
            if py < 13:
                bild.rechteck(round(px), round(py), 2, 1, (250, 252, 255))
    # der Kopf taucht rechts auf
    if f >= KOPF - 12:
        aus = wegpunkt(f, ((KOPF - 12, 0), (KOPF, 1)))
        kx, ky = 44, round(9 - 5 * aus)
        for k in range(5):                              # der Hals im Bogen
            bild.rechteck(42 + k, round(8 - k * aus) + (k == 0), 3, 3, FELL)
        bild.rechteck(kx + 2, ky - 2, 7, 4, FELL)
        bild.rechteck(kx + 9, ky - 1, 3, 3, FELL_H)
        bild.setze(kx + 11, ky - 1, FELL_D)
        bild.rechteck(kx + 2, ky - 3, 2, 1, FELL_D)
        if f < KOPF + 8 or zu(f, 50, 12) or f >= FROH and (f // 10) % 2:
            bild.rechteck(kx + 6, ky - 1, 2, 1, K)
        else:
            bild.rechteck(kx + 6, ky - 2, 2, 2, (255, 255, 255))
            bild.rechteck(kx + 6, ky - 2, 1, 2, K)      # es schaut zur Maus zurück
        bild.rechteck(kx + 8, ky + 1, 3, 1, (206, 96, 90))
    # die Maus mit dem Schlitten
    if f < HALT1:
        x = wegpunkt(f, ((FAHRT1, 5), (HALT1, 52)))
    else:
        x = wegpunkt(f, ((FAHRT2, 52), (HALT2, 28)))
    links = HALT1 + 6 <= f
    if f < WACKELT:
        y = 13 - round(max(kante(x - 2), kante(x + 2)) * 0.5 + kante(x) * 0.5)
    else:
        y = boden
    y = min(13, y)
    hop = huepft(f, 1, 9) if f >= FROH else 0
    if f < WACKELT + 16:
        rodel(bild, x, y, 7, (236, 60, 72))
    else:                                               # die Kufen sinken ins Fell, nur der Sitz schaut heraus
        bild.rechteck(round(x) - 3, y - 2, 7, 1, (236, 60, 72))
    maus(bild, x, y - 3 - hop, f, links=links and f < STEHT, schal=(90, 190, 255))
    zeichen(bild, f, "ausruf", WACKELT, 24, 27, 0, (255, 230, 90))
    if f >= FROH:
        herzchen(bild, 60, 1 + (f // 12) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 206)
