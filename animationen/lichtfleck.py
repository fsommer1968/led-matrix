"""Die Bühne ist dunkel, nur ein runder Lichtfleck liegt auf dem Vorhang, die Maus fegt mit dem Besen daran, und mit jedem Strich wird er kleiner, bis nur noch ein Punkt übrig ist, den steckt sie in ihren Hut. Es ist stockfinster, dann lüpft sie den Hut, und heraus sprüht das ganze Feuerwerk."""
import math

from szene import szene
from _buehne import huepft, scheibe, weich
from _form import mal
from _raffen import gerafft
from _strahlen import strahlen

NAME = "lichtfleck"
TITEL = "Der weggefegte Lichtfleck"
MODELL = "Opus 5.6"

DUNKEL, HOLZ, HOLZ_D = (22, 14, 62), (92, 48, 66), (58, 30, 50)
LICHT, RAND = (255, 236, 150), (236, 170, 70)
MAUS = [".aa...", ".bbbb.", ".bbkba", ".bbbb.", "abbb..", ".bbbb.", ".b..b."]
HUT = [".hhhh.", ".hhhh.", ".rrrr.", "hhhhhh"]
MF = {"a": (255, 120, 160), "b": (190, 194, 220), "k": (12, 8, 30), "h": (120, 70, 210), "r": (255, 90, 120)}
BODEN = 13
# jeder Besenstrich macht den Fleck kleiner: (Bild, Halbmesser)
STRICHE = ((0, 6.5), (44, 5.4), (62, 4.3), (80, 3.2), (98, 2.1), (116, 1.0))
KOMMT, FERTIG, NIMMT, IM_HUT, FINSTER, LUEPFT, KNALL, ENDE = 16, 120, 128, 142, 150, 172, 178, 254
LX, LY = 34, 7


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, BODEN, DUNKEL)
        b.rechteck(0, BODEN, 64, 1, HOLZ)
        b.rechteck(0, BODEN + 1, 64, 15 - BODEN, HOLZ_D)
    if f >= KNALL:
        for n in range(7):
            strahlen(bild, f, KNALL + (0, 6, 14, 24, 36, 46, 56)[n], (16, 45, 7, 56, 41, 14, 51)[n], (4, 5, 6, 4, 4, 5, 5)[n],
                     ((255, 250, 210), ((255, 215, 70), (255, 90, 150), (110, 200, 255), (130, 240, 140))[n % 4]), 5, DUNKEL, 32)


def halbmesser(f):
    r = STRICHE[0][1]
    for t, neu in STRICHE[1:]:
        if f >= t:
            r = r + (neu - r) * min(1, (f - t) / 8)
    return r


def maus(b, x, y, f, links=False, hut=0, geht=False, augen=True, hell=1.0):
    """Maus im Zylinder; hut = so viele Zeilen ist er gelüpft."""
    z = list(MAUS)
    if geht and (f // 4) % 2:
        z[-1] = "..bb.."
    fb = {k: tuple(round(d + (v - d) * hell) for v, d in zip(c, DUNKEL)) for k, c in MF.items()}
    if not augen:
        z[2] = z[2].replace("k", "b")
    mal(b, x, y, z, fb, links)
    mal(b, x, y - 6 - hut, HUT, fb, links)
    if hut:
        b.rechteck(round(x) + (2 if not links else -3), y - 5 - hut, 1, hut + 1, fb["b"])


def besen(b, x, y, aus):
    """Besen, aus = Ausschlag der Borsten."""
    b.linie(round(x), round(y) - 7, round(x + aus), round(y) - 2, (210, 150, 90))
    b.rechteck(round(x + aus) - 2, round(y) - 2, 5, 2, (255, 210, 90))
    b.rechteck(round(x + aus) - 2, round(y), 5, 1, (220, 160, 50))


def extra(bild, f, leer):
    r = halbmesser(f)
    if NIMMT <= f < IM_HUT or f >= KNALL:               # der Besen liegt daneben
        bild.rechteck(12, 12, 7, 1, (210, 150, 90))
        bild.rechteck(9, 11, 3, 2, (255, 210, 90))
    # der Lichtfleck
    if f < NIMMT:
        y = LY + 5.5 * (1 - r / 6.5)                    # er rutscht dabei auf den Boden
        if r > 1.5:
            scheibe(bild, LX, y, r, RAND)
            scheibe(bild, LX, y, r - 0.9, LICHT)
        else:
            bild.rechteck(LX, round(y), 2, 2, LICHT)
    # die Maus
    fegt = STRICHE[1][0] - 8 <= f < FERTIG
    if f < STRICHE[1][0] - 8:
        x = -8 + 26 * weich(f, KOMMT, STRICHE[1][0] - 10)
        maus(bild, x, 12, f, geht=KOMMT < f)
        bild.rechteck(round(x) + 2, 8, 4, 1, MF["b"])
        besen(bild, x + 5, 12, 0)
    elif f < NIMMT:
        kante = LX - r - 1
        phase = next((f - t for t, _r in reversed(STRICHE[1:]) if f >= t), -8)
        stoss = 0
        if fegt and 0 <= phase < 8:
            stoss = 3 * math.sin(phase / 8 * math.pi)
        x = min(kante - 9, LX - 11) if r > 1.5 else LX - 11
        maus(bild, x, 12, f, geht=False)
        bild.rechteck(round(x) + 2, 8, 3, 1, MF["b"])
        besen(bild, x + 5, 12, stoss)
        if 0 <= phase < 10:                             # Lichtkrümel stieben auf
            for k in range(4):
                bild.setze(LX + r + 1 + k * 2 + phase // 3, 10 - (phase + 2 * k) % 7, LICHT)
    elif f < IM_HUT:                                    # sie hebt den Punkt auf und steckt ihn in den Hut
        p = weich(f, NIMMT, IM_HUT - 3)
        x = 23 + 6 * weich(f, NIMMT - 6, NIMMT + 4)
        hoch = 2 if f < IM_HUT - 2 else 0
        maus(bild, x, 12, f, hut=hoch)
        bild.rechteck(round(LX - 2 * p), round(12 - 7 * p), 2, 2, LICHT)
    elif f < FINSTER:
        maus(bild, 29, 12, f, hell=1 - 0.8 * weich(f, IM_HUT, FINSTER))
    elif f < LUEPFT:                                    # stockfinster, nur die Augen
        if (f // 4) % 5:
            for ax in (28, 31):
                bild.rechteck(ax, 8, 2, 2, (255, 255, 255))
                bild.setze(ax + (f // 12) % 2, 9, (12, 8, 30))
    else:
        hut = round(2 * weich(f, LUEPFT, LUEPFT + 6))
        y = 12 - (huepft(f, 1, 8) if f > KNALL + 20 else 0)
        maus(bild, 29, y, f, hut=hut, hell=1.0 if f >= KNALL else 0.5)
        for k in range(7):                              # es sprüht unter dem Hut hervor
            u = (f - LUEPFT + 5 * k) % 15
            w = math.pi * (0.12 + 0.76 * ((k * 3) % 7) / 6)
            if f >= LUEPFT + 4:
                bild.setze(29 + (4 + u) * math.cos(w) * 1.2, y - 7 - (1 + u * 0.7) * math.sin(w), ((255, 240, 150), (255, 120, 170), (130, 210, 255))[k % 3])


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
