"""Links von der Wand feiern die Mäuse mit roten Hüten und rechts die mit blauen, und der kleine Bär will auf beiden Festen tanzen, er rennt durch die Tür hin und her und hin und her und kommt ganz außer Atem. Da lehnt er sich müde an die Wand, sie bricht zusammen, und nun ist es ein einziges großes Fest."""
import math

from szene import szene
from _beiwerk import tropfen
from _buehne import huepft, weich
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _sammelsurium import BAERCHEN, BCF
from _stell import mischen, zu
from _zutaten import puff

NAME = "zwei_feste"
TITEL = "Der Bär auf zwei Festen"
MODELL = "Opus 5.6"

ROT, BLAU, GELB = (255, 70, 90), (80, 180, 255), (255, 225, 90)
LINKS, RECHTS, BEIDE = (96, 36, 84), (30, 56, 128), (70, 48, 124)
WAND, FUGE, TUER = (240, 180, 130), (190, 120, 96), (110, 220, 130)
# Aufenthalte: (von, bis, links oder rechts)
WEGE = ((0, 22), (16, 22), (30, 42), (44, 42), (56, 22), (67, 22), (78, 42), (87, 42), (97, 22), (103, 22), (113, 42), (118, 42), (128, 22), (132, 22), (142, 42), (154, 42), (162, 37))
LEHNT, KRACHT, WEG, ENDE = 162, 182, 192, 256


def ort(f):
    for (t0, a), (t1, b) in zip(WEGE, WEGE[1:]):
        if f < t1:
            return a + (b - a) * weich(f, t0, t1), abs(a - b) > 6
    return WEGE[-1][1], False


def hinten(bild, f, leer):
    q = round(5 * weich(f, KRACHT + 2, KRACHT + 14)) / 5
    for b, p in ((bild, q), (leer, 0)):
        b.rechteck(0, 0, 32, 14, mischen(LINKS, BEIDE, p))
        b.rechteck(32, 0, 32, 14, mischen(RECHTS, BEIDE, p))
        b.rechteck(0, 14, 64, 1, (214, 150, 120))
        b.rechteck(0, 15, 64, 1, (140, 90, 110))


def wimpel(b, x0, x1, farben):
    """Wimpelkette am oberen Rand."""
    for n, x in enumerate(range(x0, x1 - 2, 4)):
        c = farben[n % len(farben)]
        b.rechteck(x, 0, 3, 1, c)
        b.setze(x + 1, 1, c)


def hut(b, x, y, farbe):
    """Partyhut, 5 breit und 3 hoch, unterste Zeile y."""
    x, y = round(x), round(y)
    b.rechteck(x - 1, y, 3, 1, farbe)
    b.rechteck(x - 1, y - 1, 3, 1, GELB)
    b.setze(x, y - 2, farbe)


def extra(bild, f, leer):
    eins = f >= WEG
    wimpel(bild, 1, 30, (ROT, GELB) if not eins else (ROT, BLAU, GELB))
    wimpel(bild, 36 if not eins else 33, 64, (BLAU, GELB) if not eins else (ROT, BLAU, GELB))
    bx, rennt = ort(f)
    # die Mäuse tanzen
    for k, (x, farbe) in enumerate(((5, ROT), (13, ROT), (51, BLAU), (59, BLAU))):
        if eins:
            x += (2, 5, -5, -2)[k] * weich(f, WEG + 6, WEG + 22)
        y = 13 - huepft(f, 1, 8) if f > 8 and not KRACHT <= f < WEG + 4 else 13
        links = (f // 16 + k) % 2 == 1
        maus(bild, x, y, f, links=links, versatz=5 * k, zu_=(f // 9 + k) % 5 == 0)
        hut(bild, x + (1 if links else 0), y - 5, farbe)
    # die Wand mit der Tür
    if f < KRACHT + 6:
        w = round(math.sin(f * 2.2)) if LEHNT + 8 <= f < KRACHT else 0
        tief = 0 if f < KRACHT else round(13 * ((f - KRACHT) / 6) ** 1.5)
        for y in range(0, 14):
            yy = y + tief
            if yy < 14:
                bild.rechteck(31 + w, yy, 3, 1, FUGE if y % 3 == 2 else WAND)
                if y % 3 != 2:
                    bild.setze(31 + w + (y // 3 % 2) * 2, yy, FUGE)
        offen = abs(bx - 32) < 9 and rennt
        if tief == 0:
            if offen:
                bild.rechteck(31, 3, 3, 11, mischen(LINKS, RECHTS, 0.5))
            else:
                bild.rechteck(31 + w, 3, 3, 11, TUER)
                bild.setze(33 + w, 9, (255, 240, 150))
    else:                                               # Trümmer
        for x, y in ((29, 13), (31, 13), (33, 13), (35, 13), (32, 12)):
            bild.setze(x, y, WAND if x % 4 else FUGE)
    puff(bild, 32, 10, f - KRACHT - 1, 14, (246, 236, 246), r=8)
    # der kleine Bär
    links_hier = bx < 32
    y = 13
    z = list(BAERCHEN)
    muede = LEHNT - 6 <= f < KRACHT
    if muede:
        z[2] = "bobbbob"
        z[4] = ".bkkkb." if (f // 5) % 2 else ".bbbbb."
    elif KRACHT <= f < WEG + 4:
        z[4] = ".bkkkb."
    elif zu(f, 50, 14) or eins and (f // 9) % 2:
        z[2] = "bobbbob"
    if rennt:
        z[-1] = "..bbb.." if (f // 2) % 2 else z[-1]
        y -= (f // 3) % 2
    elif f < LEHNT - 8 or f > WEG + 6:
        y -= huepft(f, 2, 6)
    if eins:
        bx = 37 - 5 * weich(f, WEG + 4, WEG + 14)
        if f > WEG + 6:
            y = 12 - huepft(f, 1, 8)
    mal(bild, bx + 0.5, y, z, BCF)
    if eins and f > WEG + 6:                            # jetzt trägt er beide Hüte
        hut(bild, bx - 2, y - 7, ROT)
        hut(bild, bx + 2, y - 7, BLAU)
    else:
        hut(bild, bx, y - 7, ROT if links_hier else BLAU)
    if f > 80 and f < KRACHT and not rennt:
        tropfen(bild, f, bx + 5, 7)
    if eins and f > WEG + 8:
        for k in range(5):                              # Konfetti
            u = (f * 0.4 + 7 * k) % 15
            bild.setze((k * 13 + 3 + (f // 8 + k) % 2), 2 + u if 2 + u < 13 else 13, (ROT, BLAU, GELB, TUER)[k % 4])


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 184)
