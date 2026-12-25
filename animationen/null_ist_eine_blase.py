"""Tief unten im Meer bläst der dicke Fisch große Blasen, in der ersten schwebt eine 3, in der zweiten eine 2 und in der dritten eine 1. Dann kommt eine, in der ist nichts, und genau das ist die Null. Sie steigt hinauf und platzt an der Oberfläche, und oben leuchtet das Feuerwerk."""
import math

from szene import szene
from _brotdose import dickfisch, himmelsfeuer, ziffer
from _form import anteil
from _krimskrams import wegpunkt
from _raffen import gerafft

NAME = "null_ist_eine_blase"
TITEL = "Eine Blase ist die Null"
MODELL = "Opus 5.6"

MEER, MEER_H, SAND, SAND_D, KRAUT = (16, 62, 150), (24, 84, 180), (226, 190, 130), (170, 130, 90), (40, 180, 110)
NACHT, GOLD, RAND, GLANZ = (14, 20, 74), (255, 214, 60), (170, 224, 255), (255, 255, 255)
FX, BX = 13, 38                                         # der Fisch, der Ort, an dem die Blasen schweben
BLASEN = ((14, "3"), (58, "2"), (102, "1"), (146, None))
AUF, DURCH, KNALL, ENDE = 184, 216, 222, 306


def blase(b, x, y, r, farbe):
    """Seifenblase: dünner Ring mit Glanz links oben."""
    n = max(12, int(r * 9))
    for k in range(n):
        w = 2 * math.pi * k / n
        b.setze(round(x + r * math.cos(w)), round(y + r * math.sin(w)), farbe)
    if r > 3:
        b.setze(round(x - r * 0.55), round(y - r * 0.5), GLANZ)
        b.setze(round(x - r * 0.55) + 1, round(y - r * 0.5) - 1, GLANZ)


def extra(bild, f, leer):
    for b in (leer,):
        b.rechteck(0, 0, 64, 16, MEER)
    tief = round(wegpunkt(f, ((AUF, 0), (DURCH, 17))))    # so viele Zeilen ist der Blick nach oben gewandert
    # die Welt: Zeile -17 bis -5 Himmel, -4 die Wellen, darunter das Meer
    for y in range(16):
        w = y - tief
        c = NACHT if w < -5 else MEER_H if w < -2 else MEER
        bild.rechteck(0, y, 64, 1, c)
        if w == -5:
            for x in range(64):
                if (x + f // 5) % 8 < 4:
                    bild.setze(x, y, MEER_H)
        if w == 14:
            bild.rechteck(0, y, 64, 1, SAND)
        if w >= 15:
            bild.rechteck(0, y, 64, 1, SAND_D)
    for x, h in ((3, 5), (57, 7), (61, 4)):              # Wasserpflanzen wiegen sich
        for k in range(h):
            y = 13 - k + tief
            if y < 16:
                bild.rechteck(x + round(math.sin(f / 14 + k * 0.7) * 0.8 * k / h), y, 2, 1, KRAUT)
    if tief < 12:
        leer_ = bild
        for x, y in ((8, 2), (24, 1), (52, 3)):          # Lichtflecken im Wasser
            leer_.rechteck(x, y + tief, 4, 1, MEER_H) if y + tief < 16 else None
    # der Fisch, am Schluss schaut er oben heraus
    blaest = any(t <= f < t + 14 for t, _ in BLASEN)
    if tief < 12:
        dickfisch(bild, FX, 11 + round(0.8 * math.sin(f / 12)) + tief, f)
        if blaest:                                      # dicke rosa Backe
            bild.rechteck(FX + 3, 10 + tief, 2, 2, (255, 190, 120))
    if f >= KNALL + 14:
        n = min(4, (f - KNALL - 14) // 3)
        y = 12 + 4 - n + ((f // 12) % 2)
        zeilen = [list(z) for z in bild.px]
        dickfisch(bild, FX, y, f, froh=True)
        for yy in range(13, 16):
            bild.px[yy] = zeilen[yy]
    # die Blasen
    for t, z in BLASEN:
        u = f - t
        if u < 0:
            continue
        p = anteil(u, 0, 16)
        r = 1 + 4.8 * p
        x = FX + 7 + (BX - FX - 7) * anteil(u, 4, 24) ** 0.7
        y = 9 - 2 * p
        farbe = RAND
        if z:
            y -= max(0, u - 34) * 0.75
            if y < -8:
                continue
            blase(bild, x, y, r, farbe)
            if p >= 1:
                ziffer(bild, z, round(x), round(y) + 3, GOLD)
        else:
            if f >= AUF:                                # der Blick folgt ihr hinauf
                y = 7
            if f >= KNALL:
                continue
            if f >= DURCH:
                y = 7 + 0
            if 28 <= u and (u // 6) % 2 == 0 or f >= AUF:   # sie leuchtet golden wie eine Null
                farbe = GOLD
            blase(bild, x, y, r, farbe)
            if farbe == GOLD:
                blase(bild, x, y, r - 0.9, farbe)
    if f >= KNALL:
        himmelsfeuer(bild, f, ((KNALL, BX, 6, 6, GOLD), (KNALL + 14, 54, 4, 4, (255, 90, 120)), (KNALL + 24, 22, 4, 4, (120, 240, 140)),
                               (KNALL + 38, BX, 5, 5, (255, 130, 220)), (KNALL + 50, 56, 5, 4, (90, 220, 255))), NACHT)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, extra=extra), 212)
