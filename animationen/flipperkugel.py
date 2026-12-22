"""Im großen bunten Flipper springt die silberne Kugel von einem Knopf zum anderen, und bei jedem Treffer platzt ein Feuerwerk, da rollt sie genau auf die Lücke in der Mitte zu, die Maus hält sich schon die Augen zu. Doch der Kater streckt im letzten Augenblick die Pfote hinein, und alles leuchtet auf einmal."""
from szene import szene
from _beiwerk import ausruf, herz
from _buehne import huepft, scheibe, weich
from _form import strich
from _gestalten import maus
from _raffen import gerafft
from _strahlen import strahlen
from _truhe import katersitzt

NAME = "flipperkugel"
TITEL = "Der Kater rettet die Flipperkugel"
MODELL = "Opus 5.6"

WAND, TISCH, KANTE = (16, 18, 60), (46, 24, 96), (255, 190, 60)
KNOEPFE = ((9, 6, (255, 70, 90)), (22, 4, (80, 180, 255)), (35, 6, (255, 210, 60)))
LUECKE = 22
PFOTE, RETTET, ENDE = 128, 138, 252
# Bahn der Kugel: Bild, x, y, getroffener Knopf (0 bis 2) oder Flipper (l, r)
BAHN = ((8, 41, 12, ""), (20, 41, 2, ""), (28, 38, 4, 2), (38, 26, 4, 1), (46, 31, 6, 2), (58, 29, 11, "r"), (70, 13, 5, 0), (79, 19, 6, 1), (90, 15, 11, "l"),
        (102, 32, 5, 2), (113, 24, 7, 1), (126, 22, 9, ""), (138, 22, 11, "p"), (148, 22, 7, 1), (156, 12, 4, 0), (166, 32, 5, 2), (175, 13, 6, 0), (184, 26, 4, 1), (194, 30, 11, "r"),
        (206, 13, 5, 0), (216, 31, 5, 2), (226, 26, 5, 1), (238, 13, 5, 0), (252, 22, 3, ""))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, WAND)
        b.rechteck(1, 0, 43, 15, TISCH)
        b.rechteck(0, 0, 1, 15, KANTE)
        b.rechteck(44, 0, 1, 15, KANTE)
        b.rechteck(0, 15, 64, 1, (110, 64, 120))
        for k in range(10):                             # schräge Bahnen zu den Flippern
            b.rechteck(1 + k, 10 + k // 4, 1, 1, KANTE)
            b.rechteck(43 - k, 10 + k // 4, 1, 1, KANTE)


def ort(f):
    if f <= BAHN[0][0]:
        return BAHN[0][1], BAHN[0][2]
    for (t0, x0, y0, _), (t1, x1, y1, w) in zip(BAHN, BAHN[1:]):
        if f <= t1:
            p = (f - t0) / (t1 - t0)
            tief = y1 > y0 + 2                          # fallend wird sie schneller, steigend langsamer
            q = p * p if tief else 1 - (1 - p) ** 1.6 if y1 < y0 - 2 else p
            return x0 + (x1 - x0) * p, y0 + (y1 - y0) * q
    return BAHN[-1][1], BAHN[-1][2]


def extra(bild, f, leer):
    alles = f >= RETTET + 8
    # die runden Knöpfe leuchten beim Treffer auf
    for n, (x, y, c) in enumerate(KNOEPFE):
        an = any(w == n and t <= f < t + 8 for t, _, _, w in BAHN if w != "")
        if alles:
            an = (f // 5 + n) % 2 == 0
        scheibe(bild, x, y, 2.6 if an else 2.2, c if an else tuple(v * 2 // 3 for v in c))
        bild.rechteck(x - 1, y - 1, 2, 1, (255, 255, 255))
    for t, x, y, w in BAHN:                             # Feuerwerk um den getroffenen Knopf
        if w in (0, 1, 2) and w != "":
            kx, ky, c = KNOEPFE[w]
            strahlen(bild, f, t, kx, ky, ((255, 250, 210), c), 5, TISCH, 14)
    # die zwei Flipper schnellen hoch
    for s, art in ((-1, "l"), (1, "r")):
        hoch = any(w == art and t - 2 <= f < t + 5 for t, _, _, w in BAHN)
        strich(bild, [(LUECKE + s * 11, 12), (LUECKE + s * 4, 11 if hoch else 14)], (255, 90, 170) if not hoch else (255, 170, 220), 1)
        strich(bild, [(LUECKE + s * 11, 13), (LUECKE + s * 5, 12 if hoch else 14)], (255, 90, 170) if not hoch else (255, 170, 220), 1)
    # die Kugel
    kx, ky = ort(f)
    kx, ky = round(kx), round(ky)
    if PFOTE - 2 <= f < RETTET + 12:                    # die lange Pfote schiebt sich in die Lücke
        p = weich(f, PFOTE - 2, RETTET - 1) - weich(f, RETTET + 4, RETTET + 12)
        weit = round(35 * p)
        bild.rechteck(55 - weit, 14, weit, 2, (255, 140, 40))
        if p > 0.9:
            bild.rechteck(LUECKE - 2, 13 - (1 if RETTET - 1 <= f < RETTET + 4 else 0), 5, 2, (255, 140, 40))
            bild.rechteck(LUECKE - 2, 13 - (1 if RETTET - 1 <= f < RETTET + 4 else 0), 5, 1, (255, 245, 230))
    bild.rechteck(kx - 1, ky - 1, 3, 3, (190, 200, 232))
    bild.rechteck(kx, ky - 1, 2, 2, (255, 255, 255))
    # Maus und Kater rechts daneben
    bange = 116 <= f < RETTET + 2
    mx = 48
    maus(bild, mx, 14 - (huepft(f, 2, 9) if alles else 0), f, links=True, zu_=bange)
    if bange:                                           # Pfötchen vor den Augen
        bild.rechteck(mx - 2, 12, 3, 1, (255, 150, 180))
    katersitzt(bild, 57, 14 - (huepft(f, 1, 9) if alles else 0), f, augen="links" if not alles else "auf")
    if bange and f < PFOTE + 2:
        ausruf(bild, 49, 1)
    if alles:
        herz(bild, 48, 2 + (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 192)
