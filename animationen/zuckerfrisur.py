"""Der kahle Lebkuchenmann wünscht sich Haare, da spritzt ihm der Wichtel mit Zuckerguss erst brave Locken, dann einen wilden Kamm und zuletzt einen Turm. Der wird so hoch, dass er umkippt, und da gefällt dem Lebkuchenmann seine Glatze plötzlich am besten."""
import math

from szene import eff, szene
from _buehne import weich

NAME = "zuckerfrisur"
TITEL = "Die Zuckerfrisur"
MODELL = "Opus 5.6"

WAND, TISCH, KANTE = (0, 62, 78), (190, 120, 50), (120, 66, 20)
TEIG, GUSS, AUGE, MUND, WANGE = (176, 92, 24), (255, 250, 245), (30, 14, 8), (255, 250, 245), (255, 110, 100)
ROSA, GRUEN = (255, 80, 170), (120, 240, 90)
WF = {"w": (250, 250, 255), "r": (228, 20, 40), "h": (236, 190, 156), "k": (20, 12, 10), "g": (90, 60, 220), "b": (110, 56, 20)}
WICHTEL = ["...w..", "..rr..", ".rrrr.", "rrrrrr", ".hkhk.", ".wwww.", ".gwwg.", ".gggg.", ".b..b."]
CX = 38                                                 # Mitte des Kopfes
KOPF = ((6, 4), (7, 5), (8, 6), (9, 6), (10, 6), (11, 6), (12, 5), (13, 4))      # Zeile, halbe Breite
L1, L2, K1, K2, T1, T2, KIPPT, PLATSCH, FROH, ENDE = 22, 50, 76, 104, 128, 168, 176, 190, 200, 244


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, TISCH)
        b.rechteck(0, 15, 64, 1, KANTE)


def kopf(bild, f):
    for y, h in KOPF:
        bild.rechteck(CX - h, y, 2 * h + 1, 1, TEIG)
    bild.rechteck(CX - 9, 14, 19, 2, TEIG)              # die Schultern mit einer Zackenlinie aus Guss und zwei Knöpfen
    for x in range(CX - 9, CX + 10):
        if abs(x - CX) > 2:
            bild.setze(x, 14 + x % 2, GUSS)
    bild.setze(CX, 15, (255, 30, 50))
    froh = f >= FROH
    hoch = any(a <= f < b for a, b in ((L1, L2), (K1, K2), (T1, KIPPT)))
    schreck = KIPPT <= f < FROH
    for ax in (CX - 4, CX + 2):
        if froh:
            for d, y in ((0, 10), (1, 9), (2, 10)):
                bild.setze(ax + d, y, AUGE)
        elif f % 53 < 3 and not schreck:
            bild.rechteck(ax, 10, 3, 1, AUGE)
        else:
            bild.rechteck(ax, 9, 3, 2 if not schreck else 3, (255, 255, 255))
            bild.rechteck(ax + 1, 9 if hoch or schreck else 10, 1, 1, AUGE)
    if froh:                                            # ein breites Zuckerlachen
        bild.rechteck(CX - 2, 12, 5, 1, MUND)
        bild.setze(CX - 3, 11, MUND)
        bild.setze(CX + 3, 11, MUND)
    elif schreck:
        bild.rechteck(CX - 1, 12, 3, 2, AUGE)
    elif f < L1:                                        # traurig
        bild.rechteck(CX - 1, 12, 3, 1, MUND)
        bild.setze(CX - 2, 13, MUND)
        bild.setze(CX + 2, 13, MUND)
    else:
        bild.rechteck(CX - 1, 12, 3, 1, MUND)
    for s in (-1, 1):
        bild.setze(CX + 5 * s, 11, WANGE)


def locken(bild, p):
    """Brave Locken, von links nach rechts gespritzt."""
    n = round(7 * p)
    for k in range(n):
        x, y = CX - 6 + 2 * k, (8, 6, 5, 4, 5, 6, 8)[k]
        bild.rechteck(round(x) - 1, y - 1, 3, 3, GUSS)
        bild.setze(round(x), y, (200, 190, 220))


def kamm(bild, p):
    """Ein wilder Kamm aus rosa und grünen Zacken."""
    n = round(5 * p)
    for k in range(n):
        x = CX - 4 + 2 * k
        h = (3, 5, 6, 5, 3)[k]
        for d in range(h):
            b = 2 if d < 3 else 1
            bild.rechteck(x - b // 2, 5 - d, b, 1, GRUEN if k % 2 else ROSA)


def turm(bild, f, p):
    """Ein Zuckerturm, Ring auf Ring; am Ende neigt er sich und kippt."""
    n = round(6 * p)
    kippt = weich(f, KIPPT, PLATSCH)
    wackelt = 1.3 * math.sin(f * 0.5) * max(0, p - 0.5) if f < KIPPT else 0
    for k in range(n):
        h = max(1, 4 - k // 2)
        w = math.radians(90 * kippt)
        x = CX + (k + 0.5) * math.sin(w) * 1.5 + 9 * kippt + wackelt * k / 6
        y = 5 - k * math.cos(w) + 7 * kippt * kippt
        if kippt < 0.5:
            bild.rechteck(round(x) - h, round(y), 2 * h + 1, 1, GUSS if k % 2 else ROSA)
        else:
            bild.rechteck(round(x), round(y) - h // 2, 1, h + 1, GUSS if k % 2 else ROSA)
    if n == 6 and kippt < 0.5:
        bild.setze(round(CX + wackelt + 8 * kippt), 0, (255, 30, 50))


def klecks(bild):
    """Da liegt die ganze Pracht."""
    bild.rechteck(51, 12, 9, 2, GUSS)
    bild.rechteck(53, 11, 6, 1, ROSA)
    bild.rechteck(50, 13, 12, 1, ROSA)
    bild.setze(56, 10, (255, 30, 50))


def wichtel(bild, f):
    froh = f >= FROH
    spritzt = any(a <= f < b for a, b in ((L1, L2), (K1, K2), (T1, T2)))
    hopp = round(2 * abs(math.sin((f - FROH) * 0.27))) if froh else 0
    # er steht auf einem Hocker
    bild.rechteck(9, 11, 9, 1, TISCH)
    bild.rechteck(10, 12, 1, 2, TISCH)
    bild.rechteck(16, 12, 1, 2, TISCH)
    bild.figur(10, 2 - hopp, WICHTEL, WF)
    if KIPPT <= f:
        return
    # der Spritzbeutel an langem Arm über dem Kopf
    if f < L1:
        zx, zy = 21, 9
    elif spritzt:
        a, b = next((a, b) for a, b in ((L1, L2), (K1, K2), (T1, T2)) if a <= f < b)
        p = (f - a) / (b - a)
        if a == T1:
            zx, zy = CX - 3 + round(2 * math.sin(f * 0.7)), max(0, 5 - round(6 * p))
        else:
            zx, zy = round(CX - 7 + 13 * p), 0
    else:
        zx, zy = 22, 7
    bild.linie(15, 8, zx - 4, zy + 1, WF["g"])
    bild.rechteck(zx - 4, zy, 4, 3, (90, 200, 255))
    bild.setze(zx, zy + 1, (220, 230, 240))
    if spritzt and (f // 2) % 2:
        bild.setze(zx + 1, zy + 2, GUSS)


def extra(bild, f, leer):
    kopf(bild, f)
    if L1 <= f < K1 - 8:
        locken(bild, min(1, (f - L1) / (L2 - L1)))
    elif K1 <= f < T1 - 8:
        kamm(bild, min(1, (f - K1) / (K2 - K1)))
    elif T1 <= f < PLATSCH:
        turm(bild, f, min(1, (f - T1) / (T2 - T1)))
    if f >= PLATSCH:
        klecks(bild)
        u = f - PLATSCH
        if u < 8:
            for k in range(8):
                bild.setze(56 + (k - 3.5) * u * 0.5, 11 - math.sin(math.pi * u / 8) * (2 + k % 3), GUSS)
    for a in (K1 - 8, T1 - 8):                          # wisch und weg: noch einmal von vorn
        if a <= f < a + 8:
            for k in range(6):
                bild.setze(CX - 8 + 3 * k + (f - a), 4 + k % 3, GUSS)
    wichtel(bild, f)


bilder = szene("kammer", [], [eff("frage", L2 + 6, 12, 58, 2), eff("frage", K2 + 4, 12, 58, 2), eff("herz", FROH + 6, 26, 26, 3)], ende=ENDE, hinten=hinten, extra=extra)
