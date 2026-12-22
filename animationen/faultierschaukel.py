"""Das Faultier schläft kopfunter am Ast, die Mäuse halten seinen Bauch für eine Hängematte und klettern hinein. Es schaukelt sanft, öffnet ganz langsam ein Auge, lächelt und deckt sie mit seinen langen Armen zu."""
import math

from szene import eff, schnarchen, szene
from _buehne import draussen, weich
from _form import oval, strich
from _gestalten import maus, wurf

NAME = "faultierschaukel"
TITEL = "Die Faultierschaukel"
MODELL = "Opus 5.6"

HIMMEL = (22, 48, 138)
AST, AST_H = (196, 120, 60), (240, 246, 255)
FELL, FELL_H, FELL_D, KRALLE = (190, 160, 128), (228, 204, 170), (140, 108, 80), (255, 248, 220)
SCHAL = [(255, 60, 70), (255, 215, 60)]
KOMMT, HOPP, SITZT, WACH, LACHT, DECKT, SCHLAF, ENDE = (4, 14), (40, 62), 76, 108, 134, 156, 186, 250


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)
    for b in (bild, leer):
        b.rechteck(0, 1, 64, 2, AST)
        b.rechteck(0, 0, 64, 1, AST_H)


def pendel(f):
    """Seitlicher Ausschlag der Hängematte."""
    stark = 0.6 + 1.8 * weich(f, HOPP[0], SITZT) - 1.2 * weich(f, SCHLAF, SCHLAF + 30)
    return stark * math.sin(f * 0.11)


def bauch(x, f):
    """Oberkante des Bauchs an der Stelle x (ohne Ausschlag)."""
    tief = 0.6 * weich(f, HOPP[0] + 12, SITZT)
    return 7.4 + tief + 2.2 * math.cos((x - 30) * math.pi / 26)


def faultier(bild, f):
    d = pendel(f)
    zugedeckt = weich(f, DECKT, DECKT + 22)
    for x0 in (17, 21):                                 # Beine am Ast
        strich(bild, [(x0, 3), (x0 + d * 0.8, 9)], FELL if x0 == 21 else FELL_D, 2)
        bild.rechteck(x0, 0, 2, 2, KRALLE)
    for k, x0 in enumerate((40, 44)):                   # die Arme, bis sie die Mäuse zudecken
        if zugedeckt < 0.15:
            strich(bild, [(x0, 3), (x0 - 1 + d * 0.8, 9)], FELL_D if k else FELL, 2)
            bild.rechteck(x0, 0, 2, 2, KRALLE)
    for x in range(15, 47):                             # Bauch und Rücken
        o = bauch(x, f)
        rund = max(0, abs(x - 30.5) - 13)
        bild.rechteck(round(x + d), round(o), 1, max(1, round(5 - rund)), FELL)
        bild.setze(round(x + d), round(o), FELL_H)
    # der Kopf rechts
    kx, ky = round(47 + d), 8
    oval(bild, kx, ky, 5, 4, FELL)
    oval(bild, kx, ky + 1, 4, 2, FELL_H)
    offen = weich(f, WACH, WACH + 14)
    for s in (-1, 1):                                   # Augenstreifen und Augen
        bild.rechteck(kx + s * 3 - (s > 0), ky, 3 if s < 0 else 3, 1, FELL_D)
        ax = kx + s * 2
        auge = offen if s < 0 or f >= LACHT else 0
        if f >= SCHLAF or auge < 0.5 or f % 70 in (60, 61, 62):
            bild.rechteck(ax - (s < 0), ky, 2, 1, (60, 34, 24))
        else:
            bild.rechteck(ax - (s < 0), ky - 1, 2, 2, (255, 255, 255))
            bild.setze(ax - 1 if s < 0 else ax, ky, (20, 10, 20))
    bild.rechteck(kx - 1, ky + 1, 2, 1, (60, 34, 24))
    if f >= LACHT:
        bild.rechteck(kx - 2, ky + 3, 5, 1, (170, 60, 60))
        bild.setze(kx - 3, ky + 2, (170, 60, 60))
        bild.setze(kx + 2, ky + 2, (170, 60, 60))
    else:
        bild.rechteck(kx - 1, ky + 3, 2, 1, (170, 90, 80))


def arme(bild, f):
    """Ganz langsam senken sich die langen Arme über die Mäuse wie eine Decke."""
    p = weich(f, DECKT, DECKT + 22)
    if p < 0.15:
        return
    d = pendel(f)
    for k in range(2):
        w = (0.1 + 0.9 * p)
        ax, ay = 43 + d, 8 - k
        hx, hy = 41 - 18 * w, 2 + 6.2 * w - k
        strich(bild, [(ax, ay), ((ax + hx) / 2 + 1, (ay + hy) / 2 + 0.6 - 2.5 * (1 - p)), (hx, hy + 1)], FELL if k else FELL_D, 2)
        bild.rechteck(round(hx) - 1, round(hy) + 1, 1, 2, KRALLE)


def maeuse(bild, f):
    for n in range(2):
        t = HOPP[n]
        zx = (26, 33)[n]
        if f < t:
            p = weich(f, KOMMT[n], KOMMT[n] + 24)
            x = -6 + (13 - 7 * n + 6) * p
            maus(bild, x, 13 - (1 if 0 < p < 1 and (f // 4) % 2 else 0), f, schal=SCHAL[n], versatz=9 * n)
        else:
            q = min(1, (f - t) / 14)
            d = pendel(f)
            zy = bauch(zx, f) - 0.4 - 1.6 * weich(f, DECKT, DECKT + 16)
            mx, my = wurf(q, 13 - 7 * n, 13, zx + d, zy, 3)
            schlaeft = f >= SCHLAF - 10
            maus(bild, mx, my, f, schal=SCHAL[n], versatz=9 * n, zu_=schlaeft)


def extra(bild, f, leer):
    faultier(bild, f)
    maeuse(bild, f)
    arme(bild, f)
    if f < HOPP[0] - 4 or f >= SCHLAF + 8:
        schnarchen(bild, f, 54, 6, (190, 210, 255))


bilder = szene("kammer", [], [eff("ausruf", KOMMT[1] + 14, 12, 8, 5), eff("herz", LACHT + 6, 26, 56, 5)], ende=ENDE, hinten=hinten, extra=extra)
