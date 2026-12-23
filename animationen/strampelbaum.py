"""Die Lichter am Christbaum leuchten nur, solange der kleine Bär auf seinem Fahrrad strampelt, und er wird müde und müder, bis es ganz dunkel ist. Da hängt ihm die Maus einen Honigtopf vor die Nase, und er tritt in die Pedale wie noch nie, und der ganze Baum strahlt bis hinauf zum Stern."""
import math

from szene import szene
from _beiwerk import tropfen
from _buehne import weich
from _form import strich, tannenbaum
from _gestalten import huepft, maus
from _raffen import gerafft
from _schmuckkasten import honigtopf, radbaer
from _stell import zimmer
from _zutaten import zett

NAME = "strampelbaum"
TITEL = "Der Bär strampelt für den Christbaum"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (40, 52, 118), (206, 128, 76), (134, 80, 60)
BX, RX, RY, PX, PY = 13, 21, 10, 14, 11                 # Bär, Schwungrad, Pedale
BAUM, OBEN, MX = 52, 2, 35
MUEDE, STEHT, HOLT, DA, VOLL, ENDE = 40, 100, 128, 146, 172, 254
LAMPEN = ((255, 70, 80), (255, 215, 60), (90, 180, 255), (255, 120, 220), (255, 150, 40))


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, BODEN, BODEN_D)


def tempo(f):
    if f < MUEDE:
        return 0.62
    if f < STEHT:
        return 0.62 * (1 - weich(f, MUEDE, STEHT))
    if f < DA:
        return 0.0
    return 1.0 * weich(f, DA, VOLL)


WINKEL = [0.0]
for _t in range(ENDE + 1):
    WINKEL.append(WINKEL[-1] + 0.5 * tempo(_t))


def fahrrad(b, w):
    """Standfahrrad mit großem Schwungrad."""
    rahmen, hell = (255, 90, 90), (255, 190, 170)
    strich(b, [(PX, PY), (12, 9)], rahmen)              # Sattelstange
    b.rechteck(10, 9, 5, 1, (110, 60, 130))             # Sattel
    strich(b, [(PX, PY), (RX, RY)], rahmen)
    strich(b, [(RX, RY), (RX, 5), (RX - 1, 5)], rahmen)
    b.rechteck(8, 13, 17, 1, (150, 160, 210))           # steht fest am Boden
    for py in range(RY - 3, RY + 4):
        for px in range(RX - 3, RX + 4):
            d = math.hypot(px - RX, py - RY)
            if 2.3 < d <= 3.3:
                b.setze(px, py, (170, 190, 240))
    for k in range(3):
        a = w + k * math.pi * 2 / 3
        b.setze(RX + 1.5 * math.cos(a), RY + 1.5 * math.sin(a), hell)
    b.setze(RX, RY, (255, 255, 255))


def bein(b, a, c):
    px, py = PX + 1.6 * math.cos(a), PY + 1.4 * math.sin(a)
    strich(b, [(PX - 2, 9), (PX + 1.4 + 0.5 * math.cos(a), 9.6 + 0.6 * math.sin(a)), (px, py)], c)
    b.rechteck(round(px), round(py), 2, 1, (255, 224, 170))


def extra(bild, f, leer):
    v, w = tempo(f), WINKEL[f]
    # Kabel zum Baum
    for x in range(RX + 4, BAUM):
        bild.setze(x, 13, (255, 220, 90) if v > 0.12 else (90, 100, 160))
    # der Baum
    tannenbaum(bild, BAUM, OBEN, 12)
    k = 0
    for y in range(OBEN + 2, 13, 2):
        breit = (0, 0, 1, 2, 1, 3, 4, 5, 3, 5, 7, 8)[min(11, y - OBEN)]
        for dx in range(-breit, breit + 1, 4):
            c = LAMPEN[k % 5]
            q = v * 1.5 if v < 0.62 else 1
            if v > 0.05 and v < 0.62 and (f // 8 + k) % 4 == 0:     # sie flackern, wenn er müde wird
                q *= 0.4
            q = round(min(1, q) * 5) / 5
            bild.setze(BAUM + dx, y, tuple(round(40 + (n - 40) * q) for n in c))
            k += 1
    stern = round(min(1, v * 1.3) * 5) / 5
    c = tuple(round(70 + (n - 70) * stern) for n in (255, 226, 90))
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
        bild.setze(BAUM + dx, OBEN - 1 + dy, c)
    if f >= VOLL:                                       # so hell wie noch nie
        for a in range(8):
            q = a * math.pi / 4 + 0.4
            if (f // 10 + a) % 2:
                bild.setze(BAUM + (13 if a % 2 else 11) * math.cos(q), 6 + 6.5 * math.sin(q), (255, 240, 150))
    # der Bär
    bein(bild, w + math.pi, (140, 78, 36))
    fahrrad(bild, w)
    schlaeft = STEHT + 8 <= f < DA - 6
    nick = 1 if schlaeft or MUEDE + 34 <= f < STEHT + 8 and (f // 10) % 2 else 0
    radbaer(bild, BX, 8 + nick, f, "zu" if schlaeft or nick else "weit" if DA - 6 <= f < VOLL else "auf")
    strich(bild, [(BX + 3, 6 + nick), (RX - 1, 5)], (190, 114, 54))
    bein(bild, w, (190, 114, 54))
    if 20 < f < STEHT - 10:
        tropfen(bild, f, 8, 2, weit=-1)
    if schlaeft and f < HOLT + 6:
        zett(bild, f - STEHT, 24, 4)
    # die Maus mit der Angel und dem Honigtopf
    hebt = weich(f, HOLT, DA - 6)
    maus(bild, MX, 13 - (huepft(f, 1, 12) if f >= VOLL else 0), f, links=f >= STEHT - 24 or f % 90 > 70)
    if f >= HOLT:
        tx, ty = 32 - 4 * hebt, 13 - 12 * hebt
        strich(bild, [(MX - 4, 12), (MX - 4, 10), (32 - 1.5 * hebt, 10 - 6 * hebt), (tx, ty)], (255, 226, 160))
        if hebt > 0.5:
            schwung = round(math.sin(f / 6))
            strich(bild, [(tx - 1, ty), (tx - 1 + schwung, ty + 2)], (230, 236, 255))
            honigtopf(bild, 27.5 + schwung, round(ty) + 7)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 170)
