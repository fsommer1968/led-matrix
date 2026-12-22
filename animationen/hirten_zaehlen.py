"""Das Schaf kann in der Heiligen Nacht vor Aufregung nicht einschlafen, da zählt es in Gedanken Hirten, die einer nach dem anderen über den Zaun springen. Beim dritten fallen ihm die Augen zu, und der vierte legt sich gleich dazu."""
import math

from szene import eff, schnarchen, szene
from _buehne import draussen, weich

NAME = "hirten_zaehlen"
TITEL = "Hirten zählen"
MODELL = "Opus 5.6"

HIMMEL, GRAS, GRAS_D, STERN = (10, 16, 66), (30, 110, 60), (14, 62, 36), (255, 220, 90)
WOLKE, WIESE, ZAUN = (214, 226, 255), (70, 190, 90), (150, 80, 24)
F = {"w": (245, 245, 238), "g": (188, 194, 214), "k": (66, 62, 84), "n": (20, 16, 30), "a": (255, 255, 255), "p": (255, 150, 170)}
# das Schaf liegt links, Blick nach rechts
SCHAF = ["...www.www......", "..wwwwwwwwwkk...", ".wwwwwwwwwkkkkk.", "wwwwwwwwwwkkkkkk", "wwwwwwwwwwkkkkkk", "wwwwwwwwwwwkkkk.", "wwwwwwwwwwwwkk..", ".gwwwwwwwwwwg...", "..gg.kk.gg.kkk.."]
HF = {"h": (120, 60, 14), "s": (238, 190, 156), "b": (160, 100, 50), "m": (130, 40, 170), "k": (30, 16, 30), "o": (150, 80, 24)}
HIRTE = [".hhh..o", "hhhhh.o", ".sks..o", ".bbb..o", "mmmmmso", ".mmm..o", ".k.k..."]
SPRUNG = [".hhh..o", "hhhhh.o", ".sks..o", ".bbb..o", "mmmmmso", ".mmm..o", "k...k.."]
LIEGT = ["......hh", ".mmmbshh", "kmmmmskh", "kmmmbshh"]
SX, SY, ZX = 1, 5, 44                                   # das Schaf, der Zaun
BLASE, ERSTER, TAKT, MUEDE, VIERTER, LEGT, ENDE = 18, 38, 32, 128, 136, 162, 244


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL, GRAS, GRAS_D)
    for b in (bild, leer):
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            b.setze(12 + dx, 1 + dy, STERN)


def wolke(bild, f):
    """Die Gedankenblase mit Wiese und Zaun."""
    u = f - BLASE
    if u < 0:
        return False
    if u >= 2:
        bild.rechteck(18, 5, 2, 1, WOLKE)
    if u >= 5:
        bild.rechteck(21, 3, 2, 2, WOLKE)
    if u < 8:
        return False
    p = min(1, (u - 8) / 7)
    h = round(19 * p)
    bild.rechteck(44 - h, 1, 2 * h, 11, WOLKE)
    bild.rechteck(44 - max(0, h - 2), 0, 2 * max(0, h - 2), 13, WOLKE)
    if p < 1:
        return False
    bild.rechteck(25, 11, 38, 1, WIESE)
    bild.rechteck(27, 12, 34, 1, WIESE)
    for x in (ZX - 1, ZX + 2):
        bild.rechteck(x, 7, 1, 4, ZAUN)
    bild.rechteck(ZX - 2, 8, 6, 1, ZAUN)
    return True


def hirte(bild, x, sprung):
    y = 10 - round(4 * math.sin(math.pi * sprung)) if sprung else 10
    z = SPRUNG if sprung else HIRTE
    for dy, reihe in enumerate(z):
        for dx, c in enumerate(reihe):
            px = round(x) - 3 + dx
            if c != "." and 26 <= px <= 61:
                bild.setze(px, y - 6 + dy, HF[c])


def hirten(bild, f):
    for n in range(3):
        u = f - ERSTER - n * TAKT
        if 0 <= u < TAKT + 4:
            x = 22 + 44 * u / (TAKT + 4)
            sprung = (x - 36) / 18 if 36 < x < 54 else 0
            hirte(bild, x, sprung)
    if VIERTER <= f:                                    # der vierte gähnt und legt sich vor den Zaun
        x = 22 + 11 * weich(f, VIERTER, VIERTER + 16)
        if f < LEGT:
            hirte(bild, x + 1, 0)
            if f >= VIERTER + 17:
                bild.rechteck(round(x), 7, 1, 1, (120, 10, 20))
        else:
            bild.figur(29, 7, LIEGT, HF)


def schaf(bild, f):
    atmet = 1 if f >= MUEDE and (f // 15) % 2 else 0
    bild.figur(SX, SY + atmet, SCHAF[: 8 if atmet else 9], F)
    # die Augen: erst hellwach, nach jedem Hirten etwas müder
    n = sum(f >= ERSTER + TAKT * (k + 0.7) for k in range(3))
    y = SY + atmet + 3
    if f >= MUEDE or f < ERSTER and f % 31 < 3:
        bild.rechteck(SX + 12, y, 2, 1, F["n"])
        bild.setze(SX + 14, y - 1, F["k"])
    else:
        hoch = 3 - n
        bild.rechteck(SX + 11, y - 1 + (3 - hoch), 3, hoch, F["a"])
        bild.setze(SX + 13 if f >= BLASE else SX + 12, y + 1 if n else y, F["n"])
    bild.setze(SX + 15, SY + atmet + 4, F["p"])


def extra(bild, f, leer):
    if wolke(bild, f):
        hirten(bild, f)
    schaf(bild, f)
    if f >= LEGT + 4:
        schnarchen(bild, f, 39, 4, (90, 110, 210))
        schnarchen(bild, f + 20, 17, 7, (150, 170, 240))


bilder = szene("kammer", [], [eff("ausruf", 4, 10, 20, 1)], ende=ENDE, hinten=hinten, extra=extra)
