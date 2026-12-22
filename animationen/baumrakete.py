"""Der alte Christbaum steht nach dem Fest traurig draußen im Schnee und schaut den Raketen zu. Da fängt er an zu zittern, unter ihm sprühen Funken, er hebt ab und platzt hoch oben als riesiger Baum aus lauter Lichtern, und wo er stand, wächst ein neues Bäumchen."""
import math

from basis import mischen
from szene import eff, gestalt, szene
from _buehne import draussen, rakete, weich

NAME = "baumrakete"
TITEL = "Die Baumrakete"
MODELL = "Opus 5.6"

HIMMEL = (12, 18, 72)
GRUEN, GRUEN_D, STAMM, AUGE, WEISS, MUND = (70, 140, 55), (45, 100, 45), (130, 78, 40), (16, 14, 30), (255, 255, 255), (90, 20, 30)
BREIT = [0, 1, 2, 1, 2, 3, 2, 3, 4, 5]                  # halbe Breite je Zeile
MX = 32
BUNT = [(255, 60, 70), (255, 210, 50), (80, 190, 255), (255, 120, 220), (255, 150, 40)]
ZITTERT, FUNKEN, HEBT, OBEN, VOLL, VERGLUEHT, SPROSS, ENDE = 74, 90, 108, 134, 164, 200, 206, 248


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for t, x, y, c in ((8, 9, 4, BUNT[0]), (30, 54, 4, BUNT[2]), (52, 12, 5, BUNT[1])):
        rakete(bild, f, t, x, y, c, 4)


def alter_baum(bild, f):
    if f >= OBEN:
        return
    x, y = MX, 3
    if ZITTERT <= f < HEBT:
        x += (0, 1, 0, -1)[(f // 2) % 4]
    if f >= HEBT:
        p = (f - HEBT) / (OBEN - HEBT)
        y = 3 - 18 * p * p
    y = round(y)
    for k, h in enumerate(BREIT):
        bild.rechteck(x - h, y + k, 2 * h + 1, 1, GRUEN_D if k in (3, 6) else GRUEN)
    for dx, dy in ((-4, 9), (3, 7), (-2, 5)):           # hier fehlen schon Nadeln
        bild.setze(x + dx, y + dy, STAMM)
    bild.rechteck(x, y + 10, 1, 1, STAMM)
    if f >= FUNKEN:                                     # der Schweif
        for k in range(9):
            fy = y + 10 + (k * 3 + f) % (9 if f >= HEBT else 4)
            fx = x + round(1.6 * math.sin(k * 2.4 + f * 0.7)) + (k % 3 - 1 if f >= HEBT else (k % 5 - 2))
            if y + 10 <= fy < 14:
                bild.setze(fx, fy, (255, 240, 120) if k % 3 == 0 else (255, 140, 20) if k % 3 == 1 else (255, 70, 30))
    # Gesicht: erst folgt der Blick den Raketen
    froh = f >= FUNKEN + 4
    blick = -1 if f < 26 or 50 <= f < ZITTERT else 1
    for s in (-1, 1):
        ax = x + (-3 if s < 0 else 2)
        bild.rechteck(ax, y + 7, 2, 2, WEISS)
        bild.setze(ax + (1 if blick > 0 else 0) if not froh else ax + (1 if s < 0 else 0), y + (7 if f < 66 or froh else 8), AUGE)
    if froh:
        bild.rechteck(x - 1, y + 9, 3, 1, (255, 90, 100))
    else:
        bild.rechteck(x - 1, y + 9, 2, 1, MUND)


def lichterbaum(bild, f):
    """Der große Baum aus Funken wächst von der Spitze nach unten."""
    if not OBEN <= f < VERGLUEHT + 12:
        return
    p = (f - OBEN) / (VOLL - OBEN)
    hell = 1 - 0.75 * weich(f, VERGLUEHT - 8, VERGLUEHT + 12)
    if hell <= 0.27:
        return
    zeilen = min(12, 1 + p * 13)
    for k in range(12):
        if k > zeilen:
            break
        halb = (1, 2, 4, 6, 4, 7, 9, 11, 8, 12, 15, 18)[k]
        for m, dx in enumerate(range(-halb, halb + 1, 2)):
            x, y = MX + dx, 1 + k
            if (m + k) % 4 == 1:
                c = BUNT[(m + k * 2) % 5] if (f // 7 + m + k) % 3 else WEISS
            else:
                c = (60, 220, 90)
            bild.setze(x, y, mischen(HIMMEL, c, round(hell * 4) / 4))
    for dx, dy in ((0, 0), (-1, 0), (1, 0), (0, -1), (0, 1), (-2, 0), (2, 0)):
        bild.setze(MX + dx, 1 + dy, mischen(HIMMEL, (255, 235, 90), round(hell * 4) / 4))


def spross(bild, f):
    if f < SPROSS:
        return
    h = min(4, (f - SPROSS) // 5)
    if h < 1:
        return
    y = 14 - h
    for k in range(h):
        halb = (0, 1, 1, 2)[k]
        bild.rechteck(MX - halb, y + k, 2 * halb + 1, 1, (60, 220, 90))


def maeuse(bild, f):
    for n, (x, links) in enumerate(((8, False), (56, True))):
        z, c = gestalt("maeuschen", "steht")
        hop = 1 if OBEN <= f and (f // 5 + n) % 2 else 0
        bild.figur(x - 4, 14 - len(z) - hop, z, c, spiegeln=links)


def extra(bild, f, leer):
    lichterbaum(bild, f)
    maeuse(bild, f)
    alter_baum(bild, f)
    spross(bild, f)


bilder = szene("kammer", [], [eff("ausruf", FUNKEN, 16, 18, 3), eff("ausruf", FUNKEN, 16, 46, 3), eff("herz", SPROSS + 18, 20, 32, 6)], ende=ENDE, hinten=hinten, extra=extra)
