"""Der Mond feiert Silvester ganz allein am Himmel und seufzt, da schaut die Sonne mit der Schlafmütze über den Berg. Beide stoßen an, dass die Sterne sprühen, und gähnend geht sie wieder schlafen."""
import math

from szene import eff, schnarchen, szene
from _pfad import pfad

NAME = "sonne_feiert_mit"
TITEL = "Die Sonne feiert mit"
MODELL = "Opus 5.6"

HIMMEL, BERG, SCHNEE = (6, 7, 44), (46, 58, 118), (228, 236, 255)
SONNE, STRAHL, MOND = (255, 170, 0), (255, 110, 0), (240, 232, 190)
AUGE, MUND, ZUNGE = (30, 14, 24), (170, 20, 20), (255, 110, 120)
MUETZE, PUNKT, HUT, HUTRAND = (40, 90, 240), (255, 255, 255), (220, 0, 140), (0, 220, 200)
GLAS, SEKT = (200, 230, 255), (255, 215, 60)
RUND = (2, 4, 5, 5, 6, 6, 6, 5, 5, 4, 2)                # 13 breit, 11 hoch
SX, LX = 15, 49
KOMMT, OBEN, STOESST, PROST, GAEHNT, GEHT, ENDE = 44, 72, 88, 102, 146, 176, 240


def scheibe(bild, mitte, oben, farbe):
    for k, halb in enumerate(RUND):
        bild.rechteck(mitte - halb, oben + k, 2 * halb + 1, 1, farbe)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for x, y in ((2, 2), (62, 3)):
            b.setze(x, y, (150, 150, 190))
    berg(leer)


def berg(b):
    for k, (x, breit) in enumerate(((5, 22), (2, 30), (0, 40))):
        b.rechteck(x, 13 + k, breit, 1, SCHNEE if k == 0 else BERG)
    b.rechteck(0, 14, 2, 1, BERG)


def augen(bild, mitte, y, art, blick=0):
    for x in (mitte - 3, mitte + 2):
        if art == "zu":
            bild.rechteck(x - (1 if x < mitte else 0), y + 1, 3, 1, AUGE)
        else:
            bild.rechteck(x + blick, y, 2, 2, AUGE)


def glas(bild, x, unten):
    """Ein Sektglas, 3 breit und 4 hoch."""
    bild.rechteck(x, unten - 3, 3, 2, SEKT)
    bild.setze(x + 1, unten - 1, GLAS)
    bild.rechteck(x, unten, 3, 1, GLAS)


def mond(bild, f):
    froh = f >= KOMMT + 12
    y = 5 - (round(abs(math.sin(f * 0.25))) if PROST + 6 <= f < GAEHNT else 0)
    scheibe(bild, LX, y, MOND)
    bild.rechteck(LX - 1, y - 4, 3, 1, HUTRAND)     # ein Partyhut
    bild.rechteck(LX - 2, y - 3, 5, 1, HUT)
    bild.rechteck(LX - 3, y - 2, 7, 1, HUT)
    bild.rechteck(LX - 4, y - 1, 9, 1, HUTRAND)
    art = "zu" if (f < KOMMT and f % 30 > 22) or PROST <= f < PROST + 34 else ""
    augen(bild, LX, y + 3, art, -1 if f >= KOMMT + 6 else 0)
    if froh:
        bild.rechteck(LX - 2, y + 7, 5, 1, MUND)
        bild.rechteck(LX - 1, y + 8, 3, 1, MUND)
    else:                                               # die Mundwinkel hängen
        bild.rechteck(LX - 1, y + 7, 3, 1, AUGE)
        bild.setze(LX - 2, y + 8, AUGE)
        bild.setze(LX + 2, y + 8, AUGE)
    return y


def sonne(bild, f):
    y = pfad(f, [(KOMMT, 18, 0), (OBEN, 3, 0), (GEHT, 3, 0), (GEHT + 34, 18, 0)])[0]
    if y >= 17:
        return None
    y = round(y) - (round(abs(math.sin(f * 0.25 + 1))) if PROST + 6 <= f < GAEHNT else 0)
    for k in range(12):                                 # Strahlen
        w = k * math.pi / 6 + math.pi / 12
        if y + 5 + 8 * math.sin(w) > y + 2:             # nur unterhalb der Mütze
            for r in (8, 9) if (k + f // 10) % 2 else (8,):
                px, py = SX + r * math.cos(w), y + 5 + r * math.sin(w)
                if py > y - 1:
                    bild.setze(px, py, STRAHL)
    scheibe(bild, SX, y, SONNE)
    # die Schlafmütze mit Zipfel nach links
    bild.rechteck(SX - 5, y + 1, 11, 1, PUNKT)
    bild.rechteck(SX - 5, y, 10, 1, MUETZE)
    bild.rechteck(SX - 6, y - 1, 9, 1, MUETZE)
    bild.rechteck(SX - 8, y - 2, 8, 1, MUETZE)
    bild.rechteck(SX - 9, y - 1, 2, 2, MUETZE)
    bild.rechteck(SX - 10, y + 1, 2, 2, PUNKT)
    gaehnt = GAEHNT <= f < GEHT
    muede = f < OBEN or f >= GAEHNT
    augen(bild, SX, y + 4, "zu" if muede and (f < OBEN - 14 or f >= GAEHNT) or PROST <= f < PROST + 34 else "", 1)
    if gaehnt:
        auf = min(3, 1 + (f - GAEHNT) // 4, 1 + (GEHT - f) // 4)
        bild.rechteck(SX - 1, y + 7, 3, auf, MUND)
        if auf > 2:
            bild.setze(SX, y + 9, ZUNGE)
    elif f < OBEN or f >= GEHT:
        bild.rechteck(SX - 1, y + 8, 3, 1, MUND)
    else:
        bild.rechteck(SX - 2, y + 7, 5, 1, MUND)
        bild.rechteck(SX - 1, y + 8, 3, 1, MUND)
    return y


def sterne(bild, f):
    """Beim Anstoßen sprühen Sterne im Bogen nach oben."""
    u = f - PROST
    if not 0 <= u < 34:
        return
    for k in range(9):
        w = math.pi * (0.08 + k * 0.105)
        r = 2 + u * (0.36 + 0.07 * (k % 3))
        x, y = 32 - r * math.cos(w), 7 - r * math.sin(w) * 0.8 + 0.006 * u * u
        c = (SEKT, PUNKT, (255, 90, 160))[k % 3]
        bild.setze(x, y, c)
        if k % 3 == 0 and u > 5:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                bild.setze(x + dx, y + dy, c)


def extra(bild, f, leer):
    sterne(bild, f)
    y = sonne(bild, f)
    if y is not None and f >= OBEN + 4:                 # Gläser: in der Mitte stoßen beide an
        gx = pfad(f, [(STOESST, 24, 0), (PROST - 4, 27, 0), (PROST, 29, 0), (PROST + 10, 27, 0), (PROST + 20, 24, 0)])[0]
        gy = pfad(f, [(STOESST, 11, 0), (PROST - 4, 9, 0), (PROST + 12, 9, 0), (PROST + 20, 11, 0)])[0]
        glas(bild, round(gx), round(gy) + (y - 3 if f >= GEHT else 0))
    berg(bild)
    mond(bild, f)
    gx = pfad(f, [(STOESST, 38, 0), (PROST - 4, 35, 0), (PROST, 32, 0), (PROST + 10, 35, 0), (PROST + 20, 38, 0)])[0]
    gy = pfad(f, [(STOESST, 12, 0), (PROST - 4, 9, 0), (PROST + 12, 9, 0), (PROST + 20, 12, 0)])[0]
    glas(bild, round(gx), round(gy) - (1 if f < KOMMT and f % 30 < 8 else 0))
    if f >= GEHT + 34:
        schnarchen(bild, f - GEHT - 34, 15, 8, (255, 200, 120))


bilder = szene("kammer", [], [eff("ausruf", KOMMT + 14, 16, 39, 1), eff("herz", GEHT + 4, 40, 36, 4)], ende=ENDE, hinten=hinten, extra=extra)
