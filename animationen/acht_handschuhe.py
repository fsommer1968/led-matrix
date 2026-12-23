"""Der Krake zittert vor Kälte an allen acht Armen, da setzt sich die Maus auf seinen Kopf und strickt ihm einen Handschuh nach dem anderen, jeder in einer anderen Farbe. Doch beim achten ist die Wolle zu Ende, da rutscht sie hinunter und kuschelt sich selbst um die letzte kalte Armspitze."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import draussen, weich
from _form import mal
from _gestalten import maus
from _manege import herzen
from _raffen import gerafft
from _stell import zu

NAME = "acht_handschuhe"
TITEL = "Handschuhe für acht Arme"
MODELL = "Opus 5.6"

HIMMEL = (30, 66, 164)
KRAKE = ["...lllllll...", "..lllllllll..", ".lllllllllll.", ".llwwlllwwll.", ".llwklllwkll.", ".lllllllllll.", ".llpllkllpll.", "..lllllllll.."]
LF = {"l": (186, 130, 255), "w": (255, 255, 255), "k": (24, 14, 50), "p": (255, 130, 190)}
ARM, ARM_D = (186, 130, 255), (150, 96, 226)
HAND = [".mmm.", "mmmmm", "mmmm.", "mmm..", "www.."]
FARBEN = ((255, 70, 90), (255, 205, 60), (70, 200, 110), (255, 140, 50), (70, 170, 255), (255, 110, 180), (240, 240, 255))
# Spitzen der Arme in der Reihenfolge, in der sie versorgt werden; die letzte bleibt kalt
SPITZEN = ((21, 4), (43, 4), (15, 9), (48, 9), (10, 4), (54, 4), (4, 9), (60, 9))
ERSTER, TAKT, LEER, RUTSCHT, DA, ENDE = 18, 17, 140, 160, 184, 254


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)


def armbahn(k, f):
    """Punkte vom Leib bis zur Spitze; die Spitze zittert, solange sie friert."""
    x, y = SPITZEN[k]
    warm = f >= ERSTER + TAKT * k + 14 if k < 7 else f >= DA
    if not warm:
        x += (f // 2 + k) % 2
    else:
        y += 0.7 * math.sin(f * 0.12 + k)
    x0, y0 = (27, 12) if x < 32 else (36, 12)
    xs, ys = x, 15                                      # am Boden entlang und dann hinauf
    return [((1 - p) ** 2 * x0 + 2 * p * (1 - p) * xs + p * p * x, (1 - p) ** 2 * y0 + 2 * p * (1 - p) * ys + p * p * y) for p in (q / 14 for q in range(15))]


def handschuh(b, x, y, farbe, links):
    mal(b, x + 0.5, y + 2, HAND, {"m": farbe, "w": (255, 255, 255) if farbe[2] < 240 else (120, 170, 255)}, links)


def extra(bild, f, leer):
    friert = f < DA
    zappelt = (f // 2) % 2 if friert and f < ERSTER + 60 else 0
    for k in (6, 4, 2, 0, 7, 5, 3, 1):
        c = ARM if k % 4 in (0, 1) else ARM_D
        for x, y in armbahn(k, f):
            bild.rechteck(round(x), min(12, round(y)), 2, 2, c)
    z = list(KRAKE)
    if zu(f, 52, 20) or f > DA + 20 and (f // 12) % 2:
        z[3], z[4] = ".lllllllllll.", ".llkklllkkll."
    if friert and f < ERSTER + 90:                      # klappernder Mund
        z[6] = ".llpkwkwkpll." if (f // 3) % 2 else ".llpwkwkwpll."
    elif not friert:
        z[5], z[6] = ".lllkllklll.", ".llplkklpll."
        z[5], z[6] = ".lllklllklll.", ".llplkkklpll."
    mal(bild, 32 + 0.5 + zappelt, 13, z, LF)
    # die fertigen Handschuhe und der, der gerade fliegt
    for k in range(7):
        t = ERSTER + TAKT * k
        x, y = armbahn(k, f)[-1]
        links = SPITZEN[k][0] < 32
        if f >= t + 14:
            handschuh(bild, x + 0.5, y, FARBEN[k], links)
        elif f >= t + 4:
            p = (f - t - 4) / 10
            handschuh(bild, 32 + (x - 32) * p, 3 + (y - 3) * p - 8 * p * (1 - p), FARBEN[k], links)
    # die Maus strickt
    if f < RUTSCHT:
        maus(bild, 32 + zappelt, 5, f)
        k = min(7, max(0, (f - ERSTER) // TAKT + (1 if (f - ERSTER) % TAKT > 4 else 0)))
        if f < LEER - 6 and k < 7:
            s = (f // 3) % 2                            # die Nadeln klappern
            bild.linie(35, 3 + s, 38, 1 + s, (255, 255, 255))
            bild.linie(35, 2 - s, 38, 4 - s, (255, 255, 255))
            bild.rechteck(36, 4, 2, 2, FARBEN[k])
        elif f >= LEER - 2:
            frage(bild, 37, 0)
    else:
        bahn = armbahn(7, f)
        if f < DA:
            p = weich(f, RUTSCHT, DA)
            if p < 0.3:
                mx, my = 32 + 6 * p / 0.3, 5 + 5 * p / 0.3
            else:
                mx, my = bahn[min(14, int((p - 0.3) / 0.7 * 14))]
            maus(bild, mx, my, f)
        else:
            x, y = bahn[-1]
            maus(bild, x + 0.5, round(y) + 3, f, links=True, zu_=True)
            bild.setze(round(x), round(y) + 1, (104, 108, 150))
            herzen(bild, f, DA + 6, ((58, 3), (31, 2)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 180)
