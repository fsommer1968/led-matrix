"""Der Fuchs jagt den Hasen rund um den dicken Baum, da setzt sich der Hase gemütlich daneben, und der Fuchs rennt allein weiter, immer schneller. Bis er etwas Buschiges erwischt und kräftig zubeißt: Es ist sein eigener Schwanz."""
import math

from szene import eff, szene
from _buehne import huepft
from _form import mal
from _raffen import gerafft
from _stell import zu

NAME = "baumrunde"
TITEL = "Rund um den Baum"
MODELL = "Opus 5.6"

HIMMEL, WIESE, KANTE = (26, 34, 104), (96, 116, 196), (170, 190, 245)
STAMM, STAMM_H, STAMM_D = (176, 112, 72), (214, 150, 100), (120, 72, 50)
FUCHS = ["..........f..f.", "ww........ffff.", "wffff....fffff.", ".ffffffffffkffk", "...fffffffffww.", "...ffffffff....", "...f.f...f.f..."]
FUCHS2 = FUCHS[:6] + ["..f...f.f...f.."]
# er hat den eigenen Schwanz im Maul: der läuft von hinten in hohem Bogen nach vorn
BISS = ["....ttttttt...", "..ttttttttttt.", ".ttt.......ttt", "sss.f..f....tt", "sss.ffff....tt", "ssskffkfffffft", "wwwwffffffffff", ".wwwfffffffff.", "....fffffffff.", "....f.f...f.f."]
FF = {"f": (255, 120, 30), "w": (255, 250, 240), "k": (24, 14, 30), "t": (255, 165, 80), "s": (255, 245, 225)}
HASE = [".....ww..", "....ww...", ".....wwww", ".wwwwwwkw", "wwwwwwwwp", ".wwwwwww.", ".w.w..ww."]
HASE2 = HASE[:6] + ["w.w....ww"]
SITZT = [".w..w.", ".p..p.", ".wwww.", ".kwwk.", ".wppw.", "wwwwww", ".wwww.", "ww..ww"]
HF = {"w": (250, 250, 255), "p": (255, 150, 180), "k": (20, 15, 40)}
BX, HX = 30, 57                                         # Baum, Platz des Hasen
VORN, HINTER = 15, 11                                   # Zeile der Füße vor und hinter dem Baum
HALT, BEISST, AUTSCH, ENDE = 118, 188, 198, 252
TEMPO, LANG = 2.35, 104                                 # große Runde: vorn nach rechts, hinten zurück


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 9, HIMMEL)
        b.rechteck(0, 9, 64, 1, KANTE)
        b.rechteck(0, 10, 64, 6, WIESE)


def gross(s):
    """Große Runde: (x, y, vorn?) nach s Pixeln; gewendet wird außerhalb des Bildes."""
    s %= 2 * LANG
    return (s - 20, VORN, True) if s < LANG else (LANG * 2 - s - 20, HINTER, False)


def eng(f):
    """Der Fuchs allein: enge Runden um den Stamm, immer schneller, am Ende vorn links."""
    p = (f - HALT) / (BEISST - HALT)
    w = math.pi / 2 + (6 * math.pi - math.pi / 2) * (0.72 * p + 0.28 * p * p)
    return BX - 15 * math.cos(w), 13 + 2 * math.sin(w), math.sin(w) >= 0, math.sin(w) < 0


def baum(bild):
    bild.rechteck(BX - 4, 0, 9, 13, STAMM)
    bild.rechteck(BX - 4, 0, 2, 13, STAMM_H)
    bild.rechteck(BX + 3, 0, 2, 13, STAMM_D)
    bild.rechteck(BX - 5, 12, 11, 2, STAMM)
    bild.setze(BX - 6, 13, STAMM_H)
    bild.setze(BX + 6, 13, STAMM_D)
    for x, y in ((-1, 3), (1, 7), (-2, 10)):
        bild.rechteck(BX + x, y, 2, 1, STAMM_D)
    for s in (-1, 1):                                   # Äste mit Schnee
        bild.rechteck(BX + (5 if s > 0 else -11), 1, 7, 1, STAMM)
        bild.rechteck(BX + (6 if s > 0 else -12), 0, 7, 1, (240, 245, 255))


def extra(bild, f, leer):
    schritt = (f // 3) % 2
    vorn, dahinter = [], []
    if f < HALT:
        x, y, v = gross(14 + TEMPO * f)
        (vorn if v else dahinter).append((x, y - schritt, HASE2 if schritt else HASE, HF, not v))
        x, y, v = gross(-18 + TEMPO * f) if f > 8 else (-30, 15, True)
        (vorn if v else dahinter).append((x, y - schritt, FUCHS2 if schritt else FUCHS, FF, not v))
    elif f < BEISST:
        x, y, v, links = eng(f)
        (vorn if v else dahinter).append((x, y - schritt, FUCHS2 if schritt else FUCHS, FF, links))
    for x, y, z, farben, links in dahinter:
        mal(bild, x, y, z, farben, links)
    baum(bild)
    for x, y, z, farben, links in vorn:
        mal(bild, x, y, z, farben, links)
    if f >= HALT:                                       # der Hase sitzt gemütlich da und schaut zu
        z = list(SITZT)
        froh = f > AUTSCH + 6
        if zu(f, 40, 10) or froh and (f // 8) % 2:
            z[3] = ".wwww."
        mal(bild, HX, 15 - (huepft(f, 2, 8) if froh else 0), z, HF)
    if f >= BEISST:                                     # er hat den eigenen Schwanz im Maul
        x = 15 + ((f // 2) % 2 if BEISST + 2 < f < AUTSCH + 14 else 0)
        z = list(BISS)
        if f > AUTSCH and (f // 6) % 2:
            z[5] = "ssskkfkkfffffft"[:14]
        mal(bild, x, 15 - (4 * math.sin(math.pi * min(1, (f - AUTSCH) / 10)) if f > AUTSCH else 0), z, FF)
        if f > AUTSCH + 6:                              # Sternchen vor Schmerz
            for k in range(3):
                w = f * 0.25 + k * 2.1
                bild.setze(x + 8 * math.cos(w), 3 + 1.5 * math.sin(w), (255, 235, 90))


bilder = gerafft(szene("kammer", [], [eff("ausruf", AUTSCH, 14, 23, 3)], ende=ENDE, hinten=hinten, extra=extra), 250)
