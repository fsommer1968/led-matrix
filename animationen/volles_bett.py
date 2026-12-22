"""Todmüde kommt der Weihnachtsmann nach Hause, doch in seinem Bett liegen schon Kater, Hase, Bär und Maus, er quetscht sich dazu, und auf der anderen Seite plumpst einer nach dem anderen hinaus. Nun hat er Platz, doch allein kann er nicht schlafen, und alle kriechen wieder zu ihm."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import weich
from _form import mal
from _raffen import gerafft
from _requisiten import KATER, KATERF, SANTA, santa
from _stell import zimmer, zu
from _zutaten import zett

NAME = "volles_bett"
TITEL = "Kein Platz im Bett"
MODELL = "Opus 5.6"

WAND = (30, 44, 110)
HOLZ, HOLZ_D, DECKE, DECKE_H, KISSEN = (206, 134, 74), (24, 84, 96), (250, 190, 60), (255, 240, 200), (92, 122, 214)
KOPF = {
    "maus": (["aa...aa", "aabbbaa", ".bbbbb.", ".bkbkb.", ".bbabb.", "..bbb.."], {"a": (255, 130, 165), "b": (190, 194, 222), "k": (20, 14, 40)}),
    "hase": ([".w..w.", ".p..p.", ".wwww.", "wwwwww", "wkwwkw", ".wppw.", "..ww.."], {"w": (246, 246, 255), "p": (255, 150, 180), "k": (20, 14, 40)}),
    "baer": (["bb.....bb", "bbbbbbbbb", ".bbbbbbb.", ".bbkbkbb.", ".bbnnnbb.", ".bbnknbb.", "..bbbbb.."], {"b": (196, 118, 56), "n": (245, 208, 155), "k": (24, 14, 34)}),
    "kater": (KATER, KATERF),
    "wm": (["....ww..", "..rrrr..", ".rrrrrr.", ".wwwwww.", ".hkhhkh.", ".hhnnhh.", ".wwwwww.", ".wwwwww."], {"w": (255, 255, 255), "r": (230, 35, 50), "h": (245, 200, 165), "k": (40, 28, 56), "n": (250, 140, 120)}),
}
ZU = {"maus": 3, "hase": 4, "baer": 3, "kater": 3, "wm": 4}
LINKS, RECHTS = 3, 47                                   # Bettkanten
PLATZ = {"kater": 9, "hase": 18, "baer": 27.5, "maus": 38}
REIHE = ("maus", "baer", "hase", "kater")               # so fallen sie hinaus
KOMMT, HUEPFT, DRIN, DEHNT, ALLEIN, RUFT, ENDE = 14, 40, 52, 58, 148, 172, 254
RAUS = {"maus": 62, "baer": 82, "hase": 102, "kater": 122}
ZURUECK = {"kater": 180, "hase": 188, "baer": 196, "maus": 206}
NEU = {"kater": 8, "hase": 34, "baer": 43, "maus": 26}  # hier liegen sie am Ende


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND)
    for b in (bild, leer):
        b.rechteck(LINKS - 2, 3, RECHTS - LINKS + 5, 8, HOLZ_D)     # Kopfteil
        b.rechteck(LINKS - 2, 3, RECHTS - LINKS + 5, 1, HOLZ)
        b.rechteck(LINKS, 7, RECHTS - LINKS + 1, 4, KISSEN)


KOERPER = {"maus": ("b", 5), "hase": ("w", 6), "baer": ("b", 9), "kater": ("o", 7)}


def kopf(bild, wer, x, y, zu_, drehung=0, ganz=False):
    z, farben = KOPF[wer]
    z = list(z)
    if zu_:
        n = ZU[wer]
        ersatz = {"maus": "b", "hase": "w", "baer": "b", "kater": "o", "wm": "h"}[wer]
        z[n] = z[n].replace("k", ersatz).replace("g", ersatz)
    if ganz:                                            # außerhalb des Bettes auch mit Bauch und Füßen
        c, b = KOERPER[wer]
        rand = (len(z[0]) - b) // 2
        z += ["." * rand + c * b] * 2 + ["." * rand + c * 2 + "." * (b - 4) + c * 2]
        z = [r.ljust(len(z[0]), ".") for r in z]
    if drehung % 2:                                     # kopfüber
        z = z[::-1]
    mal(bild, x + (0.5 if len(z[0]) % 2 else 0), y, z, farben)


def wm_ort(f):
    """Mitte des Weihnachtsmanns im Bett: er rutscht mit jedem Stoß weiter hinein."""
    x = 7
    for t, d in ((DEHNT, 0), (RAUS["maus"] - 6, 1), (RAUS["baer"] - 6, 5), (RAUS["hase"] - 6, 5), (RAUS["kater"] - 6, 7)):
        x += d * weich(f, t, t + 8)
    return x + (18 - 25) * weich(f, ALLEIN + 20, ALLEIN + 32)


def schub(f, wer):
    """Um so viel sind die anderen schon nach rechts gedrückt."""
    s = 9 * weich(f, HUEPFT + 6, DRIN + 4)
    for w in REIHE:
        if w == wer:
            return s + 4 * weich(f, RAUS[w] - 6, RAUS[w])
        s += 9 * weich(f, RAUS[w] - 6, RAUS[w] + 4)
    return s


def extra(bild, f, leer):
    for wer in REIHE[::-1]:
        t, z = RAUS[wer], ZURUECK[wer]
        if f < t:
            x = min(RECHTS - 3, PLATZ[wer] + schub(f, wer))
            kopf(bild, wer, x, 10, True)
        elif f >= z + 10:
            kopf(bild, wer, NEU[wer], 10, f >= z + 18)
    if f >= DRIN:
        wach = ALLEIN <= f < ZURUECK["maus"] + 14 and not zu(f, 30, 4)
        kopf(bild, "wm", wm_ort(f), 11, not wach)
    # die Decke mit einem Hügel für jeden
    huegel = []
    for wer, breit in (("kater", 3), ("hase", 3), ("baer", 5), ("maus", 3)):
        if f < RAUS[wer]:
            huegel.append((min(RECHTS - 3, PLATZ[wer] + schub(f, wer)), breit))
        elif f >= ZURUECK[wer] + 10:
            huegel.append((NEU[wer], breit))
    if f >= DRIN:
        huegel.append((wm_ort(f), 5))
    bild.rechteck(LINKS, 11, RECHTS - LINKS + 1, 3, DECKE)
    bild.rechteck(LINKS, 11, RECHTS - LINKS + 1, 1, DECKE_H)
    atmet = (f // 15) % 2
    for x, b in huegel:
        bild.rechteck(max(LINKS, round(x) - b), 11, min(2 * b + 1, RECHTS - round(x) + b + 1), 1, DECKE_H)
        if atmet:
            bild.rechteck(max(LINKS, round(x) - b + 1), 12, 2 * b - 1, 1, (255, 215, 120))
    for x in (LINKS - 2, RECHTS + 1):
        bild.rechteck(x, 8, 2, 6, HOLZ)
    # wer hinausfällt, macht einen Purzelbaum und tappt davon
    for wer in REIHE:
        u = f - RAUS[wer]
        if 0 <= u < 26:
            if u < 12:
                p = u / 12
                kopf(bild, wer, RECHTS - 3 + 13 * p, 10 + 3 * p - 4 * math.sin(math.pi * p), False, u // 4, ganz=True)
            else:
                kopf(bild, wer, RECHTS + 10 + max(0, u - 17) * 1.5, 13 - (u // 3) % 2, False, ganz=True)
        u = f - ZURUECK[wer]
        if 0 <= u < 10:                                 # und mit einem Satz wieder hinein
            p = u / 10
            kopf(bild, wer, 68 + (NEU[wer] - 68) * p, 13 - 3 * p - 4 * math.sin(math.pi * p), False, ganz=p < 0.8)
    # der Weihnachtsmann kommt gähnend herein
    if f < DRIN:
        if f < HUEPFT:
            x = -6 + 13 * weich(f, KOMMT - 10, HUEPFT - 8)
            santa(bild, x, 13, f, geht=f < HUEPFT - 8, froh=False)
        else:
            p = (f - HUEPFT) / (DRIN - HUEPFT)
            n = 12 - round(4 * p)
            santa(bild, 7, 13 - round(3 * math.sin(math.pi * p)) - (12 - n) + round(2 * p), f, blinzelt=False, zeilen=None if n == 12 else SANTA[:n])
    if f < KOMMT + 24 and f > 6:
        zett(bild, f, 26, 1)
        zett(bild, f + 20, 41, 1)
    if DRIN + 8 <= f < ALLEIN - 4 and not any(0 <= f - RAUS[w] < 6 for w in REIHE):
        zett(bild, f, round(wm_ort(f)) + 6, 1)
    if ALLEIN + 8 <= f < RUFT + 6:                      # er denkt an die anderen
        x = round(wm_ort(f)) + 8
        bild.setze(x - 2, 4, (255, 255, 255))
        for k in range(3):
            if f > ALLEIN + 10 + 3 * k:
                bild.rechteck(x + 1 + 5 * k, 0, 4, 3, (255, 255, 255))
                bild.rechteck(x + 2 + 5 * k, 1, 2, 1, ((255, 140, 40), (196, 118, 56), (150, 156, 200))[k])
    if f >= ZURUECK["maus"] + 14:
        herz(bild, 57, 4 - (f // 10) % 2)
        zett(bild, f, 50, 1)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 224)
