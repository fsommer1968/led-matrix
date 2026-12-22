"""Über Nacht ist alles bis oben zugeschneit. Der Hund nimmt Anlauf und springt durch die weiße Wand, zurück bleibt ein Loch in Hundeform, dann springen das Kind und der Hase hindurch, und zuletzt der dicke Bär, da fällt die ganze Wand um."""
import math

from szene import eff, gestalt, szene
from _buehne import scheibe, weich
from _stell import stell

NAME = "schneewand"
TITEL = "Die Löcher in der Schneewand"
MODELL = "Opus 5.6"

HIMMEL, WAND, WAND_D = (40, 120, 240), (226, 234, 252), (180, 196, 236)
BRAUN = {"b": (200, 130, 70), "a": (90, 50, 30)}
B = {"b": (160, 90, 40), "o": (225, 140, 110), "k": (14, 10, 14), "s": (240, 200, 150), "m": (150, 30, 40)}
BAER = [                                                # von vorn, die Arme hoch
    "..bb......bb..",
    ".bobbbbbbbbob.",
    ".bbbbbbbbbbbb.",
    "..bbkbbbbkbb..",
    "b.bbbsssbbbb.b",
    "bbbbsskssbbbbb",
    "bbbbbsmsbbbbbb",
    ".bbbbbbbbbbbb.",
    "..bbbssssbbb..",
    "..bbssssssbb..",
    "..bbssssssbb..",
    "..bbbssssbbb..",
    "..bbb....bbb..",
    "..bbb....bbb..",
]
# (Name, Mitte des Lochs, Start, Haltung, Farben)
WER = [("hund", 9, 4, None), ("kind_rot", 23, 44, None), ("hase", 34, 84, BRAUN)]
BX, BSTART = 50, 124
FAELLT, UNTEN, FREUT, ENDE = 164, 178, 184, 238


def sprite(n):
    if n == 0:
        z, c = gestalt("hund", "steht")
        return ["..........aa..", "a........baca.", "aaaaaaaaaaaaad", ".aaaaaaaaaaa..", ".aaaaaaaaaa...", "aa.aa...aa.aa."], c
    if n == 1:
        z, c = gestalt("kind_rot", "jubelt")
        return z, c
    z, c = gestalt("hase", "maennchen")
    return z, {**c, **BRAUN}


def ort(n):
    """Linke obere Ecke von Figur und Loch."""
    z, _c = sprite(n)
    return WER[n][1] - len(z[0]) // 2, 13 - len(z) - (1 if n != 2 else 0)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 2, WAND_D)
        b.rechteck(0, 0, 64, 14, WAND)


def loecher(f):
    aus = []
    for n, (_n, _x, t, _c) in enumerate(WER):
        if f >= t + 28:
            x, y = ort(n)
            aus.append((x, y, sprite(n)[0]))
    if f >= BSTART + 28:
        aus.append((BX - 7, 0, BAER))
    return aus


def laeufer(bild, f):
    """Anlauf von links vor der Wand, dann ein Satz in die Wand hinein."""
    for n, (name, x, t, farben) in enumerate(WER):
        u = f - t
        if not 0 <= u < 28:
            continue
        if u < 22:
            lx = -8 + (x + 8) * u / 22
            stell(bild, name, lx, 14, "geht", f // 3, False, farben)
        else:
            z, c = sprite(n)
            zx, zy = ort(n)
            bild.figur(zx, zy, z, c)
    u = f - BSTART
    if 0 <= u < 28:
        if u < 22:
            lx = -9 + (BX + 9) * u / 22
            y = 1 - (f // 3) % 2
        else:
            lx, y = BX, 0
        bild.figur(round(lx) - 7, y, BAER, B)


def wolke(bild, f, x, y, t):
    u = f - t
    if 0 <= u < 9:
        for k in range(10):
            w = k * 0.63
            r = 3 + u * 1.1
            bild.rechteck(round(x + r * 1.4 * math.cos(w)), round(y + r * 0.8 * math.sin(w)), 2, 1, (255, 255, 255) if u < 6 else WAND_D)


def draussen(bild, f):
    """Was hinter der Wand liegt: blauer Himmel, Sonne, Schnee und die vier Ausreißer."""
    bild.rechteck(0, 0, 64, 13, HIMMEL)
    scheibe(bild, 1, 1, 3.4, (255, 225, 70))
    bild.rechteck(0, 13, 64, 3, WAND)


def extra(bild, f, leer):
    loch = loecher(f)
    if f < FAELLT:
        for x, y, z in loch:                            # durch die Löcher scheint der blaue Himmel
            for dy, r in enumerate(z):
                for dx, c in enumerate(r):
                    if c != "." and 0 <= y + dy < 14:
                        bild.setze(x + dx, y + dy, HIMMEL)
        laeufer(bild, f)
        for n, (_n, x, t, _c) in enumerate(WER):
            wolke(bild, f, x, 8, t + 28)
        wolke(bild, f, BX, 7, BSTART + 28)
        if f >= BSTART + 34:                            # Risse laufen durch die Wand
            for x0, y0, x1, y1 in ((16, 0, 19, 5), (19, 5, 15, 9), (28, 2, 31, 7), (40, 1, 42, 8), (59, 0, 61, 6))[:1 + (f - BSTART - 34)]:
                bild.linie(x0, y0, x1, y1, (110, 130, 190))
        return
    wand = [list(z) for z in bild.px]
    draussen(bild, f)
    # die vier stehen draußen und freuen sich
    for n, (name, x, _t, farben) in enumerate(WER):
        y = 13 - ((f // 6 + n) % 2 * 2 if f >= FREUT else 0)
        if n == 1:
            stell(bild, name, x, y, "jubelt" if f >= FREUT else "steht", 0, False)
        else:
            stell(bild, name, x, y, "steht" if n == 0 else "maennchen", 0, n == 2, farben)
    by = 0 - ((f // 6 + 1) % 2 if f >= FREUT else 0)
    bild.figur(BX - 7, by, BAER, B)
    if f < UNTEN + 4:                                   # die Wand sackt zusammen
        fall = round(14 * weich(f, FAELLT, UNTEN) ** 1.3)
        for y in range(15, -1, -1):
            for x in range(64):
                sy = y - fall - ((x * 7) % 3 if 0 < fall < 14 else 0)
                if 0 <= sy < 14:
                    loch_da = any(0 <= sy - ly < len(z) and 0 <= x - lx < len(z[0]) and x - lx < len(z[sy - ly]) and z[sy - ly][x - lx] != "." for lx, ly, z in loch)
                    if not loch_da:
                        bild.px[y][x] = WAND
        if f >= UNTEN - 6:
            for k in range(12):                         # es stiebt
                bild.rechteck((k * 11 + f) % 62, 12 - (f + k * 5) % 5, 2, 1, (255, 255, 255))
    if f >= ENDE - 26:                                  # es schneit wieder zu, damit die Runde schließt
        h = round(14 * weich(f, ENDE - 26, ENDE - 9))
        bild.rechteck(0, 14 - h, 64, h, WAND)
        bild.rechteck(0, 14, 64, 2, WAND_D)


bilder = szene("kammer", [], [eff("herz", FREUT + 4, 22, 16, 3)], ende=ENDE, hinten=hinten, extra=extra)
