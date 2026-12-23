"""Wo sich Fuchs und Hase gute Nacht sagen, stehen zwei kleine Häuser im Schnee, der Fuchs winkt aus seinem Fenster und macht das Licht aus, da winkt drüben der Hase, dann wieder der Fuchs und noch einmal der Hase, keiner will der Letzte sein. Bis beide mit Kissen und Decke herauskommen, sich in der Mitte aneinanderkuscheln und zusammen einschlafen."""
from szene import szene
from _buehne import draussen, scheibe, weich
from _figurinen import hase
from _form import mal
from _manege import FUCHS, FUCHSF, herzen, tier
from _raffen import gerafft
from _stell import zu
from _zutaten import zett

NAME = "gute_nacht"
TITEL = "Wo sich Fuchs und Hase gute Nacht sagen"
MODELL = "Opus 5.6"

HIMMEL = (16, 22, 92)
WAND_F, WAND_H, SCHNEE, RAHMEN = (134, 86, 206), (70, 150, 214), (240, 246, 255), (255, 244, 220)
LICHT, FINSTER = (255, 214, 96), (22, 26, 70)
KOPF_F = ["f.....f", "ff...ff", "fffffff", "fkfffkf", "wwfffww", ".wwkww."]
KOPF_H = [".w...w.", ".p...p.", ".wwwww.", "wkwwwkw", "wwwpwww", ".wwwww."]
HF = {"w": (250, 250, 255), "p": (255, 140, 180), "k": (20, 15, 40)}
FF = {**FUCHSF, "k": (24, 14, 30)}
FX, HX = 10, 53                                         # Mitte der beiden Fenster
# wann das Licht an ist
AN_F = ((0, 34), (62, 82), (106, 118), (132, 140), (150, 164))
AN_H = ((0, 56), (84, 104), (119, 131), (141, 149), (150, 164))
RAUS, TREFFEN, LIEGT, ENDE = 168, 194, 204, 254


def an(f, zeiten):
    for a, b in zeiten:
        if a <= f < b:
            return a, b
    return None


def haus(b, x, wand, licht, links):
    b.rechteck(x - 9, 3, 19, 11, wand)
    for k in range(3):
        b.rechteck(x - 10 + 2 * (2 - k), k, 21 - 4 * (2 - k), 1, SCHNEE)
    b.rechteck(x - 5, 3, 11, 9, RAHMEN)
    b.rechteck(x - 4, 4, 9, 7, LICHT if licht else FINSTER)


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for b, a, h in ((bild, an(f, AN_F), an(f, AN_H)), (leer, True, True)):
        scheibe(b, 32, 2, 2.3, (255, 250, 200))
        for x, y in ((24, 5), (40, 1), (37, 7), (27, 1)):
            b.setze(x, y, (170, 180, 240))
        haus(b, FX, WAND_F, a, True)
        haus(b, HX, WAND_H, h, False)


def kopf(b, x, y, z0, farben, zu_, muetze):
    z = list(z0)
    if zu_:
        z[3] = z[3].replace("k", "f" if "f" in farben and z0 is KOPF_F else "p")
    mal(b, x + 0.5, y, z, farben)
    # Schlafmütze
    b.rechteck(round(x) - 1, round(y) - 5, 3, 1, muetze)
    b.rechteck(round(x) - 1, round(y) - 6, 2, 1, muetze)
    b.setze(x + 2, y - 5, (255, 255, 255))


def extra(bild, f, leer):
    winkt = (f // 4) % 2
    for x, zeiten, z, farben, muetze, s in ((FX, AN_F, KOPF_F, FF, (90, 110, 250), 1), (HX, AN_H, KOPF_H, HF, (240, 60, 110), -1)):
        t = an(f, zeiten)
        if t and f < 164:
            a, b = t
            kopf(bild, x - s, 10, z, farben, zu(f, 40, 12) or b - f < 5, muetze)
            allein = (x == FX and (6 <= f < 32 or f >= 60)) or (x == HX and f >= 34)
            if allein and b - f > 4 and f < 150:        # er winkt
                bild.rechteck(x + 4 * s, 6 - winkt, 1, 3, farben["f" if x == FX else "w"])
                bild.setze(x + 4 * s, 5 - winkt, farben["w"])
        elif f < 150 and (f // 3) % 14:                 # Augen im Dunkeln
            bild.setze(x - 2, 7, (255, 255, 255))
            bild.setze(x + 1, 7, (255, 255, 255))
    if 150 <= f < 164:                                  # beide lachen
        herzen(bild, f, 150, ((31, 9),))
    # sie kommen heraus
    if RAUS <= f < LIEGT:
        p = weich(f, RAUS, TREFFEN)
        fx, hx = FX + 13 * p, HX - 14 * p
        geht = f < TREFFEN
        tier(bild, fx, 13, f, FUCHS, FUCHSF, geht=geht, haut="f")
        hase(bild, hx, 13, f, links=True, geht=geht)
        for x, c in ((fx - 1, (120, 140, 255)), (hx + 0.5, (255, 120, 170))):  # Kissen auf dem Rücken
            y = 6 if x < 31 else 4
            bild.rechteck(round(x) - 3, y, 6, 2, c)
            bild.rechteck(round(x) - 3, y, 6, 1, (255, 255, 255))
    elif f >= LIEGT:                                    # zusammen unter einer Decke
        atmet = (f // 16) % 2
        bild.rechteck(22, 11, 20, 2, (255, 255, 255))   # Kissen
        kopf(bild, 28, 10, KOPF_F, FF, True, (90, 110, 250))
        kopf(bild, 36, 10, KOPF_H, HF, True, (240, 60, 110))
        d = round(4 * weich(f, LIEGT, LIEGT + 8))
        for x in range(21, 43):
            for y in range(14 - d - (atmet if 24 < x < 40 and d == 4 else 0), 14):
                bild.setze(x, y, (250, 90, 120) if (x // 3 + y // 2) % 2 else (255, 200, 90))
        if f >= LIEGT + 10:
            zett(bild, f % 28, 39, 5, (170, 190, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
