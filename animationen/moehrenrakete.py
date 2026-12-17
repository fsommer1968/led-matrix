"""Um Mitternacht fängt die Möhrennase des Schneemanns an zu zischen und zu sprühen und schießt wie eine Rakete in den Himmel, wo sie als goldener Stern zerplatzt. Der Schneemann steht verdutzt ohne Nase da, bis aus dem Stern eine neue Möhre herabtrudelt und genau an ihrem alten Platz landet."""
import math

from szene import blume, eff, szene
from _pfad import pfad

NAME = "moehrenrakete"
TITEL = "Die Möhrenrakete"
MODELL = "Opus 5.5"

SX = 12                                             # linke Kante des Schneemanns
NX, NY = SX + 7, 8                                  # Ansatz der Nase
SCHNEEMANN = (["...kkk...", "...kkk...", "..kkkkk..", "..wwwww..", "..wbwbw..", "..wwwww..", "..rrrrr..", ".wwwwwwr.",
               "wwwwbwwww", "wwwwwwwww", ".wwwbwww."],
              {"k": (90, 90, 115), "w": (235, 240, 255), "b": (20, 20, 40), "r": (255, 0, 30)})
MOEHRE, SPITZE = (255, 110, 0), (255, 170, 40)
GOLD = (255, 200, 40)
ZISCHT, START, PLATZT, FAELLT, LANDET = 76, 96, 122, 150, 184
SX_, SY_ = 41, 3                                    # dort platzt der goldene Stern
FLUG = [(START, NX + 2, NY), (101, 25, 7), (107, 30, 5), (114, 35, 4), (PLATZT, SX_, SY_)]
FALL = [(FAELLT, SX_, SY_ + 1), (158, 38, 2), (166, 33, 3), (174, 27, 5), (LANDET, NX + 2, NY)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, (4, 6, 30))
        b.rechteck(0, 13, 64, 3, (60, 70, 120))
        b.rechteck(0, 13, 64, 1, (105, 118, 165))
        for sx, sy in ((4, 2), (29, 1), (58, 6), (35, 9)):
            b.setze(sx, sy, (150, 150, 190))
        b.figur(SX, 3, *SCHNEEMANN)


def moehre(bild, x, y, dx, dy):
    """Möhre aus drei Punkten, Spitze bei (x, y), Richtung (dx, dy)."""
    n = math.hypot(dx, dy) or 1
    dx, dy = dx / n, dy / n
    bild.setze(x - 2 * dx, y - 2 * dy, MOEHRE)
    bild.setze(x - dx, y - dy, MOEHRE)
    bild.setze(x, y, SPITZE)


def goldstern(bild, f, t):
    """Goldener Stern, der aus der Möhre wird und am Himmel funkelt."""
    u = f - t
    if 0 <= u < FAELLT - t + 6:
        r = 1 if u < 3 else 2
        for k in range(-r, r + 1):
            bild.setze(SX_ + k, SY_, GOLD)
            bild.setze(SX_, SY_ + k, GOLD)
        if u >= 3 and (f // 4) % 2:
            for d in (-1, 1):
                bild.setze(SX_ + d, SY_ + d, GOLD)
                bild.setze(SX_ + d, SY_ - d, GOLD)
        bild.setze(SX_, SY_, (255, 255, 220))


def extra(bild, f, leer):
    for t, x, y, farbe in ((52, 56, 5, (0, 200, 255)), (64, 60, 3, (255, 0, 160)), (204, 56, 4, (120, 255, 80)),
                           (220, 60, 3, (255, 0, 160))):  # in der Ferne beginnt das neue Jahr
        blume(bild, f, t, x, y, farbe, 3)
    if f < START:                                       # die Nase sitzt noch und zischt
        zittert = (f // 2) % 2 if f >= ZISCHT + 10 else 0
        moehre(bild, NX + 2 + zittert, NY, 1, 0)
        if f >= ZISCHT:
            for k in range(3):
                if (f + k) % 3:
                    bild.setze(NX + 1 - (f + k * 2) % 3, NY - 1 + (f // 2 + k) % 3, (255, 230, 120) if k else (255, 255, 255))
    elif f < PLATZT:                                    # Flug mit Funkenschweif
        x, y = pfad(f, FLUG)
        vx, vy = (a - b for a, b in zip((x, y), pfad(f - 2, FLUG)))
        for k in range(1, 5):
            if (f + k) % 3:
                tx, ty = pfad(f - k * 2, FLUG)
                bild.setze(round(tx), round(ty), (255, 200, 80) if k < 3 else (140, 70, 0))
        moehre(bild, round(x), round(y), vx, vy)
    blume(bild, f, PLATZT, SX_, SY_, GOLD, 6)
    goldstern(bild, f, PLATZT)
    if FAELLT <= f < LANDET:                            # eine neue Möhre trudelt herab
        x, y = pfad(f, FALL)
        w = (f - FAELLT) * 0.5
        if f >= LANDET - 4:
            w = 0
        moehre(bild, round(x + math.cos(w)), round(y + math.sin(w)), math.cos(w), math.sin(w))
    elif f >= LANDET:                                   # sitzt wieder fest
        moehre(bild, NX + 2, NY, 1, 0)
        if f < LANDET + 8:
            for dx, dy in ((0, -2), (2, -2), (0, 2), (2, 2)):
                bild.setze(NX + 1 + dx, NY + dy, (255, 255, 255))


bilder = szene("kammer", [],
    [eff("ausruf", ZISCHT + 6, 14, 24, 1), eff("frage", 128, 20, 23, 2), eff("herz", LANDET + 10, 40, 9, 4)],
    ende=240, hinten=hinten, extra=extra)
