"""Tief im dunklen Meer schwimmen die kleinen Fische einem schönen Licht nach, da taucht dahinter ein riesiges Maul voller Zähne auf, und alle fliehen. Doch der große Fisch wollte nur Weihnachten feiern und hängt sein Licht oben auf die Koralle, die wie ein Christbaum aufleuchtet."""
import math

from basis import mischen
from szene import eff, szene
from _buehne import scheibe, weich
from _figurinen import bogen
from _form import mal, strich

NAME = "laternenfisch"
TITEL = "Der Laternenfisch"
MODELL = "Opus 5.6"

MEER, GRUND, GRUND_H = (8, 18, 66), (44, 50, 108), (74, 82, 150)
LICHT, SCHEIN = (255, 240, 130), (120, 120, 90)
GROSS = ["......ttttt.....", "....ttttttttt...", "...tttwwttttt...", "..ttttwkttttt..t", ".tttttttttttt.tt", "zmzmzmzttttttttt", "mmmmmmmmttffttt.", "mmmmmmmmtttfftt.", "zmzmzmztttttt.tt", ".tttttttttt....t", "...ttttttt......"]
LIEB = ["......ttttt.....", "....ttttttttt...", "...tttwwttttt...", "..ttttwkttttt..t", ".tttttttttttt.tt", "ttttttttttttttt.", "ztzttttrttffttt.", "mmmmmmmtttttfftt", ".ttttttttttttt.t", "..tttttttttt....", "...ttttttt......"]
GF = {"t": (40, 140, 150), "w": (255, 255, 255), "k": (10, 10, 30), "m": (150, 24, 60), "z": (255, 255, 240), "f": (90, 200, 200), "r": (90, 150, 160)}
FISCH = ["f.fff.", "fffffk", "f.fff."]
FARBEN = ((255, 140, 40), (255, 90, 150), (90, 220, 255), (190, 240, 90))
KX = 57                                                 # die Koralle
AESTE = ((-4, 9), (4, 9), (-3, 6), (3, 6), (-2, 3), (2, 3))
DA, FLIEHT, WEG, DREHT, HIN, HAENGT, AN, KOMMEN, ENDE = 84, 100, 122, 136, 142, 166, 182, 192, 250


def koralle(b, farbe):
    b.rechteck(KX, 4, 1, 10, farbe)
    for dx, y in AESTE:
        s = 1 if dx > 0 else -1
        for k in range(1, abs(dx) + 1):
            b.setze(KX + s * k, y + 2, farbe)
        b.rechteck(KX + dx, y, 1, 2, farbe)
    b.rechteck(KX - 1, 13, 3, 1, farbe)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, MEER)
        b.rechteck(0, 14, 64, 1, GRUND_H)
        b.rechteck(0, 15, 64, 1, GRUND)
        koralle(b, (84, 40, 96))
        for x, y, r in ((3, 14, 3.4), (8, 14, 2.2)):    # der Stein, hinter dem sie sich verstecken
            scheibe(b, x, y, r, GRUND)
        b.rechteck(0, 14, 64, 1, GRUND_H)
        b.rechteck(0, 15, 64, 1, GRUND)
    if f >= AN:
        p = round(min(1, (f - AN) / 14) * 4) / 4
        koralle(bild, mischen((84, 40, 96), (240, 80, 130), p))
        for n, (dx, y) in enumerate(reversed(AESTE)):
            if f > AN + 5 + 5 * n:
                c = ((255, 225, 90), (90, 230, 255), (120, 255, 130))[n % 3]
                bild.rechteck(KX + dx, y - 1 + (1 if (f // 12 + n) % 4 == 0 else 0), 1, 2, c)


def leuchte(bild, f, x, y, gross=False):
    x, y = round(x), round(y)
    if gross:
        for dx, dy in ((0, -1), (-1, 0), (2, 0), (0, 2), (1, -1), (-1, 1), (2, 1), (1, 2)):
            bild.setze(x + dx, y + dy, SCHEIN)
    bild.rechteck(x, y, 2, 2, LICHT)


def fisch(bild, x, y, farbe, links, f, n):
    z = list(FISCH)
    if (f // 5 + n) % 2:
        z[0], z[2] = "..fff.", "..fff."
        z[1] = "ffffff"[:5] + "k"
    mal(bild, x, y, z, {"f": farbe, "k": (10, 10, 40)}, links)


def extra(bild, f, leer):
    wiegt = math.sin(f * 0.16)
    lx, ly = 16 + 13 * weich(f, 4, 64), 6 + 1.2 * wiegt
    if f < DREHT:                                       # erst nur das Licht, dann der Schreck
        q = round(weich(f, DA - 6, DA + 8) * 6) / 6
        cx, unten = lx + 11, ly + 8
        if q > 0:
            farben = {k: mischen(MEER, v, q) for k, v in GF.items()}
            z = GROSS if f < WEG else [r.replace("z", "m") if n == 8 else r for n, r in enumerate(LIEB)]
            mal(bild, cx, unten, z, farben)
            strich(bild, [(cx - 1, unten - 11), (cx - 4, unten - 12), (lx + 2, unten - 12), (lx + 1, ly)], farben["f"])
        leuchte(bild, f, lx, ly + 0.4, True)
        if WEG <= f:                                    # eine Träne
            bild.rechteck(round(cx) - 3, round(unten) - 7 + (f // 4) % 3, 1, 2, (150, 210, 255))
    else:                                               # er dreht sich um und schwimmt zur Koralle
        cx = 40 + 2 * weich(f, HIN, HAENGT) - 6 * weich(f, KOMMEN, KOMMEN + 20)
        unten = 14 + 0.6 * wiegt
        mal(bild, cx, unten - 1, LIEB, GF, True)
        oben = round(unten) - 12
        if f < HAENGT:
            strich(bild, [(cx, oben), (cx + 3, oben - 1), (cx + 11, oben - 1), (cx + 11, oben + 1)], GF["f"])
            leuchte(bild, f, cx + 11, oben + 2, True)
        else:                                           # hier, bitte
            strich(bild, [(cx, oben), (cx + 3, oben - 1), (cx + 9, oben - 1)], GF["f"])
            x, y = bogen((f - HAENGT) / (AN - HAENGT), 53, 4, KX, 2, 1)
            leuchte(bild, f, x, y, True)
    for n, c in enumerate(FARBEN):                      # die kleinen Fische
        sx, sy = -8 - 7 * n, 5 + (n * 3) % 8
        if f < FLIEHT:
            p = weich(f, 4 + 3 * n, 74)
            fisch(bild, sx + (29 - 1 * n - (n % 2) * 2) * p, sy + 0.8 * math.sin(f * 0.2 + n), c, False, f, n)
        elif f < KOMMEN - 6:
            x0 = sx + 29 - 1 * n - (n % 2) * 2
            p = weich(f, FLIEHT + n, FLIEHT + 12 + n)
            guckt = weich(f, 146 + 4 * n, 158 + 4 * n)
            ziel = -8 + 8 * guckt * (1 if n % 2 else 1.4)
            if p < 1:
                fisch(bild, x0 + (-8 - x0) * p, sy, c, True, f, n)
            elif guckt > 0 and n < 3:
                fisch(bild, ziel, 3 + 4 * n, c, False, f, n)
        else:                                           # sie kommen zurück und tanzen
            w = f * 0.09 + n * math.pi / 2
            p = weich(f, KOMMEN - 6 + 3 * n, KOMMEN + 26 + 3 * n)
            x, y = 14 + 9 * math.cos(w), 7 + 4 * math.sin(w)
            x0, y0 = ((0 if n % 2 else 3), 3 + 4 * n) if n < 3 else (-6, 7)
            fisch(bild, x0 + (x - x0) * p, y0 + (y - y0) * p, c, p >= 1 and math.sin(w) > 0, f, n)


bilder = szene("kammer", [], [eff("ausruf", DA + 6, 14, 16, 0), eff("herz", KOMMEN + 16, 26, 28, 3)], ende=ENDE, hinten=hinten, extra=extra)
