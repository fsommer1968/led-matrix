"""Unter dem Mistelzweig wartet die Maus auf einen Kuss, doch der kleine Bär merkt nichts, da winkt sie ihm mit einem Zaunpfahl, und er winkt nur freundlich zurück. Sie winkt mit zwei Pfählen und zuletzt mit dem halben Zaun, da schaut er endlich nach oben, wird rot, und unter dem Zweig gibt es den Kuss."""
import math

from szene import szene
from _beiwerk import ausruf, frage, herz
from _buehne import draussen, huepft, weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _sammelsurium import BAERCHEN, BCF
from _stell import zu

NAME = "zaunpfahl"
TITEL = "Der Wink mit dem Zaunpfahl"
MODELL = "Opus 5.6"

HIMMEL = (36, 44, 130)
PFAHL = [".w.", "www", "www", "www", "www", "www", "www"]
PF = {"w": (255, 240, 214)}
LATTE = (222, 190, 176)
# (hochheben, winken, zurückstellen, fertig, wie viele Pfähle)
WINKE = ((20, 29, 52, 61, 1), (66, 75, 98, 107, 2), (112, 121, 150, 159, 3))
SIEHT, GEHT, KUSS, ENDE = 138, 160, 180, 250
MX, BX = 27, 48


def zaunstueck(b, x, y, n, schief=0.0):
    """n Pfähle mit zwei Latten; linke Kante x, unterste Zeile y; schief = Ausschlag der Spitze in Spalten."""
    breit = 4 * n - 1
    for k in range(7):
        d = round(schief * (6 - k) / 6)
        if k in (2, 4):
            b.rechteck(round(x) + d, round(y) - 6 + k, breit, 1, LATTE)
        for p in range(n):
            for q, c in enumerate(PFAHL[k]):
                if c != ".":
                    b.setze(round(x) + 4 * p + q + d, round(y) - 6 + k, PF["w"])


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for x, y in ((4, 2), (14, 4)):
        bild.setze(x, y, (150, 160, 226))


def zweig(b, f):
    """Mistelzweig, hängt an einem roten Band vom oberen Rand."""
    b.rechteck(40, 0, 1, 1, (255, 60, 80))
    for dx, dy in ((-3, 2), (-2, 1), (-1, 1), (0, 1), (1, 1), (2, 1), (3, 2), (-2, 2), (2, 2), (0, 2)):
        b.setze(40 + dx, dy, (60, 210, 110))
    for dx, dy in ((-1, 2), (1, 2), (0, 3)):
        b.setze(40 + dx, dy, (255, 255, 255))


def baer(b, x, y, f, winkt=0, oben=False, rot=False, zu_=False, geht=False):
    z = list(BAERCHEN)
    if oben:
        z[1], z[2] = "bkbbbkb", "bbbbbbb"
    elif zu_ or zu(f, 50, 14):
        z[2] = "bobbbob"
    if geht and (f // 4) % 2:
        z[-1] = "..bbb.."
    fb = dict(BCF)
    mal(b, x + 0.5, y, z, fb)
    x, y = round(x), round(y)
    if rot:
        b.setze(x - 3, y - 3, (255, 90, 110))
        b.setze(x + 3, y - 3, (255, 90, 110))
    if winkt:
        h = (f // 4) % 2
        for s in ((-1, 1) if winkt > 1 else (1,)):
            b.setze(x + 4 * s, y - 2, BCF["b"])
            b.setze(x + (5 if h else 4) * s, y - 3, BCF["b"])
            b.setze(x + (6 if h else 4) * s, y - 4, BCF["o"])


def extra(bild, f, leer):
    zweig(bild, f)
    # der Zaun, aus dem immer das letzte Stück fehlt
    n_weg, u = 0, None
    for t0, t1, t2, t3, n in WINKE:
        if t0 <= f < t3:
            n_weg, u = n, (t0, t1, t2, t3)
    zaunstueck(bild, 0, 13, 6 - n_weg)
    mx = MX
    if f >= GEHT:
        mx = MX + 10 * weich(f, GEHT, KUSS)
    if u:
        t0, t1, t2, t3 = u
        x0 = 4 * (6 - n_weg)
        x1 = MX - 2 * n_weg + 1
        p = weich(f, t0, t1) - weich(f, t2, t3)
        schief = 3.4 * math.sin((f - t1) * 0.42) if t1 <= f < t2 else 0
        zaunstueck(bild, x0 + (x1 - x0) * p, 13 - 5 * p, n_weg, schief)
    kuss = f >= KUSS
    maus(bild, mx, 13 - (1 if kuss and f < KUSS + 14 else huepft(f, 1, 9) if kuss else 0), f, zu_=kuss and f < KUSS + 16)
    # der kleine Bär
    bx = BX - 4 * weich(f, GEHT, KUSS)
    winkt = 0
    if 36 <= f < 60:
        winkt = 1
    elif 82 <= f < 106:
        winkt = 2
    baer(bild, bx, 13 - (huepft(f, 1, 9) if f > KUSS + 16 else 0), f, winkt=winkt, oben=SIEHT <= f < GEHT + 2, rot=f >= SIEHT + 8, zu_=kuss and f < KUSS + 16, geht=GEHT + 2 <= f < KUSS)
    # Zeichen neben den Figuren
    if 6 <= f < 20:
        herz(bild, 27, 3 - (f // 7) % 2)
    if 122 <= f < SIEHT:
        frage(bild, 55, 2, (255, 230, 90))
    if SIEHT <= f < GEHT:
        ausruf(bild, 56, 2, (255, 230, 90))
    if f >= KUSS + 4:
        gross = f >= KUSS + 12
        herz(bild, 28, 2 - (f // 12) % 2 if gross else 3, gross=gross)
        herz(bild, 53, 2 - (f // 12 + 1) % 2 if gross else 3, gross=gross)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
