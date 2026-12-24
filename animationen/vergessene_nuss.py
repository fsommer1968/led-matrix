"""Das Eichhörnchen vergräbt seine Nuss, und in der Nacht schneit es alles zu. Am Morgen gräbt es hier und gräbt es dort und findet sie nicht mehr und lässt den Schwanz hängen. Da kommt der Frühling, der Schnee schmilzt, und genau dort wächst ein Bäumchen und wird ein großer Baum, und es regnet lauter Nüsse."""
import math

from szene import szene
from _beiwerk import ausruf, frage
from _buehne import scheibe
from _fundgrube import nuss
from _gestalten import huepft
from _krabbelkiste import eichhoernchen
from _krimskrams import himmelsfarbe, wegpunkt
from _raffen import gerafft
from _setzkasten import SCHATTEN, SCHNEE, herzchen

NAME = "vergessene_nuss"
TITEL = "Die vergessene Nuss"
MODELL = "Opus 5.6"

NACHT, TAG = (14, 22, 84), (92, 164, 240)
GRAS, ERDE = (70, 190, 80), (132, 84, 60)
NX = 44                                                 # hier liegt die Nuss
KOMMT, GRAEBT, WEG, SUCHT1, SUCHT2, TRAURIG, FRUEHLING, KEIMT, GROSS, REGNET, FROH, ENDE = 4, 30, 48, 70, 92, 112, 130, 146, 184, 196, 214, 262
FRUECHTE = ((38, 6), (42, 3), (47, 7), (51, 5), (42, 8), (47, 3))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 12, NACHT)
        b.rechteck(0, 12, 64, 1, SCHNEE)
        b.rechteck(0, 13, 64, 3, SCHATTEN)
        for x, y in ((9, 2), (28, 1), (57, 3)):
            b.setze(x, y, (190, 200, 250))


def loch(b, x, u):
    """Hier wurde gegraben: eine Mulde mit zwei Häufchen."""
    if u > 0:
        t = min(3, 1 + u // 5)
        b.rechteck(x - 2, 12, 5, t, (54, 66, 150))
        for s in (-1, 1):
            b.rechteck(x + s * 4 - 1, 11, 3, 1, SCHNEE)


def extra(bild, f, leer):
    # der Himmel wird hell, der Schnee schmilzt
    hell = min(1, max(0, (f - FRUEHLING) / 18))
    if hell > 0:
        h = himmelsfarbe((NACHT, TAG), hell)
        for y in range(12):
            for x in range(64):
                bild.px[y][x] = h
        for x in range(64):
            if abs(x - NX) < hell * 70:
                bild.rechteck(x, 12, 1, 1, GRAS)
                bild.rechteck(x, 13, 1, 3, ERDE)
    if f < FRUEHLING + 6:
        if f >= SUCHT1 + 6:
            loch(bild, 14, f - SUCHT1 - 6)
        if f >= SUCHT2 + 6:
            loch(bild, 28, f - SUCHT2 - 6)
    # die Nuss: für uns bleibt sie im Boden sichtbar
    if f < GRAEBT + 6:
        pass
    elif f < KEIMT + 8:
        tief = min(1, (f - GRAEBT - 6) / 8)
        if tief < 1:
            nuss(bild, NX, 10 + round(4 * tief))
        else:
            bild.rechteck(NX - 1, 13, 3, 1, (120, 70, 40))
            bild.rechteck(NX - 1, 14, 3, 1, (240, 176, 90))
            bild.setze(NX, 15, (240, 176, 90))
    if WEG - 4 <= f < FRUEHLING:                        # ein Häufchen Schnee darüber, dann schneit es
        if f < WEG + 16:
            bild.rechteck(NX - 2, 11, 5, 1, SCHNEE)
    if WEG + 4 <= f < SUCHT1 + 6:
        for k in range(9):
            y = (k * 5 + (f - WEG) * 0.55) % 14 - 1
            if y < 12:
                bild.rechteck((k * 23 + 5) % 62, round(y), 1 + k % 2, 1 + k % 2, SCHNEE)
    # der Baum wächst
    if f >= KEIMT:
        p = min(1, (f - KEIMT) / (GROSS - KEIMT))
        stufe = p ** 0.9
        oben = round(11 - 5 * stufe)
        dick = 1 if stufe < 0.4 else 3
        bild.rechteck(NX - dick // 2, oben, dick, 12 - oben, (150, 92, 58))
        if stufe > 0.85:
            bild.rechteck(NX - 2, 11, 5, 1, (150, 92, 58))
        r = 1 + 3.2 * stufe
        gruen, dunkel = (60, 180, 70), (30, 130, 60)
        if stufe < 0.25:
            for s in (-1, 1):
                bild.rechteck(NX + s * 1 - (s < 0), oben - 1, 2, 1, (110, 220, 90))
        else:
            for dx, dy, q in ((0, 0, 1), (-1.35, 0.25, 0.8), (1.35, 0.25, 0.8)):
                scheibe(bild, NX + dx * r, oben - 1 + dy * r, r * q, dunkel)
            for dx, dy, q in ((0, -0.15, 0.85), (-1.3, 0.05, 0.6), (1.3, 0.05, 0.6)):
                scheibe(bild, NX + dx * r, oben - 1 + dy * r, r * q, gruen)
        if f >= GROSS:
            for k, (x, y) in enumerate(FRUECHTE):
                t = REGNET + k * 5
                if f < t:
                    nuss(bild, x, y + 1)
                else:
                    u = f - t
                    yy = y + 1 + 0.12 * u * u
                    lx, ly = ((36, 10), (40, 10), (52, 10), (56, 10), (32, 10), (49, 10))[k]
                    if yy < ly:
                        nuss(bild, x + (lx - x) * min(1, u / 9), yy)
                    else:
                        nuss(bild, lx, ly)
    # das Eichhörnchen
    froh = f >= FROH
    weg_ = ((KOMMT, -8), (GRAEBT - 4, 35), (WEG, 35), (WEG + 12, 24), (SUCHT1 - 4, 24), (SUCHT1 + 2, 21), (SUCHT2 - 6, 21), (SUCHT2, 35), (TRAURIG - 4, 35), (TRAURIG + 6, 16), (FROH, 16), (FROH + 12, 20))
    x = wegpunkt(f, weg_)
    dv = wegpunkt(f + 1, weg_) - x
    links = dv < -0.1 or SUCHT1 <= f < SUCHT2 - 6 or SUCHT2 <= f < TRAURIG
    graebt = GRAEBT <= f < WEG or SUCHT1 + 2 <= f < SUCHT2 - 8 or SUCHT2 + 2 <= f < TRAURIG - 4
    traurig = TRAURIG + 8 <= f < KEIMT + 10
    hop = huepft(f, 2, 8) if froh or REGNET <= f else (f // 3) % 2 if abs(dv) > 0.2 or graebt else 0
    eichhoernchen(bild, x, 11 - hop, f, links=links and not traurig and f < KEIMT, traurig=traurig, froh=froh)
    if f < GRAEBT + 6:
        nuss(bild, x + 7, 9 - hop + (1 if f >= GRAEBT else 0))
    if graebt:                                          # Schnee fliegt nach hinten
        s = -1 if not links else 1
        for k in range(4):
            u = (f + 3 * k) % 12
            bild.rechteck(round(x + s * (6 + u * 0.8)), round(10 - 4 * math.sin(math.pi * u / 12)), 2, 1, SCHNEE)
    if TRAURIG + 6 <= f < FRUEHLING + 4:
        frage(bild, 24, 0, (255, 214, 0))
    if KEIMT + 14 <= f < GROSS + 8:
        ausruf(bild, 24, 1, (255, 60, 90))
    if f >= FROH + 14:                                  # nun hat es eine in den Pfoten
        nuss(bild, x + 7, 9 - hop)
    if froh:
        herzchen(bild, 5, 1 + (f // 10) % 2, (255, 60, 110))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 206)
