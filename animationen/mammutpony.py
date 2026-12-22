"""Dem Mammut hängen die Haare so tief ins Gesicht, dass es erst gegen den Schneemann und dann gegen die Tanne läuft. Da klettert die Maus hinauf und bindet ihm die Fransen mit einer roten Schleife hoch, und es sieht mit großen Augen zum ersten Mal den Schnee."""
import math

from szene import eff, szene
from _buehne import draussen, huepft, weich
from _figurinen import bogen
from _form import mal, tannenbaum
from _gestalten import maus
from _stell import platzer, zu

NAME = "mammutpony"
TITEL = "Das Mammut und die Schleife"
MODELL = "Opus 5.6"

HIMMEL = (34, 52, 140)
BRAUN, FRANSE, ZAHN = (190, 108, 56), (122, 62, 34), (255, 248, 220)
# Blick nach rechts, 20 breit; o = Stelle für Augen und Fransen
MAMMUT = ["....bbbb...bbbbb....", "..bbbbbbb.bbbbbbb...", ".bbbbbbbbbbbbbbbbb..", "bbbbbbbbbbbbbbbbbbb.", "bbbbbbbbbbbbbbbbbbb.", "bhbbhbbhbbbbbbbbbbbb", "bhbhhbhhbhbbbbbbzbbb", ".hhhhhhhhhb.bbbzz.bb", ".hbh.hhbhb...zzz..bb", ".bbb.bbb.bbb.....bb.", ".bbb.bbb.bbb....bb..", ".ddd.ddd.ddd........"]
MC = {"b": BRAUN, "h": FRANSE, "z": ZAHN, "d": FRANSE}
MANN = ["..vvv..", ".vvvvv.", ".wwwww.", ".wkwkw.", ".wwoow.", "rrrrrrr", "wwwwwww", "wwwkwww", "wwwwwww", ".wwwww."]
NF = {"v": (170, 80, 220), "w": (250, 250, 255), "k": (24, 22, 50), "o": (255, 130, 30), "r": (240, 50, 70)}
SM, TA = 57, 5                                          # Schneemann und Tanne
LOS, BUMS, DREHT, BUMS2, MITTE, KOMMT, OBEN, BINDET, SIEHT, ENDE = 6, 36, 52, 84, 108, 110, 134, 140, 156, 216


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    wackelt = round(math.sin((f - BUMS2) * 0.9) * max(0, 1.6 - (f - BUMS2) / 12)) if f >= BUMS2 else 0
    tannenbaum(bild, TA + wackelt, 3, 12, hell=(0, 125, 50))
    if f < BUMS2:                                       # Schnee auf den Zweigen
        for dx, y in ((-3, 6), (3, 6), (-5, 9), (5, 9), (0, 3)):
            bild.rechteck(TA + dx - 1 if dx else TA, y, 3 if dx else 1, 1, (240, 244, 255))
    elif f < BUMS2 + 26:
        for k in range(8):
            bild.setze(TA - 4 + 2 * k, min(13, 4 + (f - BUMS2) * 0.5 + k % 3), (240, 244, 255))
    wackelt = round(math.sin((f - BUMS) * 0.9) * max(0, 1.6 - (f - BUMS) / 12)) if f >= BUMS else 0
    z = list(MANN)
    if BUMS <= f < BUMS + 24 or zu(f, 56, 30):
        z[3] = ".wwwww."
    if BUMS <= f < BUMS + 24:                           # der Hut fliegt hoch und fällt zurück
        mal(bild, SM + wackelt, 13, z[2:], NF)
        _, y = bogen((f - BUMS) / 24, 0, 5, 0, 5, 5)
        mal(bild, SM, max(1, y), z[:2], NF)
    else:
        mal(bild, SM, 13, z, NF)


def ort(f):
    """(x, nach links?, läuft?) des Mammuts."""
    if f < LOS:
        return 24, False, False
    if f < BUMS:
        return 24 + 19 * weich(f, LOS, BUMS + 10) / weich(BUMS, LOS, BUMS + 10), False, True
    if f < DREHT:
        return 43 - 2 * weich(f, BUMS, BUMS + 6), False, False
    if f < BUMS2:
        return 41 - 20 * weich(f, DREHT, BUMS2 + 10) / weich(BUMS2, DREHT, BUMS2 + 10), True, True
    if f < MITTE - 12:
        return 21 + 2 * weich(f, BUMS2, BUMS2 + 6), True, False
    return 23 + 5 * weich(f, MITTE - 12, MITTE), False, f < MITTE


def extra(bild, f, leer):
    x, links, geht = ort(f)
    x = round(x)
    s = -1 if links else 1
    y = 13
    if f > SIEHT + 18:
        y -= huepft(f, 1, 13)
    z = list(MAMMUT)
    if geht and (f // 5) % 2:
        z[9:] = ["bbb.bbb.bbb......bb.", "bbb.bbb.bbb.....bb..", "ddd.ddd.ddd........."]
    mal(bild, x, y, z, MC, links)
    # Fransen oder Schleife, gezählt vom linken Rand der Figur aus
    def px(dx, dy, b, h, c):
        bild.rechteck(x - 10 + dx if s > 0 else x + 10 - dx - b, y - 11 + dy, b, h, c)
    if f < BINDET + 6:
        wippt = (f // 5) % 2 if geht else 0
        px(11, 0, 7, 3, FRANSE)
        for k in range(4):                              # der dichte Pony reicht bis über die Augen
            px(11 + 2 * k, 3, 2, 3 if (k + wippt) % 2 else 2, FRANSE)
    else:
        px(12, 0, 3, 1, FRANSE)                         # der Schopf steht oben, die Schleife hält ihn
        px(11, -1, 2, 2, (245, 40, 60))
        px(15, -1, 2, 2, (245, 40, 60))
        px(13, 0, 2, 1, (255, 140, 150))
        gross = f < SIEHT + 24
        for dx in (12, 16):
            px(dx, 2, 3, 3, (255, 255, 255))
            if zu(f, 44, 28) or not gross and (f // 14) % 3 == 2:
                px(dx, 2, 3, 2, BRAUN)
            else:
                px(dx + 1, 3, 1, 2, (20, 14, 30)) if gross else px(dx + 1, 2, 2, 2, (20, 14, 30))
    # die Maus klettert am Rüssel hinauf
    if f >= KOMMT:
        if f < OBEN:
            p = (f - KOMMT) / (OBEN - KOMMT)
            if p < 0.5:
                mx, my = 50 - 12 * (p / 0.5), 13
            else:
                q = (p - 0.5) / 0.5
                mx, my = 38 - 11 * q, 13 - 8 * min(1, q * 1.3)
            maus(bild, mx, my, f, True)
        elif f < SIEHT:                                 # sie bindet auf dem Rücken sitzend
            maus(bild, x - 1, 5 - ((f // 3) % 2 if f < SIEHT - 6 else 0), f)
        else:
            maus(bild, x - 1, y - 8, f)
    platzer(bild, f, BUMS, 53, 8, (255, 240, 120), 6, 12)
    platzer(bild, f, BUMS2, 11, 8, (255, 240, 120), 6, 12)


bilder = szene("kammer", [], [eff("frage", BUMS + 8, 14, 27, 1), eff("frage", BUMS2 + 6, 14, 39, 1), eff("ausruf", SIEHT, 14, 44, 2), eff("herz", SIEHT + 22, 28, 45, 4)], ende=ENDE, hinten=hinten, extra=extra)
