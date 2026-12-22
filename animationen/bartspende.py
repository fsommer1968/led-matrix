"""Das frisch geschorene Schaf zittert nackt im Schnee, da schneidet sich der Weihnachtsmann den langen weißen Bart ab und legt ihn dem Schaf um. Das ist wieder wollig und warm, und ihm selbst wächst mit einem Plopp ein neuer, noch viel längerer."""
import math

from szene import eff, szene
from _buehne import draussen
from _stell import platzer, zu

NAME = "bartspende"
TITEL = "Die Bartspende"
MODELL = "Opus 5.6"

HIMMEL = (30, 54, 150)
C = {"r": (225, 20, 35), "w": (255, 255, 255), "h": (245, 200, 165), "k": (20, 20, 40), "n": (255, 110, 110), "g": (255, 205, 50), "s": (60, 50, 70), "m": (130, 20, 40), "f": (255, 160, 150)}
KOPF = [
    "....rrrrr....",
    "...rrrrrrrr..",
    "..rrrrrrr.ww.",
    "..wwwwwwwwww.",
    "..hhhhhhhhh..",
    "..hhhhnhhhh..",
]
BART = ["..wwwwwwwww..", ".rwwwwwwwwwr.", "rrwwwwwwwwwrr", "rrwwwwwwwwwrr", "rrrwwwwwwwrrr", "hrrrwwwwwrrrh", ".ssssgwgssss.", ".rrrrrrrrrrr."]
KINN = ["..hhhhhhhhh..", ".rrhhhhhhhrr.", "rrrrhhhhhrrrr", "rrrrwwwwwrrrr", "rrrrrwwwrrrrr", "hrrrrwwwrrrrh", ".ssssgggssss.", ".rrrrrrrrrrr."]
LANG = ["..wwwwwwwww..", ".wwwwwwwwwww.", "wwwwwwwwwwwww", "wwwwwwwwwwwww", "rwwwwwwwwwwwr", "hwwwwwwwwwwwh", ".swwwwwwwwws.", ".rwwwwwwwwwr."]
WX, SX = 9, 38                                          # linke Kanten
S = {"p": (250, 175, 170), "d": (205, 125, 130), "k": (50, 44, 60), "w": (255, 255, 255), "g": (222, 230, 250), "a": (255, 255, 255)}
NACKT = ["..........kk....", ".........kkkkk..", "..ppppppppkkak..", ".pppppppppkkkkk.", "pppppppppppkkkk.", ".ppppppppp......", "..d.d...d.d.....", "..d.d...d.d.....", "..k.k...k.k....."]
WOLLIG = [".ww.wwww.wkk....", "wwwwwwwwwkkkkk..", "wwwwwwwwwwkkak..", "wwwwwwwwwwkkkkk.", "wwwwwwwwwwwkkkk.", "wwgwwwgwwwww....", ".wwwwwwwwww.....", "..k.k...k.k.....", "..k.k...k.k....."]
SIEHT, SCHNIPP, AB, FLIEGT, WARM, NACKTKINN, DRUECKT, PLOPP, FREUT, ENDE = 26, 46, 72, 78, 94, 116, 150, 164, 178, 226


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def weihnachtsmann(bild, f):
    y = 0
    if DRUECKT <= f < PLOPP:
        x = WX + (f // 2) % 2
    else:
        x = WX
    unten = BART if f < AB else KINN if f < PLOPP else LANG
    bild.figur(x, y, KOPF, C)
    bild.figur(x, y + 6, unten, C)
    # Augen: er schaut zum Schaf hinüber, kneift sie beim Drücken zu
    for ax in (x + 4, x + 8):
        if DRUECKT <= f < PLOPP or zu(f) or f >= FREUT and (f // 10) % 2:
            bild.rechteck(ax - 1, 4, 2, 1, C["k"])
        else:
            bild.setze(ax, 4, C["k"])
    if f < AB or f >= PLOPP:
        bild.rechteck(x + 5, y + 7, 3, 1, C["m"])
    else:
        bild.rechteck(x + 5, y + 6, 3, 1, C["m"])
        if DRUECKT <= f < PLOPP:
            for dx in (2, 9):
                bild.rechteck(x + dx, y + 5, 2, 2, C["f"])
        elif NACKTKINN <= f < DRUECKT:                  # er fühlt nach: nichts mehr da
            hy = y + 8 - (f // 6) % 2
            bild.rechteck(x + 9, hy, 2, 2, C["h"])
            bild.linie(x + 11, y + 11, x + 10, hy + 2, C["r"])
    if SCHNIPP <= f < AB:                               # die Schere klappert am Bart entlang
        sx = x + 12 - round(9 * (f - SCHNIPP) / (AB - SCHNIPP))
        auf = (f // 3) % 2
        for k in range(1, 5):
            bild.setze(sx - k, 7 - (k + 1) // 2 * auf, (225, 235, 255))
            bild.setze(sx - k, 7 + (k + 1) // 2 * auf, (225, 235, 255))
        bild.rechteck(sx, 6 if auf else 7, 2, 1, (90, 160, 255))
        bild.rechteck(sx, 8, 2, 1, (90, 160, 255))


def wolke(bild, x, y):
    """Der abgeschnittene Bart im Flug."""
    for r, (a, b) in enumerate(((1, 9), (0, 11), (0, 11), (1, 9), (3, 5))):
        bild.rechteck(round(x) - 5 + a, round(y) - 2 + r, b, 1, C["w"])


def schaf(bild, f):
    y = 5
    if f < WARM:
        x = SX + ((f // 2) % 2 if f % 40 < 30 else 0)
        bild.figur(x, y, NACKT, S, spiegeln=True)
        if f % 40 < 30:                                 # Zitterstriche
            for dx, dy in ((18, 4), (18, 8), (-2, 6)):
                bild.rechteck(SX + dx, dy + 1, 1, 2, (150, 200, 255))
        augex = x + 3
    else:
        huepft = WARM + 6 <= f < NACKTKINN or f >= FREUT
        y -= round(1.6 * abs(math.sin(f * 0.3))) if huepft else 0
        x = SX
        bild.figur(x, y, WOLLIG, S, spiegeln=True)
        augex = x + 3
    if zu(f, 50, 20):
        bild.setze(augex, y + 2, S["k"])


def extra(bild, f, leer):
    schaf(bild, f)
    weihnachtsmann(bild, f)
    if AB <= f < FLIEGT:
        wolke(bild, WX + 6, 9)
    elif FLIEGT <= f < WARM:
        p = (f - FLIEGT) / (WARM - FLIEGT)
        wolke(bild, WX + 8 + (SX - WX + 1) * p, 9 - 1 * p - 16 * p * (1 - p))
    platzer(bild, f, PLOPP, WX + 6, 9, (255, 230, 120), 9, 10)


bilder = szene("kammer", [], [eff("frage", SIEHT, 16, 30, 3), eff("herz", WARM + 4, 20, 32, 3), eff("ausruf", NACKTKINN + 4, 16, 30, 3), eff("herz", FREUT + 4, 30, 31, 3)], ende=ENDE, hinten=hinten, extra=extra)
