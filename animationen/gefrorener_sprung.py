"""Der Bär sitzt mit offenem Maul am Wasserfall, der Lachs springt genau darauf zu, da gefriert der ganze Wasserfall samt Lachs mitten im Sprung. Der Bär wartet Tag und Nacht, endlich taut es, und der Lachs fliegt weiter, über seinen Kopf hinweg."""
import math

from basis import mischen
from szene import szene
from _beiwerk import ausruf, frage
from _buehne import scheibe, weich
from _figurinen import bogen
from _form import mal
from _raffen import gerafft

NAME = "gefrorener_sprung"
TITEL = "Der gefrorene Sprung"
MODELL = "Opus 5.6"

TAG, NACHT = (70, 130, 215), (16, 20, 84)
FELS, FELS_H, WIESE, WIESE_D = (112, 104, 150), (150, 142, 190), (228, 236, 255), (140, 158, 215)
WASSER, WASSER_H, EIS, EIS_H, EIS_D = (30, 100, 220), (110, 190, 255), (150, 215, 250), (235, 250, 255), (110, 180, 235)
BAER = [".bb.....bb..", ".bbbbbbbbb..", "bbbbkbbbbbb.", "nnbbbbbbbbb.", "nnnbbbbbbbbb", ".bbbbbbbbbbb", "..bbbbbbbbbb", "..oobbbbbbbb", "..ooobbbbbbb", "..ooobbbbbbb", ".bbbbbbbbbbb", "bbbb..bbbbbb"]
AUF = BAER[:2] + ["bbbbkbbbbbb.", "nnnbbbbbbbb.", "mmmmbbbbbbbb", "mmmmbbbbbbbb", ".nnbbbbbbbbb"] + BAER[7:]
BF = {"b": (178, 104, 54), "n": (245, 208, 155), "o": (228, 168, 105), "k": (20, 12, 30), "m": (150, 30, 60), "w": (255, 255, 255)}
LACHS = [".....l....", "l..llllll.", "ll.lllklll", "lllwwwwww.", "l...ww...."]
LF = {"l": (255, 120, 110), "w": (255, 215, 200), "k": (20, 12, 30)}
BX = 52
SPRINGT, FRIERT, KLOPFT, NACHT1, TAUT, WEITER, WEG, ENDE = 34, 47, 62, 92, 178, 190, 216, 254
LX, LY = 34, 7                                          # hier bleibt der Lachs in der Luft hängen


def himmel(f):
    """Zwei Nächte gehen vorüber."""
    if f < NACHT1 or f >= TAUT:
        return 0
    u = (f - NACHT1) / 43
    return max(0, min(1, 1.6 * math.sin(math.pi * (u % 1)) ** 1)) if u < 2 else 0


def hinten(bild, f, leer):
    n = himmel(f)
    for b, h in ((bild, mischen(TAG, NACHT, round(n * 4) / 4)), (leer, TAG)):
        b.rechteck(0, 0, 64, 14, h)
        b.rechteck(0, 0, 9, 16, FELS)
        for x, y in ((3, 4), (3, 9)):
            b.rechteck(x, y, 3, 1, FELS_H)
        b.rechteck(0, 0, 10, 1, WIESE)
        b.rechteck(40, 13, 24, 1, WIESE)
        b.rechteck(38, 14, 26, 2, WIESE_D)
    if NACHT1 <= f < TAUT:                              # Sonne und Mond ziehen vorbei
        u = (f - NACHT1) / 43
        p = u % 1
        x, y = 39 + 4 * p, 12 - 10 * math.sin(math.pi * p)
        scheibe(bild, x, y, 1.6, (255, 240, 170))
        if n > 0.7:
            bild.setze(61, 2, (200, 205, 250))
            bild.setze(34, 1, (200, 205, 250))


def wasserfall(bild, f, eis):
    """Fließt zwischen Fels und Ufer; eis = 0 bis 1."""
    gefroren = eis > 0.5
    grund = EIS if gefroren else WASSER
    for x in range(9, 31):
        oben = 1 if x < 26 else 1 + (x - 25)
        bild.rechteck(x, oben, 1, 15 - oben, grund)
    bild.rechteck(9, 13, 31, 3, EIS_D if gefroren else WASSER)
    for k in range(6):                                  # helle Strähnen: laufen nach unten oder stehen still
        x = 10 + (k * 7) % 20
        v = (f * 0.7 if f < FRIERT else FRIERT * 0.7 + (f - TAUT) * 0.7 if f >= TAUT else FRIERT * 0.7)
        y = round(v + k * 5) % 16
        for d in range(4):
            yy = (y + d) % 15
            if yy >= (1 if x < 26 else x - 24):
                bild.setze(x, yy, EIS_H if gefroren else WASSER_H)
    if gefroren:
        for x, y in ((13, 4), (21, 9), (27, 6), (17, 12)):
            if (f + 7 * x) % 40 < 8:                    # es glitzert
                for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                    bild.setze(x + dx, y + dy, (255, 255, 255))
    else:                                               # Gischt
        for k in range(6):
            bild.setze(10 + 4 * k + (f // 3) % 2, 12 - (f // 4 + k) % 2, (240, 250, 255))


def schwall(bild, gefroren):
    """Der Wasserschwall, der den Lachs trägt: ein Bogen vom Becken bis zu ihm."""
    for x in range(29, 40):
        oben = round(LY - 3 + 0.18 * (x - 33) ** 2)
        bild.rechteck(x, max(2, oben), 1, 13 - max(2, oben), EIS if gefroren else WASSER)
        bild.setze(x, max(2, oben), EIS_H if gefroren else WASSER_H)


def extra(bild, f, leer):
    eis = 1 if FRIERT <= f < TAUT else 0
    wasserfall(bild, f, eis)
    if FRIERT - 5 <= f < TAUT + 6:
        schwall(bild, bool(eis))
    # der Lachs
    if SPRINGT <= f < FRIERT:
        p = (f - SPRINGT) / (FRIERT - SPRINGT)
        mal(bild, 22 + (LX - 22) * p, 15 + (LY + 2 - 15) * (1 - (1 - p) ** 1.6), LACHS, LF)
        bild.rechteck(9, 14, 31, 2, WASSER)
    elif f < WEITER and f >= FRIERT:
        mal(bild, LX, LY + 2, LACHS, LF)
        for x, y in ((LX - 3, LY + 1), (LX + 2, LY - 1)):
            bild.setze(x, y, EIS_H if eis else WASSER_H)
    elif WEITER <= f < WEG:
        x, y = bogen((f - WEITER) / (WEG - WEITER), LX, LY + 2, 72, 6, 5)
        mal(bild, x, max(4, y), LACHS, LF)
    elif f < SPRINGT and f > 14:                        # Blasen: gleich kommt er
        if (f // 4) % 2:
            bild.setze(24, 12, (240, 250, 255))
            bild.setze(27, 11, (240, 250, 255))
    # der Bär
    z = AUF
    dy = 0
    schaut = f >= WEITER + 2
    if FRIERT + 4 <= f < KLOPFT:
        z = BAER
    if KLOPFT <= f < KLOPFT + 24:                       # klopft ans Eis
        z = list(BAER)
        u = (f - KLOPFT) % 8
        bild.rechteck(42 - (0 if u < 4 else 1), 7, 7, 2, BF["b"])
        bild.rechteck(42 - (0 if u < 4 else 1), 7, 1, 2, BF["o"])
        if u >= 4:
            bild.setze(39, 5, (255, 255, 255))
            bild.setze(39, 10, (255, 255, 255))
    if NACHT1 <= f < TAUT:                              # wartet geduldig, das Maul bleibt offen
        z = list(AUF)
        if himmel(f) > 0.7:
            z[2] = z[2].replace("k", "b")
    if schaut:
        z = list(BAER)
        if f > WEG - 6:
            z[2] = "bbbbkbbbbbb."
    if WEITER <= f < WEG:                               # duckt sich, der Lachs fliegt über ihn hinweg
        dy = 3 * weich(f, WEITER, WEITER + 5) * (1 - weich(f, WEG - 5, WEG))
    mal(bild, BX, 13 + round(dy), z, BF)
    if dy:
        bild.rechteck(40, 13, 24, 1, WIESE)
        bild.rechteck(38, 14, 26, 2, WIESE_D)
    if NACHT1 <= f < WEITER:                            # Schnee sammelt sich auf seinem Kopf
        h = min(2, (f - NACHT1) // 28)
        if h:
            bild.rechteck(BX - 5, 2 - h, 9, h, (240, 245, 255))
    if FRIERT + 2 <= f < KLOPFT:
        ausruf(bild, 43, 0)
    if f >= WEG:
        frage(bild, 42, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 224)
