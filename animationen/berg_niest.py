"""Eine Schneeflocke kitzelt den Berg an der Nase, er verzieht das Gesicht, holt tief Luft und niest. Sein ganzer Schnee fliegt auf den kleinen Berg gegenüber, der verdutzt unter einer viel zu hohen weißen Mütze hervorschaut."""
import math

from szene import eff, szene
from _pfad import pfad

NAME = "berg_niest"
TITEL = "Der Berg muss niesen"
MODELL = "Opus 5.6"

HIMMEL, STERN = (16, 40, 110), (150, 165, 215)
FELS, SCHNEE, SCHATTEN, TAL = (112, 100, 136), (250, 252, 255), (170, 190, 235), (225, 232, 250)
NASE, NASE_ROT, AUGE, PUPILLE, MUND, ZUNGE = (176, 150, 176), (255, 110, 110), (255, 255, 255), (12, 10, 26), (110, 0, 30), (240, 70, 90)
AX, BX = 16, 49                                         # Mitte der beiden Berge
FLOCKE = ["x.x", ".x.", "x.x"]
SETZT, KITZELT, HOLT, NIEST, LIEGT, GUCKT, LACHT, ENDE = 54, 62, 92, 122, 146, 172, 198, 246


def halb_a(y, hoch=0):
    """Halbe Breite des großen Bergs in Zeile y; hoch = so viele Zeilen reckt er sich."""
    oben = 1 - hoch
    return -1 if y < oben else 2 + (y - oben) // 2 * 2     # Stufen zu zwei Spalten sparen Speicher


def halb_b(y):
    return -1 if y < 6 else (3, 5, 7, 9, 9, 11, 11, 13, 13)[y - 6]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 15, HIMMEL)
        for x, y in ((35, 2), (59, 1), (4, 1)):
            b.setze(x, y, STERN)
        b.rechteck(0, 15, 64, 1, TAL)


def nase(bild, x, y, richtung, farbe=NASE, lang=0):
    bild.rechteck(x, y, 3, 1, farbe)
    bild.rechteck(x if richtung > 0 else x - 1 - lang, y + 1, 4 + lang, 1, farbe)


def berg_a(bild, f):
    holt = HOLT <= f < NIEST
    hoch = 1 if holt and f > HOLT + 14 else 0
    dx = 0
    if NIEST <= f < NIEST + 8:
        dx = 2 if f < NIEST + 4 else 1
    elif KITZELT <= f < HOLT:
        dx = (f // 3) % 2
    kahl = f >= NIEST + 2
    for y in range(0, 15):
        h = halb_a(y, hoch)
        if h < 0:
            continue
        lehnt = round(dx * (14 - y) / 9)                # beim Niesen neigt er sich nach vorn
        bild.rechteck(AX - h + lehnt, y, 2 * h + 1, 1, FELS)
        k = y - 1 + hoch
        if not kahl and k < 6:
            bild.rechteck(AX - h + lehnt, y, 2 * h + 1, 1, SCHNEE)
            if k == 5:                                  # gezackter Rand
                for s in (-4, 0, 4):
                    bild.rechteck(AX + s + lehnt, y, 2, 1, FELS)
    gx = AX + dx
    # Gesicht, nach rechts gewandt
    augen = (gx - 3, gx + 3)
    ay = 8
    if f < SETZT - 10:                                  # er döst zufrieden, dann schaut er der Flocke nach
        blick = 1 if f > 24 else 0
        for ax in augen:
            if f < 14 or f % 61 < 3:
                bild.rechteck(ax, ay + 1, 2, 1, PUPILLE)
            else:
                bild.rechteck(ax, ay, 2, 2, AUGE)
                bild.rechteck(ax + blick, ay, 1, 1 if blick else 2, PUPILLE)
    elif f < KITZELT:                                   # er schielt auf seine Nase
        for ax, s in zip(augen, (1, 0)):
            bild.rechteck(ax, ay, 2, 2, AUGE)
            bild.setze(ax + s, ay + 1, PUPILLE)
    elif f < NIEST + 12:                                # zugekniffen
        for ax, s in zip(augen, (0, 1)):                # > <
            for dy, sx in ((-1, s), (0, 1 - s), (1, s)):
                bild.setze(ax + sx, ay + dy, PUPILLE)
    elif f < LACHT:
        for ax in augen:
            bild.rechteck(ax, ay, 2, 2, AUGE)
            bild.rechteck(ax + 1, ay, 1, 2, PUPILLE)
    else:
        for ax in augen:
            bild.rechteck(ax, ay, 2, 1, PUPILLE)
            bild.setze(ax - 1, ay + 1, PUPILLE)
            bild.setze(ax + 2, ay + 1, PUPILLE)
    zuckt = -1 if KITZELT <= f < HOLT and (f // 4) % 2 else 0
    nase(bild, gx + 1, 10 + zuckt, 1, NASE_ROT if f >= KITZELT + 10 else NASE)
    if f < KITZELT:
        bild.rechteck(gx - 1, 13, 5, 1, MUND)
    elif f < HOLT:                                      # der Mund zittert
        for i in range(6):
            bild.setze(gx - 1 + i, 13 - (i + f // 3) % 2, MUND)
    elif f < NIEST:                                     # ha … ha … der Mund wird immer größer
        r = 1 + min(2, (f - HOLT) // 9)
        bild.rechteck(gx + 1 - r // 2, 12, 2 + r, min(2, r), MUND)
        bild.rechteck(gx + 1 - r // 2, 12 + min(1, r - 1), 2 + r, 1, MUND)
    elif f < NIEST + 12:
        bild.rechteck(gx + 1, 12, 7, 2, MUND)
        bild.rechteck(gx + 3, 13, 4, 1, ZUNGE)
    elif f < LACHT:
        bild.rechteck(gx + 1, 13, 3, 1, MUND)
    else:
        bild.rechteck(gx - 1, 12, 7, 1, MUND)
        bild.rechteck(gx, 13, 5, 1, ZUNGE)


def muetze(f):
    """Wie weit die fremde Schneemütze schon gewachsen ist (0 bis 1)."""
    return pfad(f, [(NIEST + 12, 0, 0), (LIEGT, 1, 0)])[0]


def berg_b(bild, f):
    m = muetze(f)
    dx = (f // 2) % 2 if NIEST + 6 <= f < NIEST + 16 else 0
    lacht = f >= LACHT
    for y in range(6, 15):
        h = halb_b(y)
        bild.rechteck(BX - h + dx, y, 2 * h + 1, 1, FELS)
    for y, h in ((6, 3), (7, 5)):                       # sein eigenes Käppchen
        bild.rechteck(BX - h + dx, y, 2 * h + 1, 1, SCHNEE)
    bild.rechteck(BX - 2 + dx, 7, 2, 1, FELS)
    bild.rechteck(BX + 2 + dx, 7, 2, 1, FELS)
    # Gesicht, nach links gewandt
    ay = 9
    augen = (BX - 5 + dx, BX + 1 + dx)
    if lacht:
        for ax in augen:
            bild.rechteck(ax, ay, 2, 1, PUPILLE)
            bild.setze(ax - 1, ay + 1, PUPILLE)
            bild.setze(ax + 2, ay + 1, PUPILLE)
    elif f % 73 < 3 and f < NIEST:
        for ax in augen:
            bild.rechteck(ax, ay + 1, 2, 1, PUPILLE)
    else:
        oben = 1 if f >= GUCKT and (f // 8) % 3 == 0 else 0
        gross = 1 if NIEST <= f < LIEGT else 0
        for ax in augen:
            bild.rechteck(ax, ay - gross, 2, 2 + gross, AUGE)
            bild.rechteck(ax, ay, 1, 1 if oben else 2, PUPILLE)
    nase(bild, BX - 3 + dx, 11, -1)
    if lacht:
        bild.rechteck(BX - 5 + dx, 13, 6, 1, MUND)
        bild.rechteck(BX - 4 + dx, 14, 4, 1, ZUNGE)
    elif f >= NIEST:
        bild.rechteck(BX - 3 + dx, 13, 2, 2, MUND)
    else:
        bild.rechteck(BX - 4 + dx, 13, 4, 1, MUND)
    # die Mütze: ein hoher weißer Turm, rutscht erst über die Augen, dann schiebt er sie hoch
    if m > 0:
        tief = 0
        if LIEGT - 4 <= f < GUCKT:
            tief = 3
        elif f < GUCKT + 6 and f >= GUCKT:
            tief = 3 - (f - GUCKT) // 2
        unten = 7 + tief
        hoch = round(8 * m)
        wackelt = 0
        if lacht:
            wackelt = (0, 1, 0, -1)[(f // 6) % 4]
        for i in range(hoch + tief):
            y = unten - i
            if y < 0:
                break
            h = 8 if i < 2 else 6 if i < 6 else 4 if i < 9 else 2
            q = wackelt if y < 3 else 0
            bild.rechteck(BX - h + q, y, 2 * h + 1, 1, SCHNEE)
            if i == 1:
                bild.rechteck(BX - h, y, 2 * h + 1, 1, SCHATTEN)


def extra(bild, f, leer):
    berg_b(bild, f)
    berg_a(bild, f)
    # die Flocke schaukelt herunter und setzt sich auf die Nase
    if 8 <= f < NIEST + 10:
        if f < SETZT:
            p = (f - 8) / (SETZT - 8)
            x, y = 36 + (22 - 36) * p + 4 * math.sin(p * 9) * (1 - p), -3 + 13 * p
        elif f < NIEST:
            x, y = 22 + ((f // 3) % 2 if KITZELT <= f < HOLT else 0), 10 - ((f // 4) % 2 if KITZELT <= f < HOLT else 0)
        else:
            u = f - NIEST
            x, y = 22 + 5 * u, 8 - u
        bild.figur(round(x) - 1, round(y) - 1, FLOCKE, {"x": (150, 235, 255)})
    # Hatschi: der ganze Schnee fliegt hinüber
    u = f - NIEST
    if 0 <= u < 30:
        for k in range(46):
            t0 = (k * 5) % 12
            v = (u - t0) / 13
            if 0 <= v < 1:
                x0, y0 = AX + (k * 7) % 11 - 5, 1 + (k * 3) % 6
                x1, y1 = BX + (k * 11) % 13 - 6, 5 - (t0 // 3)
                x, y = x0 + (x1 - x0) * v, y0 + (y1 - y0) * v - 5 * v * (1 - v) + (k % 3 - 1) * 1.5 * math.sin(3 * v)
                bild.rechteck(round(x), max(0, round(y)), 2, 1 + k % 2, SCHNEE if k % 4 else SCHATTEN)
        for k in range(10):                             # der Atem aus der Nase
            v = (u - k % 4) / 9
            if 0 <= v < 1:
                bild.setze(26 + 16 * v, 12 + (k % 5 - 2) * v * 1.3, SCHATTEN)


bilder = szene("kammer", [], [eff("ausruf", LIEGT + 4, 16, 62, 1), eff("frage", GUCKT + 4, 20, 35, 3)], ende=ENDE, hinten=hinten, extra=extra)
