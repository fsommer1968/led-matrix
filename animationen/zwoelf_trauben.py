"""Zu jedem Glockenschlag eine Traube, so will es der Brauch. Beim zwölften sind die Backen zum Platzen voll."""
import math

from basis import GELB, ROT, WEISS, klein_text
from szene import blume, eff, szene, sternchen

NAME = "zwoelf_trauben"
TITEL = "Zwölf Trauben"
MODELL = "Opus 5.5"

ERST, TAKT = 22, 13
SCHLAG = [ERST + TAKT * k for k in range(12)]
SCHLUCK = SCHLAG[-1] + 22
CX, CY = 36, 8
HAUT, BRAUN, TRAUBE = (235, 170, 125), (95, 45, 15), (130, 230, 40)


def extra(bild, f, leer):
    n = sum(f >= t + 8 for t in SCHLAG)         # so viele sind schon im Mund
    if f >= SCHLUCK:
        n = max(0, n - (f - SCHLUCK) // 2)
    for b in (bild, leer):                      # die Uhr
        b.kreis(9, 7, 7, (150, 100, 40))
        b.kreis(9, 7, 6, (225, 225, 240))
        for k in range(4):
            b.setze(9 + 5 * math.sin(k * math.pi / 2), 7 - 5 * math.cos(k * math.pi / 2), (20, 20, 40))
    schlag = any(0 <= f - t < 5 for t in SCHLAG)
    bild.rechteck(9, 3, 1, 5, ROT if schlag else (20, 20, 40))
    bild.rechteck(10, 4, 1, 3, ROT if schlag else (20, 20, 40))
    if schlag:
        for y in (2, 11):
            bild.linie(18, y, 20, y - 1 if y < 7 else y + 1, GELB)
        bild.rechteck(18, 7, 3, 1, GELB)
    # das Gesicht
    fertig = f >= SCHLUCK + 26
    dy = -(f // 8 % 2) if fertig else (f // 2 % 2 if SCHLUCK - 10 <= f < SCHLUCK else 0)
    bild.kreis(CX, CY + dy, 6, HAUT)
    n = n // 2 * 2
    dick = 1 + n * 0.28
    rot = min(1, n / 12)
    backe = (235, round(170 - 70 * rot), round(125 - 45 * rot))
    if n:
        for s in (-1, 1):
            bild.kreis(round(CX + s * (4 + n * 0.22)), CY + 3 + dy, round(dick), backe)
    bild.rechteck(CX - 5, CY - 6 + dy, 11, 2, BRAUN)
    bild.rechteck(CX - 3, CY - 7 + dy, 7, 1, BRAUN)
    weit = n > 7 and not fertig
    for s in (-3, 2):
        if fertig:
            bild.rechteck(CX + s, CY - 1 + dy, 2, 1, (30, 20, 20))
        else:
            bild.rechteck(CX + s, CY - 2 + dy, 2, 3 if weit else 2, WEISS)
            bild.setze(CX + s + (0 if s > 0 else 1), CY - 1 + dy, (20, 20, 20))
    auf = any(2 <= f - t < 9 for t in SCHLAG)
    if fertig:
        bild.rechteck(CX - 2, CY + 3 + dy, 5, 1, (150, 20, 20))
        bild.rechteck(CX - 1, CY + 4 + dy, 3, 1, WEISS)
    elif auf:
        bild.rechteck(CX - 1, CY + 3 + dy, 3, 2, (120, 10, 10))
    else:
        bild.rechteck(CX - 1, CY + 4 + dy, 3, 1, (150, 40, 40))
    # die Trauben rechts
    rest = 12 - sum(f >= t for t in SCHLAG)
    bild.rechteck(57, 1, 1, 2, BRAUN)
    plaetze = [(57, 12), (56, 10), (59, 10), (54, 8), (57, 8), (60, 8), (53, 5), (56, 5), (59, 5), (62, 5), (55, 3), (59, 3)]
    for k, (x, y) in enumerate(plaetze):
        if k >= 12 - rest:
            bild.rechteck(x - 1, y - 1, 2, 2, TRAUBE)
            bild.setze(x - 1, y - 1, (220, 255, 160))
    for k, t in enumerate(SCHLAG):              # eine fliegt in den Mund
        u = f - t
        if 0 <= u < 8:
            p = u / 8
            x0, y0 = plaetze[k]
            x, y = x0 + (CX + 1 - x0) * p, y0 + (CY + 3 - y0) * p - 4 * p * (1 - p) * 2
            bild.rechteck(round(x) - 1, round(y) - 1, 2, 2, TRAUBE)
    for k, (x, y, c) in enumerate(((53, 6, (255, 80, 80)), (24, 4, (80, 200, 255)))):
        blume(bild, f, SCHLUCK + 24 + 12 * k, x, y, c)


bilder = szene("kammer", [], [eff("ausruf", SCHLUCK - 14, 12, 46, 0), eff("stern", SCHLUCK + 26, 24, 26, 1)], ende=244, extra=extra)
