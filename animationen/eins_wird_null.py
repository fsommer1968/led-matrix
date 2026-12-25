"""Am Himmel leuchten eine 3 und eine 2 und dann eine 1, und jetzt fehlt nur noch die Null. Doch die 1 bleibt einfach stehen, und Bär und Maus warten und warten. Da stupst die Maus sie an, und sie dreht sich langsam herum, und es war die ganze Zeit die Null, nur von der Seite gesehen. Da platzt das Feuerwerk."""
import math

from szene import szene
from _beiwerk import frage
from _form import mal
from _fundstuecke import DREI, ZWEI
from _gestalten import huepft, maus
from _krimskrams import schneestaub, wegpunkt
from _kramkiste import winternacht
from _raffen import gerafft
from _raritaeten import ring
from _strahlen import strahlen
from _wunderkammer import schaubaer

NAME = "eins_wird_null"
TITEL = "Eins oder null?"
MODELL = "Opus 5.6"

GELB, HELL, HIMMEL = (255, 214, 60), (255, 246, 190), (14, 22, 84)
M = 32
DREI_T, ZWEI_T, EINS_T, WARTEN, GEHT, STUPST, STEHT, KNALL, ENDE = 12, 40, 68, 90, 118, 138, 194, 200, 264
RAKETEN = ((KNALL, 19, 3, (255, 90, 120)), (KNALL + 8, 44, 3, (110, 220, 255)), (KNALL + 26, 20, 4, (130, 236, 130)), (KNALL + 34, 43, 4, (255, 130, 220)), (KNALL + 50, 19, 3, (255, 214, 60)))


def scheibendrehung(f):
    """Wie weit die Null zu uns gedreht ist: 0 = nur die Kante, 1 = ganz rund; sie dreht sich langsam und pendelt aus."""
    if f < STUPST:
        return 0.0
    p = min(1, (f - STUPST) / (STEHT - STUPST))
    if p < 0.7:
        return math.sin(p / 0.7 * math.pi / 2)
    return 1 - 0.25 * math.sin((p - 0.7) / 0.3 * math.pi) if p < 1 else 1.0


def extra(bild, f, leer):
    winternacht(bild, leer, ((4, 2), (61, 3)))
    froh = f >= KNALL
    for t, x, y, c in RAKETEN:
        strahlen(bild, f, t, x, y, ((255, 250, 210), c), 4, HIMMEL, 24)
    if DREI_T <= f < ZWEI_T:
        mal(bild, M + 0.5, 12, DREI, {"y": HELL if f < DREI_T + 6 else GELB})
    elif ZWEI_T <= f < EINS_T:
        mal(bild, M + 0.5, 12, ZWEI, {"y": HELL if f < ZWEI_T + 6 else GELB})
    elif f >= EINS_T:
        q = scheibendrehung(f)
        rx = 0.6 + 3.4 * q
        c = HELL if f < EINS_T + 6 or STEHT <= f < STEHT + 8 else GELB
        if rx < 1.3:                                    # von der Seite ist sie nur ein Strich
            bild.rechteck(M - 1, 3, 2, 10, c)
            if f < STUPST + 6:                          # mit dem kleinen Aufstrich sieht sie aus wie eine 1
                bild.rechteck(M - 2, 4, 1, 2, c)
                bild.rechteck(M - 3, 5, 1, 2, c)
        else:
            ring(bild, M - 0.5, 7.5, rx, 4.6, c, 2.0 if rx > 2.6 else 1.4)
    if DREI_T <= f:
        bild.rechteck(M - 4, 13, 8, 1, (190, 204, 246))
    # Bär und Maus
    jubel = any(t <= f < t + 9 for t in (DREI_T, ZWEI_T, EINS_T))
    b = huepft(f - (DREI_T if f < ZWEI_T else ZWEI_T if f < EINS_T else EINS_T), 2, 9) if jubel else huepft(f, 2, 9) if froh else 0
    schaubaer(bild, 7, 13 - b, f, blick=0 if froh else 1, froh=froh, staunt=STUPST <= f < KNALL)
    mx = wegpunkt(f, ((GEHT, 56), (STUPST, 38), (STUPST + 6, 38), (STUPST + 24, 55)))
    geht = GEHT <= f < STUPST or STUPST + 6 <= f < STUPST + 24
    maus(bild, mx, 13 - ((f // 3) % 2 if geht else huepft(f + 4, 2, 9) if froh else b), f, links=True, schal=(255, 90, 120))
    if WARTEN <= f < GEHT:
        frage(bild, 6, 1)
        if f > WARTEN + 8:
            frage(bild, 55, 2)
    schneestaub(bild, M, 13, f - STEHT, 4)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 210)
