"""Auf der Tapete stehen lauter kleine weiße Hirsche in Reih und Glied, da geht das Licht aus, und alle laufen von der Wand hinunter zum Keksteller. Als das Licht wieder angeht, stehen sie schnell wieder still, nur einer steht kopf, und einer ist kugelrund."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import weich
from _figurinen import kind
from _form import mal
from _raffen import gerafft

NAME = "tapetenhirsche"
TITEL = "Die Hirsche auf der Tapete"
MODELL = "Opus 5.6"

HELL, DUNKEL = (134, 26, 66), (26, 26, 84)
BODEN, BODEN_D = (200, 124, 66), (112, 62, 34)
HIRSCH = ["..g.g.g.", "...ggg..", "....ww..", "w..wwkww", ".wwwww..", ".wwwww..", ".w...w.."]
HIRSCH2 = HIRSCH[:6] + ["..w.w..."]
DICK = ["...g.g.g.", "....ggg..", ".wwwwww..", "wwwwwwkww", "wwwwwww..", "wwwwwww..", ".w...w..."]
ORTE = [(5, 6), (16, 6), (27, 6), (38, 6), (10, 13), (21, 13), (32, 13)]      # Plätze auf der Tapete
KOPFSTAND, RUND = 1, 6
TX = 51                                                 # der Tisch mit dem Teller
AUS, LOS, KNARRT, AN, KIND_T, ENDE = 34, 44, 142, 164, 172, 254


def licht(f):
    if f < AUS:
        return 1
    return 0 if f < AN else 1


def hinten(bild, f, leer):
    for b, an in ((bild, licht(f)), (leer, 1)):
        b.rechteck(0, 0, 64, 14, HELL if an else DUNKEL)
        b.rechteck(0, 14, 64, 1, BODEN if an else (70, 56, 110))
        b.rechteck(0, 15, 64, 1, BODEN_D if an else (40, 34, 80))
    an = licht(f)
    if not an and f >= KNARRT:                          # die Tür geht auf, ein Lichtschein fällt herein
        b = round(5 * weich(f, KNARRT, AN))
        bild.rechteck(64 - b, 0, b, 14, (255, 225, 130))
    # Tisch und Teller
    c = (214, 142, 84) if an else (92, 76, 140)
    bild.rechteck(TX - 6, 9, 13, 1, c)
    bild.rechteck(TX - 5, 10, 1, 4, c)
    bild.rechteck(TX + 5, 10, 1, 4, c)
    bild.rechteck(TX - 4, 8, 9, 1, (255, 255, 255) if an else (150, 165, 225))
    gefressen = max(0, min(6, (f - 78) // 10))
    for k, (x, y) in enumerate(((-3, 7), (-1, 7), (1, 7), (3, 7), (-2, 6), (1, 6))):
        if k < 6 - gefressen:
            bild.rechteck(TX + x, y, 2, 1, (255, 190, 90) if an else (190, 130, 110))


def ort(f, n):
    """Wo ist Hirsch n? (x, y, Haltung, nach links?, läuft?)"""
    hx, hy = ORTE[n]
    ab = LOS + 5 * (6 - n if n > 3 else 3 - n) + (0 if n > 3 else 8)
    ziel = TX - 11 - 6.4 * [2, 1, 0, 3, 4, 5, 6][n] if n != RUND else TX + 0
    ziel = max(4, ziel)
    if f < ab:
        return hx, hy, 0, False
    if f < ab + 10 and hy < 13:                         # hüpft von der Wand
        p = (f - ab) / 10
        return hx + 3 * p, hy + 7 * p - 8 * p * (1 - p), 0, True
    t0 = ab + (10 if hy < 13 else 0)
    x0 = hx + (3 if hy < 13 else 0)
    zurueck = KNARRT + 4 + n
    if f < zurueck:
        dauer = 8 + abs(ziel - x0) * 0.7
        p = min(1, (f - t0) / dauer)
        y = 13
        if n == RUND:                                   # der Vorderste steht auf dem Tisch und frisst
            q = weich(f, t0 + dauer - 8, t0 + dauer)
            y = 13 - 6 * q - 4 * q * (1 - q)
            return x0 + (TX - 1 - x0) * p, y, 0, p < 1
        if p == 1:                                      # drängelt sich um den Tisch
            y -= round(abs(math.sin((f + 5 * n) * 0.3)))
        return x0 + (ziel - x0) * p, y, 0, p < 1
    p = min(1, (f - zurueck) / 12)                      # husch, zurück an die Wand
    von = ziel if n != RUND else TX - 1
    vy = 13 if n != RUND else 7
    return von + (hx - von) * p, vy + (hy - vy) * p, 1, p < 1


def extra(bild, f, leer):
    an = licht(f)
    c = {"w": (255, 250, 240), "g": (255, 200, 70), "k": (40, 16, 50)} if an else {"w": (176, 190, 245), "g": (214, 170, 110), "k": (30, 24, 80)}
    for n in range(len(ORTE)):
        x, y, links, laeuft = ort(f, n)
        fertig = f >= AN
        if fertig and n == KOPFSTAND:
            mal(bild, x, y, HIRSCH[::-1], c)
            continue
        dick = n == RUND and f > 118
        z = DICK if dick else HIRSCH2 if laeuft and (f // 3) % 2 else HIRSCH
        mal(bild, x, y, z, c, links=bool(links) and not fertig)
        if dick and fertig and f > KIND_T + 34 and (f // 12) % 3 == 0:          # leckt sich verstohlen das Maul
            bild.setze(x + 4, y - 2, (255, 110, 150))
    if f >= KIND_T:                                     # das Kind wundert sich
        x = 69 - 8 * weich(f, KIND_T, KIND_T + 16)
        kind(bild, x, 13 - ((f // 4) % 2 if f < KIND_T + 16 else 0), f, links=True)
        if KIND_T + 18 <= f < KIND_T + 58:
            frage(bild, 60, 0)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 236)
