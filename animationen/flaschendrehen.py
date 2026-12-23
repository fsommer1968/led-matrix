"""Die Flasche dreht sich und zeigt auf den Bären, der muss sich auf den Kopf stellen, sie dreht sich wieder und zeigt auf die Maus, die schlägt ein Rad. Beim dritten Mal wird sie langsamer und langsamer und bleibt senkrecht stehen, plopp, der Korken fliegt heraus, und nun muss der Himmel selbst ein Kunststück machen."""
import math

from szene import szene
from _beiwerk import BAER, BAERF
from _buehne import huepft, weich
from _form import mal, oval, strich
from _gestalten import MAUS, MF, maus
from _raffen import gerafft
from _stell import bluete, zu
from _werkbank import gedreht

NAME = "flaschendrehen"
TITEL = "Flaschendrehen"
MODELL = "Opus 5.6"

HIMMEL, BODEN, BODEN_H, TEPPICH, TEPPICH_H = (26, 30, 100), (120, 136, 204), (226, 234, 255), (206, 44, 96), (255, 130, 160)
GLAS, GLAS_H, ETIKETT, KORK = (40, 190, 100), (170, 255, 190), (255, 246, 220), (236, 170, 96)
DREH1, HALT1, KOPF, FUSS, DREH2, HALT2, RAD, RADENDE, DREH3, HALT3, STEHT, PLOPP, ENDE = 10, 46, 52, 86, 92, 126, 130, 154, 158, 186, 198, 206, 254
CX, CY = 32, 12


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 9, HIMMEL)
        b.rechteck(0, 9, 64, 1, BODEN_H)
        b.rechteck(0, 10, 64, 6, BODEN)
        for x, y in ((6, 2), (22, 4), (41, 1), (48, 5)):
            b.setze(x, y, (150, 160, 226))
    for t, x, y, c in ((PLOPP + 6, 19, 4, (255, 90, 110)), (PLOPP + 10, 44, 4, (255, 220, 80)), (PLOPP + 28, 20, 4, (110, 230, 255))):
        bluete(bild, f, t, x, y, c, HIMMEL, 4)
    oval(bild, CX, 12.5, 12, 3, TEPPICH_H)
    oval(bild, CX, 12.5, 11, 2.2, TEPPICH)


def winkel(f):
    """Drehwinkel der liegenden Flasche: 0 zeigt nach rechts, halbe Drehung nach links."""
    if f < DREH1:
        return -2.4
    if f < HALT1:
        return -2.4 + (4 * math.pi + 2.4) * (1 - (1 - (f - DREH1) / (HALT1 - DREH1)) ** 2)
    if f < DREH2:
        return 0
    if f < HALT2:
        return 5 * math.pi * (1 - (1 - (f - DREH2) / (HALT2 - DREH2)) ** 2)
    if f < DREH3:
        return math.pi
    return math.pi + 3.5 * math.pi * (1 - (1 - min(1, (f - DREH3) / (HALT3 - DREH3))) ** 2)


def flasche(b, f):
    auf = weich(f, HALT3, STEHT)
    w = winkel(f)
    vx, vy = 7 * math.cos(w), 2.4 * math.sin(w)
    if auf:
        vx, vy = vx * (1 - auf), vy * (1 - auf) - 5.6 * auf
    cy = CY - 5 * auf
    x0, y0, x1, y1 = CX - vx * 0.8, cy - vy * 0.8, CX + vx * 0.25, cy + vy * 0.25
    strich(b, [(x0 - 1, y0 - 1), (x1 - 1, y1 - 1)], GLAS, 3)
    b.rechteck(round(CX - vx * 0.3) - 1, round(cy - vy * 0.3) - 1, 3, 3, ETIKETT)
    strich(b, [(x1, y1), (CX + vx * 0.88, cy + vy * 0.88)], GLAS_H if auf < 1 else GLAS, 1)
    b.setze(x1, y1, GLAS)
    if f < PLOPP:
        b.setze(CX + vx, cy + vy, KORK)
    return CX + vx, cy + vy


def extra(bild, f, leer):
    flasche(bild, f)
    # Korken und Schaum
    u = f - PLOPP
    if u >= 0:
        if u < 16:
            bild.rechteck(32 + u // 3, 1 - u // 3, 2, 2, KORK)
        if u < 34:
            for k in range(6):
                w = (u + 3 * k) % 18
                x = CX + (k - 2.5) * w * 0.17
                y = 2.4 - 2 * math.sin(math.pi * min(1, w / 7)) + max(0, w - 6) ** 2 * 0.09
                if y < 10:
                    bild.setze(x, y, (255, 255, 235) if k % 2 else (255, 236, 160))
    froh = f >= PLOPP
    # der Bär macht einen Kopfstand
    z = list(BAER)
    bx, by = 55, 13
    if KOPF <= f < FUSS:
        p = min(1, (f - KOPF) / 10) - min(1, max(0, (f - FUSS + 10) / 10))
        if p < 0.5:                                     # im Sprung kippt er um
            mal(bild, bx, by - round(3 * math.sin(math.pi * p)), z, BAERF)
        elif p < 1:
            mal(bild, bx, by - round(3 * math.sin(math.pi * p)), z[::-1], BAERF)
        else:
            z = z[::-1]
            if (f // 4) % 2:
                z[0], z[1] = "bbb....bbb", "bbboooobbb"
            mal(bild, bx + (0, 1, 0, -1)[(f // 4) % 4], by, z, BAERF)
    else:
        staunt = PLOPP <= f < PLOPP + 16
        if staunt:
            z[5] = ".bbbkkbbb."
        elif zu(f, 50, 30) or froh and (f // 9) % 2:
            z[2] = "bbnbbbbnbb"
        mal(bild, bx, by - (huepft(f, 1, 8) if f > PLOPP + 16 else 0), z, BAERF)
    # die Maus schlägt ein Rad
    if RAD <= f < RADENDE:
        q = (f - RAD) / (RADENDE - RAD)
        x = 8 + 8 * math.sin(math.pi * q)
        gedreht(bild, x - 0.5, 10.5 - 1 * math.sin(math.pi * 4 * q) ** 2, MAUS, MF, 4 * math.pi * q)
    else:
        maus(bild, 8, 13 - (huepft(f, 2, 7) if f > PLOPP + 4 or KOPF + 10 < f < FUSS - 10 else 0), f, zu_=froh and (f // 9) % 2 == 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
