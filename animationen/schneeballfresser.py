"""Das Kind bewirft den Schneemann mit Schneebällen, doch der sperrt jedes Mal den Mund auf, schluckt den Ball und wird dicker und dicker. Beim letzten bekommt er Schluckauf, und alles kommt auf einmal wieder heraus, bis vom Kind nur noch die Mütze zu sehen ist."""
import math

from szene import szene
from _beiwerk import ausruf
from _buehne import draussen, weich
from _figurinen import bogen
from _form import oval
from _raffen import gerafft
from _stell import stell, zu

NAME = "schneeballfresser"
TITEL = "Der hungrige Schneemann"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCH_D = (24, 34, 110), (228, 236, 255), (140, 158, 215)
W, KANTE, KOHLE, MOEHRE, MUND = (255, 255, 255), (176, 194, 240), (24, 18, 44), (255, 130, 30), (120, 24, 60)
KX, MX = 9, 50
WUERFE = (22, 58, 94, 130)
FLUG = 14
HICKS, SPUCKT, BEGRABEN, ENDE = 166, 188, 214, 254


def hinten(bild, f, leer):
    draussen(bild, leer, NACHT, SCHNEE, SCH_D)
    for b in (bild, leer):
        for x, y in ((25, 2), (33, 6), (18, 1), (61, 3)):
            b.setze(x, y, (160, 170, 225))


def dicke(f):
    """Halbe Breite des Bauchs."""
    d = 4.2
    for t in WUERFE:
        d += 1.35 * weich(f, t + FLUG + 14, t + FLUG + 20)
    return d - 5.4 * weich(f, SPUCKT, BEGRABEN)


def schneeball(bild, x, y, r=1):
    x, y = round(x), round(y)
    bild.rechteck(x - r, y - r, 2 * r + 1, 2 * r + 1, W)
    if r == 1:
        for sx in (-1, 1):
            bild.setze(x + sx, y + 1, KANTE)


def schneemann(bild, f, dy):
    d = dicke(f)
    cx = MX + (4.2 - d) * 0.18
    # Bauch, je dicker desto mehr wächst er über die Füße
    ry = 3.6 + (d - 4.2) * 0.26
    my = 13.5 - ry + dy * 0.4
    oval(bild, cx, my, d, ry, KANTE)
    oval(bild, cx, my - 0.4, d - 0.5, ry - 0.4, W)
    schluckt = [f - t - FLUG for t in WUERFE if FLUG <= f - t < FLUG + 20]
    ky = 4 + round(dy)
    oval(bild, cx, ky, 3.2, 2.7, W)
    if schluckt and 4 <= schluckt[0] < 18:              # die Beule wandert den Hals hinunter
        q = schluckt[0]
        b = 1 if q < 11 else 2
        bild.rechteck(round(cx) - 3 - b, round(ky + 2 + (q - 4) * 0.35), 7 + 2 * b, 2, W)
    bild.rechteck(round(cx) - 3, ky - 3, 7, 1, (90, 80, 140))              # Hut
    bild.rechteck(round(cx) - 2, max(0, ky - 5), 5, 2, (90, 80, 140))
    bild.rechteck(round(cx) - 2, ky - 4, 5, 1, (240, 50, 70))
    x = round(cx)
    offen = any(t + 6 <= f < t + FLUG + 2 for t in WUERFE) or SPUCKT <= f < BEGRABEN
    kaut = schluckt and 2 <= schluckt[0] < 14
    if zu(f, 52, 6) or kaut:
        bild.setze(x - 2, ky - 1, KANTE)
        bild.setze(x + 1, ky - 1, KANTE)
    else:
        bild.setze(x - 2, ky - 1, KOHLE)
        bild.setze(x + 1, ky - 1, KOHLE)
    if offen:
        bild.rechteck(x - 4, ky, 4, 3, MUND)
        bild.rechteck(x - 1, ky, 1, 1, MOEHRE)
    else:
        bild.rechteck(x - 5, ky, 4, 1, MOEHRE)
        bild.rechteck(x - 2, ky + 2 - (1 if kaut and (f // 3) % 2 else 0), 3, 1, MUND)
    for k in range(2):                                  # Knöpfe
        bild.setze(x - 1, 9 + 2 * k, KOHLE)


def extra(bild, f, leer):
    # hüpft beim Schluckauf
    dy = 0
    for t in (HICKS, HICKS + 11):
        if t <= f < t + 6:
            dy = -1.4 * math.sin(math.pi * (f - t) / 6)
            ausruf(bild, 41, 0)
    schneemann(bild, f, dy)
    # das Kind
    haltung = "steht"
    for t in WUERFE:
        if t - 10 <= f < t:
            haltung = "ausholen"
        elif t <= f < t + 8:
            haltung = "wurf"
    if f < SPUCKT + 4:
        stell(bild, "knirps_rot", KX, 13, haltung)
    else:                                               # der Haufen wächst über es hinaus
        p = weich(f, SPUCKT + 4, BEGRABEN)
        stell(bild, "knirps_rot", KX + ((f // 3) % 2 if f > BEGRABEN + 8 and f % 30 < 12 else 0), 13, "steht")
        h = 7.2 * p
        for x in range(0, 22):
            hoch = min(h, (10.5 - abs(x - KX)) * 1.5 * p + 0.5) + (0.6 if x % 4 == 1 else 0)
            for y in range(round(13 - hoch) + 1, 14):
                bild.setze(x, y, W if (x + 2 * y) % 7 else KANTE)
    # die Bälle fliegen hinüber
    for n, t in enumerate(WUERFE):
        u = f - t
        if 0 <= u < FLUG:
            x, y = bogen(u / FLUG, KX + 5, 4, MX - 4, 5, 2.4)
            schneeball(bild, x, max(1, y))
    # und auf einmal wieder heraus
    if SPUCKT <= f < BEGRABEN:
        for k in range(9):
            t = SPUCKT + 2 * k
            u = (f - t) / 12
            if 0 <= u < 1:
                x, y = bogen(u, MX - 5, 5, KX + (k * 5) % 9 - 4, 8, 3 + k % 3)
                schneeball(bild, x, max(1, y))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 236)
