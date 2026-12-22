"""Hase und Fuchs baden gemütlich im dampfenden Waldteich, da plumpst der dicke Bär dazu, und das ganze Wasser schwappt in einer großen Welle hinaus. Verdutzt sitzen alle drei im Trockenen, und die Badeente landet auf dem Bären."""
import math

from szene import szene
from _pfad import pfad

NAME = "badewelle"
TITEL = "Die Badewelle"
MODELL = "Opus 5.6"

HIMMEL, WALD, SCHNEE, SCHNEE_D, GRUND = (26, 48, 112), (16, 66, 74), (235, 240, 255), (120, 138, 195), (62, 74, 122)
WASSER, WELLE, NASS = (0, 120, 200), (150, 225, 255), (90, 170, 235)
FARBEN = {"w": (250, 250, 255), "r": (255, 130, 160), "k": (10, 8, 16), "o": (235, 80, 0), "b": (118, 58, 20), "m": (215, 165, 110), "l": (165, 95, 45),
          "y": (255, 215, 0), "s": (255, 110, 0), "z": (160, 20, 30), "a": (255, 255, 255)}
# Augen: k = offen; zu und staunend werden darüber gezeichnet
HASE = [".ww...ww.", ".wr...rw.", ".wr...rw.", ".wwwwwww.", "wwwwwwwww", "wwwwwwwww", "wwwwrwwww", ".wwwwwww.", "..wwwww..", ".wwwwwww.", "wwwwwwwww", "www...www"]
FUCHS = ["o.........o", "oo.......oo", "ooooooooooo", "ooooooooooo", "wwoooooooww", "wwwwokowwww", ".wwwwwwwww.", "..ooooooo..", ".ooowwwooo.", "ooowwwwwooo", "ooo.....ooo"]
BAER = [".bbb.......bbb.", ".bbbbbbbbbbbbb.", "..bbbbbbbbbbb..", "..bbbbbbbbbbb..", "..bbbbmmmbbbb..", "..bbbmmkmmbbb..", ".bbbbbmmmbbbbb.", "bbbbbbbbbbbbbbb",
        "bbbbblllllbbbbb", "bbbbblllllbbbbb", ".bbbb.....bbbb."]
ENTE = ["..yy.", "..yks", "yyyy.", "yyyy."]
RAND_L, RAND_R, OBEN, UNTEN = 4, 48, 10, 14
KOMMT, SPRUNG, PLATSCH, LEER, ENDE = 40, 80, 92, 122, 220
LACHT = 180


def wasser_hoehe(x, f):
    """Zeile der Wasseroberfläche an der Stelle x."""
    if f < PLATSCH:
        return OBEN
    u = f - PLATSCH
    y = OBEN + 5.2 * min(1, max(0, (u - 6) / (LEER - PLATSCH - 6)))
    front = 4 + u * 2.1                                 # zwei Wellenberge laufen vom Bären nach beiden Seiten
    d = abs(abs(x - 37) - front)
    return y - max(0, 8.5 - d * 1.1) * (1 if u < 26 else 0)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for x, h in ((60, 5),):      # Wald in der Ferne
            for k in range(h):
                b.rechteck(x - k, 10 - h + k, 2 * k + 1, 1, WALD)
        b.rechteck(0, OBEN, 64, 1, SCHNEE)
        b.rechteck(0, OBEN + 1, 64, 5, SCHNEE_D)
        b.rechteck(RAND_L, OBEN, RAND_R - RAND_L, 5, GRUND)
        b.rechteck(RAND_L, 15, RAND_R - RAND_L, 1, SCHNEE_D)
    leer.rechteck(RAND_L, OBEN, RAND_R - RAND_L, 5, WASSER)
    leer.rechteck(RAND_L, OBEN, RAND_R - RAND_L, 1, WELLE)


def augen(bild, x1, x2, y, art, blick=0, breit=3):
    if art == "zu":
        for x in (x1 - 1, x2 + 2 - breit):
            bild.rechteck(x, y, breit, 1, FARBEN["k"])
    elif art == "gross" and breit == 2:                 # beim weißen Hasen reicht ein großer dunkler Punkt
        for x in (x1 - 1, x2):
            bild.rechteck(x + blick, y - 1, 2, 2, FARBEN["k"])
    elif art == "gross":
        for x in (x1, x2):
            bild.rechteck(x - 1, y - 1, 3, 3, FARBEN["a"])
            bild.setze(x + blick, y, FARBEN["k"])
    else:
        for x in (x1, x2):
            bild.rechteck(x + blick, y - 1, 1, 2, FARBEN["k"])


def figur(bild, x, unten, zeilen):
    bild.figur(round(x), round(unten) - len(zeilen) + 1, zeilen, FARBEN)
    return round(x), round(unten) - len(zeilen) + 1


def extra(bild, f, leer):
    trocken = f >= PLATSCH + 16
    lacht = f >= LACHT
    blinzelt = trocken and f % 34 < 4
    schaut = 1 if KOMMT + 8 <= f < PLATSCH else 0
    hopst = (f // 5) % 2 if lacht else 0
    art = "zu" if f < KOMMT + 8 or blinzelt or lacht or PLATSCH + 2 <= f < PLATSCH + 16 else "gross" if trocken else "auf"
    blick = (1 if 138 <= f < 162 else 0) if trocken else schaut
    # Hase
    x, y = figur(bild, 6, 14 - hopst, HASE)
    augen(bild, x + 2, x + 6, y + 5, art, blick, 2)
    if lacht:
        bild.rechteck(x + 3, y + 7, 3, 1, FARBEN["z"])
    # Fuchs
    x, y = figur(bild, 17, 14 - (1 - hopst if lacht else 0) , FUCHS)
    augen(bild, x + 3, x + 7, y + 3, art, blick)
    if lacht:
        bild.rechteck(x + 4, y + 6, 3, 1, FARBEN["z"])
    # Bär
    if f >= KOMMT:
        bx, by = pfad(f, [(KOMMT, 66, 9), (KOMMT + 24, 48, 9), (SPRUNG, 48, 9), (PLATSCH, 30, 14), (ENDE, 30, 14)])
        if f < KOMMT + 24:
            by -= (f // 4) % 2
        if SPRUNG <= f < PLATSCH:
            p = (f - SPRUNG) / (PLATSCH - SPRUNG)
            by -= 5 * 4 * p * (1 - p) * 0.4
        x, y = figur(bild, bx, max(10, by) - (hopst if lacht else 0), BAER)
        ba = "zu" if lacht or blinzelt or SPRUNG <= f < PLATSCH + 16 else "gross" if trocken else "auf"
        augen(bild, x + 4, x + 10, y + 3, ba, -1 if 138 <= f < 162 or (f < SPRUNG and f >= KOMMT + 20) else 0)
        if lacht or KOMMT + 24 <= f < PLATSCH:
            bild.rechteck(x + 6, y + 6, 3, 1, FARBEN["z"])
    # Wasser vor den Bäuchen
    if f < LEER + 4:
        for x in range(0, 64):
            drin = RAND_L <= x < RAND_R
            h = round(wasser_hoehe(x, f))
            if drin and h <= UNTEN:
                bild.rechteck(x, h, 1, UNTEN - h + 1, WASSER)
                bild.rechteck(x, h, 1, 1, WELLE)
            elif not drin and h < OBEN:                 # die Welle schwappt über den Rand
                bild.rechteck(x, h, 1, OBEN - h, WASSER)
                bild.rechteck(x, h, 1, 1, WELLE)
    if PLATSCH + 12 <= f:                               # nasser Schnee am Rand
        for x0, b in ((0, 4), (48, 16)):
            bild.rechteck(x0, OBEN, b, 1, NASS)
    # die Ente schwimmt, fliegt mit der Welle hoch und landet auf dem Bären
    ex, ey = pfad(f, [(0, 33, 9), (KOMMT, 34, 9), (SPRUNG, 30, 9), (PLATSCH, 29, 9), (PLATSCH + 10, 32, -6), (LEER, 35, -6), (LEER + 10, 35, 4), (ENDE, 35, 4)])
    figur(bild, ex, ey - (hopst if lacht else 0), ENTE)
    if f < SPRUNG:                                      # Dampf
        for k, x0 in enumerate((15, 30, 43)):
            w = (f + k * 13) % 40
            if w < 30:
                bild.rechteck(x0 + round(math.sin(w / 5)), 8 - w // 4, 2, 1, (150, 172, 215) if w < 18 else (84, 106, 160))
    if LEER <= f < LACHT - 24:                               # es tropft
        for k, x0 in enumerate((5, 28, 45)):
            w = (f * 2 + k * 11) % 36
            if w < 14:
                bild.setze(x0, 8 + w // 2, WELLE)


bilder = szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra)
