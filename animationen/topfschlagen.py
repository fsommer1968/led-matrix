"""Mit verbundenen Augen sucht der Kater mit dem Kochlöffel den Topf, er klopft auf ein Kissen, dann auf den runden Bauch des Bären, der kichert, und dann macht es endlich klong. Er hebt den Topf hoch, und darunter platzt das schönste Feuerwerk hervor."""
import math

from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import huepft, weich
from _form import mal
from _raffen import gerafft
from _requisiten import KATER, KATERF
from _stell import zimmer, zu
from _strahlen import strahlen

NAME = "topfschlagen"
TITEL = "Topfschlagen"
MODELL = "Opus 5.6"

WAND = (30, 38, 100)
LEIB = [".oooooo.", "oooooooo", "oooooooo", ".oo..oo."]
OF = {"o": (255, 140, 40), "r": (240, 40, 70)}
BAER = [".bb...bb.", "bbbbbbbbb", ".bkbbbkb.", ".bbnnnbb.", ".bbnknbb.", ".bbbbbbb.", "bbooooobb", "bbooooobb", "bbooooobb", ".bbooobb.", "bbb...bbb"]
BF = {"b": (190, 114, 54), "n": (245, 208, 155), "k": (24, 14, 34), "o": (240, 190, 130)}
STAHL, STAHL_H, STAHL_D = (150, 170, 214), (224, 234, 255), (96, 112, 166)
LOEFFEL = (236, 176, 104)
KISSEN, BAUCH, TOPF = 16, 31, 57                        # wo Kissen, Bär und Topf sind
SUCHT1, KLOPF1, SUCHT2, KLOPF2, SUCHT3, KLOPF3, TUCH, HEBT, FEUER, ENDE = 10, 34, 60, 78, 108, 128, 146, 160, 170, 254
BUNT = (((255, 250, 200), (255, 80, 110)), ((220, 250, 255), (90, 160, 255)), ((240, 255, 190), (90, 230, 130)), ((255, 230, 255), (220, 110, 255)), ((255, 250, 200), (255, 180, 40)))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    if f >= FEUER:                                      # was da alles aus dem Topf kommt
        for n, (t, x, y, r) in enumerate(((8, 55, 4, 4), (18, 20, 5, 5), (28, 7, 5, 5), (40, 55, 4, 4), (48, 19, 5, 5), (56, 7, 5, 5))):
            u = f - FEUER - t + 8
            if 0 <= u < 8:
                p = u / 8
                bild.rechteck(round(TOPF + (x - TOPF) * p), round(12 + (y - 12) * p), 1, 2, BUNT[n % 5][1])
            strahlen(bild, f, FEUER + t, x, y, BUNT[n % 5], r, WAND, 30)


def topf(b, x, y):
    """Umgedrehter Kochtopf mit Henkeln, 11 breit und 6 hoch."""
    x, y = round(x), round(y)
    b.rechteck(x - 4, y - 5, 9, 1, STAHL_H)
    b.rechteck(x - 4, y - 4, 9, 5, STAHL)
    b.rechteck(x + 3, y - 4, 2, 5, STAHL_D)
    b.rechteck(x - 5, y, 11, 1, STAHL_H)
    for s in (-6, 5):
        b.rechteck(x + s, y - 3, 2, 1, STAHL_D)


def kater(b, x, y, f, binde, schlag, froh=False):
    """Kater von der Seite mit Kochlöffel; schlag = 0 (oben) bis 1 (unten), None = ohne Löffel."""
    x, y = round(x), round(y)
    z = list(LEIB)
    if (f // 5) % 2:
        z[3] = "oo....oo"
    mal(b, x - 3, y, z, OF)
    for k in range(4):
        b.setze(x - 8 - (1 if k > 1 and (f // 6) % 2 else 0), y - 2 - k, OF["o"])
    if schlag is not None:
        a = -1.9 + 2.1 * schlag
        x0, y0 = x + 5, y - 3
        b.linie(x0, y0, round(x0 + 4 * math.cos(a)), round(y0 + 4 * math.sin(a)), LOEFFEL)
        b.rechteck(round(x0 + 5 * math.cos(a)) - 1, round(y0 + 5 * math.sin(a)) - 1, 2, 2, LOEFFEL)
        b.rechteck(x + 3, y - 3, 2, 2, OF["o"])
    k = list(KATER)
    if binde:
        k[2] = "rrrrrrr"
        k[3] = "rrrrrrr"
    elif zu(f, 40, 5) or froh and (f // 9) % 2:
        k[3] = "ooooooo"
    mal(b, x + 1.5, y - 3, k, {**KATERF, "r": OF["r"]})
    if binde:                                           # Zipfel hinten
        b.rechteck(x - 4, y - 8 + (f // 5) % 2, 2, 1, OF["r"])


def extra(bild, f, leer):
    haut = [t for t in (KLOPF1, KLOPF1 + 9, KLOPF2, KLOPF2 + 9, KLOPF3, KLOPF3 + 7) if 0 <= f - t < 5]
    # das Kissen
    platt = 1 if KLOPF1 <= f < KLOPF1 + 14 and (f - KLOPF1) % 9 < 4 else 0
    bild.rechteck(KISSEN - 4, 10 + platt, 10, 4 - platt, (240, 110, 170))
    bild.rechteck(KISSEN - 5, 11 + platt, 12, 2 - platt, (240, 110, 170))
    bild.rechteck(KISSEN - 3, 10 + platt, 8, 1, (255, 170, 205))
    # der Bär
    lacht = KLOPF2 <= f < SUCHT3 + 14 or f >= FEUER + 8
    z = list(BAER)
    if lacht:
        z[2], z[5] = ".bbbbbbb.", ".bbkkkbb."
    elif zu(f, 50, 20) or f < KLOPF1 and (f // 20) % 2:
        z[2] = ".bbbbbbb."
    wackelt = (f // 3) % 2 if KLOPF2 <= f < KLOPF2 + 26 else 0
    mal(bild, BAUCH + 0.5 + wackelt, 13 - (huepft(f, 1, 9) if f >= FEUER + 8 else 0), z, BF)
    # der Topf
    if f < HEBT:
        zittert = (f // 2) % 2 if KLOPF3 <= f < KLOPF3 + 16 else 0
        topf(bild, TOPF + zittert, 13)
        if KLOPF3 <= f < KLOPF3 + 16:                   # klong!
            for s in (-1, 1):
                for k in (0, 1):
                    if (f // 3 + k) % 2:
                        bild.rechteck(TOPF + s * (6 + 2 * k) - (1 if s < 0 else 0), 5 - k, 2, 1, (255, 240, 130))
            bild.rechteck(TOPF, 4 - (f // 3) % 2, 1, 2, (255, 240, 130))
    else:
        p = weich(f, HEBT, FEUER)
        ty = 13 - 7 * p if f < FEUER + 6 else 13 - 7 * (1 - weich(f, FEUER + 6, FEUER + 14))
        topf(bild, TOPF, ty)
        if f < FEUER + 12:                              # der Kater stemmt ihn hoch
            bild.linie(49, 9, TOPF - 5, round(ty) - 1, OF["o"])
            bild.linie(49, 10, TOPF - 5, round(ty), OF["o"])
        if f < FEUER + 8:
            bild.rechteck(TOPF - 3, 12, 7, 2, (255, 245, 170) if (f // 2) % 2 else (255, 200, 60))
    # der Kater tastet sich voran
    if f < SUCHT2:
        x = -8 + 17 * weich(f, SUCHT1 - 6, KLOPF1 - 6)
    elif f < SUCHT3:
        x = 9 + 9 * weich(f, SUCHT2, KLOPF2 - 6)
    else:
        x = 18 + 27 * weich(f, SUCHT3, KLOPF3 - 6)
    geht = SUCHT1 < f < KLOPF1 - 8 or SUCHT2 < f < KLOPF2 - 8 or SUCHT3 < f < KLOPF3 - 8
    schlag = 0.15 + 0.15 * math.sin(f * 0.4)
    if haut:
        schlag = 1
    elif any(-5 <= f - t < 0 for t in (KLOPF1, KLOPF1 + 9, KLOPF2, KLOPF2 + 9, KLOPF3, KLOPF3 + 7)):
        schlag = 0
    binde = f < TUCH
    y = 13 - ((f // 4) % 2 if geht else 0)
    if f >= FEUER + 8:
        y = 13 - huepft(f, 2, 9)
    kater(bild, x, y, f if geht or f >= FEUER else 0, binde, schlag if f < HEBT - 4 else None, froh=f >= FEUER + 10)
    if TUCH <= f < TUCH + 12:                           # das Tuch fällt
        bild.rechteck(round(x) - 1, 7 + (f - TUCH) // 2, 6, 1, OF["r"])
    if KLOPF1 + 12 <= f < SUCHT2:
        frage(bild, 18, 1)
    if KLOPF2 + 8 <= f < SUCHT3:
        for k in range(2):
            if (f // 4 + k) % 2:
                bild.rechteck(BAUCH + 7 + 3 * k, 2 + 2 * k, 2, 1, (255, 240, 150))
    if TUCH + 4 <= f < HEBT + 4:
        ausruf(bild, 46, 0)
    if f >= FEUER + 60:
        herz(bild, 40, 0 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 224)
