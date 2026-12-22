"""Die Maus sitzt am Heiligen Abend allein auf ihrer kleinen Insel und hängt Seesterne an die Palme, der Himmel bleibt leer. Da springt ein Delfin in hohen Bögen durch die Wellen und zieht den Weihnachtsmann in seinem Schlitten übers Meer zu ihr."""
import math

from szene import szene
from _beiwerk import herz
from _buehne import huepft
from _figurinen import bogen, paket
from _form import mal, strich
from _gestalten import maus
from _raffen import gerafft
from _stell import stell

NAME = "delfinschlitten"
TITEL = "Der Delfinschlitten"
MODELL = "Opus 5.6"

NACHT, MEER, MEER_H, TIEF = (16, 20, 84), (24, 96, 200), (120, 200, 255), (14, 60, 150)
SAND, SAND_D, STAMM, STAMM_D, BLATT, BLATT_H = (235, 200, 120), (190, 148, 84), (190, 120, 66), (130, 78, 44), (30, 160, 80), (90, 215, 110)
DEL, DEL_D, DEL_W = (110, 165, 240), (70, 118, 205), (245, 250, 255)
KOPF = ["...dddd....", "..dddddd...", ".dddddkdd..", ".dddddddddd", ".dwwwwwwww.", ".dwwwww...."]
DF = {"d": DEL, "w": DEL_W, "k": (16, 20, 60)}
PX = 55                                                 # Palme
STERNE = ((-6, 3, (255, 110, 70)), (6, 3, (255, 130, 200)), (0, 5, (255, 200, 60)))
HAENGT = (16, 36, 56)                                   # drei Seesterne kommen an die Palme
WARTET, KOMMT, DA, WIRFT, FREUT, ENDE = 78, 104, 184, 196, 214, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 11, NACHT)
        b.rechteck(0, 11, 64, 5, MEER)
        b.rechteck(0, 14, 64, 2, TIEF)
        for x, y in ((20, 3),):
            b.setze(x, y, (160, 165, 220))
        # Insel und Palme
        for k, halb in enumerate((9, 12, 14, 15)):
            b.rechteck(53 - halb, 11 + k, 2 * halb, 1, SAND if k < 2 else SAND_D)
        for k in range(9):
            b.rechteck(PX + (k < 5), 2 + k, 2, 1, STAMM if k % 4 else STAMM_D)
        for s in (-1, 1):
            for dx, y in ((1, 1), (2, 0), (3, 0), (4, 0), (5, 1), (6, 2)):
                b.rechteck(PX + (1 if s > 0 else 0) + s * dx, y, 1, 1, BLATT_H if dx % 2 else BLATT)
            for dx, y in ((2, 2), (3, 2), (4, 3)):
                b.setze(PX + (1 if s > 0 else 0) + s * dx, y, BLATT)
        b.rechteck(PX, 0, 2, 2, BLATT)
        for x in range(0, 38, 9):
            b.rechteck(x + 2, 12, 3, 1, MEER_H)


def seestern(bild, x, y, c, leuchtet=False):
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, -1), (0, 1)):
        bild.setze(x + dx, y + dy, c if not leuchtet or dx or dy else (255, 255, 220))


def bahn(q, f):
    """Höhe der Sprungbahn beim Leibpunkt q (0 = Schwanz, 15 = Schnabel): der Leib krümmt sich mit dem Bogen."""
    return 12.5 - 7.8 * math.sin(2 * math.pi * ((f - KOMMT) / 32 + (q - 8) / 62))


def delfin(bild, x, f):
    """Großer Delfin, Mitte bei x; nur was über dem Wasser ist, sieht man."""
    dick = (1, 2, 2, 3, 4, 4, 4, 4, 4, 4, 4, 4, 3, 1, 1, 1)
    def punkt(q, dy, c):
        y = bahn(q, f) + dy
        if y < 11.5:
            bild.setze(x - 8 + q, y, c)
    for q in range(16):
        d = dick[q]
        for j in range(d):
            unten = 0.8 if q >= 13 else 0
            punkt(q, j - d / 2 + 0.5 + unten, DEL_W if j == d - 1 and 4 <= q <= 12 else DEL)
    for dy in (-2, -1, 1, 2):                           # Schwanzflosse
        punkt(-1, dy, DEL)
    for q, dy in ((6, -3), (7, -3), (8, -2.6), (6, -4)):
        punkt(q, dy, DEL_D)                             # Rückenflosse
    for q, dy in ((9, 2), (8, 3)):
        punkt(q, dy, DEL_D)
    punkt(11, -0.6, (16, 20, 60))
    for q in (0, 13):                                   # Spritzer, wo er die Oberfläche durchstößt
        if 9.5 < bahn(q, f) < 14:
            for dx, dy in ((-2, 10), (0, 8), (2, 9), (3, 10)):
                bild.setze(x - 8 + q + dx, dy + (f // 2) % 2, MEER_H)


def extra(bild, f, leer):
    leuchtet = f >= FREUT
    # die Seesterne: erst an der Palme, wenn die Maus sie hochgeworfen hat
    for n, (dx, y, c) in enumerate(STERNE):
        t = HAENGT[n]
        if f >= t + 10:
            seestern(bild, PX + dx + (1 if dx > 0 else 0), y + 1, c, leuchtet and (f // 8 + n) % 2)
        elif f >= t:
            x, yy = bogen((f - t) / 10, 46, 8, PX + dx, y + 1, 1)
            seestern(bild, x, yy, c)
        elif t - 12 <= f:
            seestern(bild, 46, 7, c)
    if f >= FREUT:
        for k in range(3):
            if (f // 5 + k) % 3 == 0:
                bild.setze(PX + (-9, 9, 1)[k], (1, 2, 6)[k], (255, 250, 190))
    # Schlitten und Delfine
    if f >= KOMMT:
        x = -34 + 43 * min(1, (f - KOMMT) / (DA - KOMMT))
        schaukelt = round(0.8 * math.sin(f * 0.2))
        dx = x + 21
        if f < DA:
            sx, sy = dx - 1, min(11, bahn(7, f))
            strich(bild, [(x + 6, 9 + schaukelt), ((x + 6 + sx) / 2, (9 + sy) / 2 + 1), (sx, sy)], (255, 215, 90))
            delfin(bild, dx, f)
        else:                                           # angekommen, er schaut heraus und nickt
            nickt = (f // 8) % 2
            strich(bild, [(x + 6, 9 + schaukelt), (dx - 4, 10)], (255, 215, 90))
            mal(bild, dx, 11 + nickt, KOPF, DF)
            bild.rechteck(round(dx) - 6, 12, 12, 1, MEER_H)
        stell(bild, "weihnachtsschlitten", x, 12 + schaukelt)
        bild.rechteck(max(0, round(x) - 8), 12 + max(0, schaukelt), 16, 1, MEER_H)
    # das Päckchen fliegt zur Insel
    if WIRFT <= f < WIRFT + 16:
        x, y = bogen((f - WIRFT) / 16, 14, 6, 43, 10, 3)
        paket(bild, x, y, 5, 4, (255, 70, 110), (255, 235, 120))
    elif f >= WIRFT + 16:
        paket(bild, 43, 10, 5, 4, (255, 70, 110), (255, 235, 120))
    # die Maus
    mx, y, links = 50, 10, True
    if f < WARTET:
        links = any(t - 12 <= f < t for t in HAENGT) or f < 4
        y -= any(t - 1 <= f < t + 5 for t in HAENGT) * 2
    elif f >= KOMMT + 24:
        y -= huepft(f, 2, 9)
    maus(bild, mx, y, f, links=links, schal=(255, 80, 110), zu_=f >= FREUT and (f // 9) % 2 == 1)
    if WARTET + 4 <= f < KOMMT:                         # sie schaut traurig in den leeren Himmel
        u = (f - WARTET) % 14
        bild.setze(46, 7 + u // 4, (150, 220, 255))
    if f >= FREUT:
        herz(bild, 43, 3 - min(2, (f - FREUT) // 8))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 226)
