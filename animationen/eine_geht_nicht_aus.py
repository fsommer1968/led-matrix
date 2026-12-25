"""Eine Rakete nach der anderen platzt und verglüht, nur die letzte goldene geht einfach nicht aus. Sie sinkt langsam hinunter bis zum Schnee und wird dabei immer runder. Da wird der Himmel rosa und hell, und sie macht die Augen auf und lacht, denn sie ist die erste Sonne im neuen Jahr. Erst am Abend geht sie wieder unter."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import scheibe
from _form import anteil
from _gestalten import huepft, maus
from _krimskrams import himmelsfarbe, wegpunkt
from _raffen import gerafft
from _wunderkammer import schaubaer

NAME = "eine_geht_nicht_aus"
TITEL = "Eine Rakete geht nicht aus"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCHATTEN = (14, 22, 84), (238, 242, 255), (150, 168, 226)
STERNE = ((3, 2), (22, 1), (37, 9), (61, 9), (26, 11))
BUNT = ((14, 30, 4, (255, 90, 120)), (40, 57, 5, (110, 220, 255)), (66, 31, 4, (130, 240, 130)))
KNALL, STAUNEN, SINKT, UNTEN, WACH, STEIGT, ABEND, ENDE = 96, 120, 142, 180, 184, 232, 268, 326
GX = 45
GOLD, GOLD_H = (255, 206, 50), (255, 246, 190)


def strahlen(b, u, x, y, r, farbe, dauer=28):
    """Blume aus acht geraden Strahlen, die aufgeht und von innen her wieder verschwindet."""
    if not 0 <= u < dauer:
        return
    aussen, innen = min(r, 1 + u // 2), 0 if u < dauer * 0.55 else r * (u - dauer * 0.55) / (dauer * 0.45)
    for k in range(8):
        sx, sy = round(math.cos(k * math.pi / 4)), round(math.sin(k * math.pi / 4))
        for q in range(1, aussen + 1):
            if q > innen and not (k % 2 and q > r * 0.75):
                b.setze(x + q * sx, y + q * sy, farbe)
    if u < 12:
        b.setze(x, y, (255, 252, 220))


def aufstieg(b, u, x, y, steigt=16):
    if 0 <= u < steigt:
        h = round(13 - (13 - y) * u / steigt)
        for k, c in enumerate(((255, 255, 255), (255, 206, 70), (230, 110, 40))):
            if h + k < 14:
                b.setze(x, h + k, c)


def extra(bild, f, leer):
    p = anteil(f, UNTEN - 6, STEIGT - 8)
    himmel = himmelsfarbe((NACHT, (90, 60, 150), (236, 130, 150), (255, 180, 150), (110, 180, 244)), p)
    if f >= ABEND:
        himmel = himmelsfarbe(((110, 180, 244), (236, 150, 130), (120, 70, 150), NACHT), anteil(f, ABEND, ENDE - 24))
    for b, c in ((bild, himmel), (leer, NACHT)):
        b.rechteck(0, 0, 64, 14, c)
        for x, y in STERNE:
            if b is leer or f < UNTEN - 4 or f >= ENDE - 26:
                b.setze(x, y, (190, 200, 250))
    for t, x, y, c in BUNT:
        aufstieg(bild, f - t + 16, x, y)
        strahlen(bild, f - t, x, y, 4, c)
    # die goldene Rakete
    aufstieg(bild, f - KNALL + 16, GX, 5)
    if f >= KNALL:
        x = GX
        y = wegpunkt(f, ((SINKT, 5), (UNTEN, 9), (STEIGT - 20, 9), (STEIGT, 7), (ABEND, 7), (ENDE - 26, 21)))
        rund = anteil(f, SINKT, UNTEN)                  # aus der Blume wird eine runde Scheibe
        flackert = (f // 6) % 2
        lang = min(5, 1 + (f - KNALL) // 2) + (0.8 if flackert and f > KNALL + 12 else 0)
        for k in range(8):
            w = k * math.pi / 4
            r0 = 1 + 4.9 * rund
            r1 = lang * (1 - rund) + (6 + (f // 9 + k) % 2 * 0.9) * rund
            q = r0
            while q <= r1 + 0.01:
                bild.setze(round(x) + q * math.cos(w), round(y) + q * math.sin(w), GOLD if rund < 0.6 else (255, 190, 60))
                q += 0.7
        x, y = round(x), round(y)
        scheibe(bild, x, y, (0.9, 1.3, 2.3, 3.3, 4.3)[min(4, int(rund * 4.99))], GOLD if rund > 0.2 else GOLD_H)
        if rund >= 1:
            wach = WACH <= f < ENDE - 44
            for s in (-1, 1):
                if wach and f % 46 > 3:
                    bild.rechteck(x + 2 * s, y - 2, 1, 2, (120, 50, 20))
                else:
                    bild.rechteck(x + 2 * s - (s > 0), y - 1, 2, 1, (180, 100, 30))
            if wach:
                bild.rechteck(x - 1, y + 2, 3, 1, (214, 60, 70))
                for s in (-1, 1):
                    bild.setze(x + 2 * s, y + 1, (214, 60, 70))
    for b in (bild, leer):
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    # Bär und Maus schauen zu
    froh = f >= WACH + 8
    hop = huepft(f, 1, 9) if froh and f < ABEND + 20 else 0
    schaubaer(bild, 7, 13 - hop, f, blick=1, staunt=STAUNEN <= f < SINKT, froh=froh)
    maus(bild, 18, 13 - (huepft(f + 4, 2, 9) if froh and f < ABEND + 20 else 0), f, schal=(255, 80, 110))
    if STAUNEN <= f < SINKT:
        ausruf(bild, 13, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 216)
