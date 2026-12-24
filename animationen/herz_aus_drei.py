"""Die Maus hat für den Bären kein Geschenk, sie findet im Schnee nur ein rotes Eck und weiß nicht, wozu es gut ist. Da hüpft die 3 vom Türchen und stellt sich dahinter, die beiden rücken zusammen und kippen um, und auf einmal sind sie ein großes Herz, das schlägt, und der Bär strahlt."""
import math

from szene import szene
from _beiwerk import baer, frage
from _buehne import weich
from _figurinen import bogen, zittern
from _gestalten import huepft, maus
from _krimskrams import dreh, schneestaub, wegpunkt
from _raffen import gerafft
from _schatulle import gefuellt, tafel
from _setzkasten import herzchen, nacht

NAME = "herz_aus_drei"
TITEL = "Eck und Drei"
MODELL = "Opus 5.6"

STERNE = ((3, 3), (12, 1), (61, 4))
ROT, HELL = (255, 60, 96), (255, 150, 176)
ECK = [".....rr", "....rr.", "...rr..", "..rr...", ".rr....", "rr.....", "rr.....", "rr.....", ".rr....", "..rr...", "...rr..", "....rr.", ".....rr"]
DREI = [".rrrr..", "rrrrrr.", "rr..rrr", ".....rr", "....rrr", ".rrrrr.", ".rrrr..", ".rrrrr.", "....rrr", ".....rr", "rr..rrr", "rrrrrr.", ".rrrr.."]
BEIDE = [a + b for a, b in zip(ECK, DREI)]
VOLL = gefuellt(BEIDE)
SCHUB, HALT, AB, DA3, RUECKT, KIPPT, HERZ, TRAGEN, DORT, ENDE = 34, 62, 84, 100, 108, 124, 146, 170, 196, 268
DX = 28                                                 # hier steht die 3 (linke Spalte), wenn sie wartet


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def extra(bild, f, leer):
    tafel(bild, 37, 47, 0, 13, (18, 120, 126))
    eckx = round(wegpunkt(f, ((SCHUB, 9), (HALT, 19), (RUECKT, 19), (KIPPT - 4, DX - 7))))
    froh = f >= DORT
    # der Bär wartet rechts und schaut zu
    hoch = 13 - (huepft(f, 1, 9) if froh else 0)
    baer(bild, 57, hoch, f, zu_=froh and (f // 9) % 3 == 2)
    if froh:                                            # er lacht
        bild.rechteck(55, hoch - 5, 4, 1, (110, 30, 40))
        bild.rechteck(56, hoch - 4, 2, 1, (255, 120, 150))
    fb = {"r": ROT, "f": HELL if f >= HERZ and (f // 9) % 2 else ROT}
    # die 3 hüpft vom Türchen herunter in den Schnee
    if f < AB:
        bild.figur(39 + (zittern(f) if f >= AB - 14 else 0), 1, DREI, {"r": (255, 214, 60)})
    elif f < KIPPT:
        p = (f - AB) / (DA3 - AB)
        x, y = bogen(p, 39, 1, DX, 1, 1)
        c = {"r": (255, 214, 60) if f < RUECKT + 12 else ROT}
        bild.figur(round(x), round(y), DREI, c)
        schneestaub(bild, DX + 3, 13, f - DA3, 3)
    if f < KIPPT:
        bild.figur(eckx, 1, ECK, {"r": ROT})
    else:
        p = weich(f, KIPPT, HERZ - 6)
        hx = wegpunkt(f, ((TRAGEN, DX - 0.5), (DORT, 42.5)))
        hop = 0
        if p >= 1:                                      # aufgerichtet: ein ganzes Herz
            dreh(bild, round(hx - 0.5), 6.5 - hop, VOLL, fb, -math.pi / 2)
            for dx in (-3, 3):
                bild.rechteck(round(hx - 0.5) + dx - 1, 3 - hop, 2, 1, (255, 214, 224))
        else:
            dreh(bild, DX - 0.5, 7, VOLL, {"r": ROT, "f": ROT}, -p * math.pi / 2)
        schneestaub(bild, DX - 1, 13, f - HERZ + 6, 5)
    # die Maus: findet das Eck, schiebt es vor sich her, staunt und bringt das Herz zum Bären
    if f < HALT:
        mx = wegpunkt(f, ((0, -5), (18, 5), (SCHUB, 5), (HALT, 15)))
    else:
        mx = wegpunkt(f, ((HALT, 15), (HALT + 12, 10), (TRAGEN, 10), (DORT, 29)))
    staunt = HERZ - 10 <= f < HERZ + 12
    maus(bild, mx, 13 - (huepft(f, 2, 9) if froh or staunt else 0), f, schal=(90, 210, 255))
    if 18 <= f < SCHUB - 2 or HALT + 12 <= f < AB:
        frage(bild, 3 if f < SCHUB else 9, 2)
    if froh:
        for k, x in enumerate((8, 18)):
            herzchen(bild, x, 2 + 3 * (1 - k) - (f // 10 + k) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 205)
