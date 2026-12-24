"""Vier Freunde haben jeder ein grünes Herz und wissen nicht, was sie damit anfangen sollen. Sie werfen sie in die Mitte, da legen sich die vier Herzen mit den Spitzen aneinander, und es ist ein riesiges vierblättriges Kleeblatt, und Glück für alle rieselt herunter."""
import math

from szene import szene
from _beiwerk import frage
from _buehne import weich
from _gestalten import huepft, maus
from _raffen import gerafft
from _raritaeten import froeschlein
from _sammelsurium import baerchen
from _setzkasten import nacht
from _spielkiste import haeschen, vieleck

NAME = "herzklee"
TITEL = "Vier grüne Herzen"
MODELL = "Opus 5.6"

GRUEN, HELL, DUNKEL = (40, 200, 90), (150, 255, 160), (0, 140, 70)
MX, MY = 32, 6                                          # Mitte des Kleeblatts
ORTE = ((8, 4), (20, 3), (44, 4), (59, 3))              # hier schweben die Herzen über ihren Besitzern
# Richtung der Blätter: oben links, unten links, oben rechts, unten rechts; so fliegen sie nicht über Kreuz
WINKEL = (-math.pi / 4, -3 * math.pi / 4, 3 * math.pi / 4, math.pi / 4)
ZEIGT, RATLOS, FLUG, TAKT, DA, GLANZ, REGEN, ENDE = 12, 40, 84, 12, 136, 144, 158, 254


def hinten(bild, f, leer):
    nacht(bild, leer, ((3, 1), (13, 7), (50, 7), (62, 1)))


def taler(b, x, y):
    """Runder Goldtaler, 4 breit und 4 hoch."""
    b.figur(round(x) - 2, round(y) - 2, [".gg.", "ghgg", "gggd", ".gd."], {"g": (255, 200, 40), "h": (255, 250, 200), "d": (226, 140, 20)})


def herzblatt(b, x, y, r, w, farbe, ader=None):
    """Herz mit der Spitze bei (x, y), das in Richtung w wächst (0 = nach oben); r = Länge."""
    c, s = math.cos(w), math.sin(w)
    form = [(0, 0), (-0.55, 0.42), (-0.66, 0.72), (-0.5, 0.98), (-0.22, 1.0), (0, 0.8), (0.22, 1.0), (0.5, 0.98), (0.66, 0.72), (0.55, 0.42)]
    vieleck(b, [(x + r * (u * c + v * s) + 0.01, y - r * (v * c - u * s) + 0.01) for u, v in form], farbe)
    if ader:
        for k in range(1, 4):
            v = 0.18 * k * r
            b.setze(x + v * s, y - v * c, ader)


def extra(bild, f, leer):
    froh = f >= GLANZ
    h = [(huepft(f, 1, 9, 3 * k) if froh else 0) for k in range(4)]
    maus(bild, 8, 13 - h[0], f, zu_=froh and (f // 10) % 2 == 0)
    haeschen(bild, 20, 13 - h[1], f, froh=froh)
    froeschlein(bild, 44, 13 - h[2], f, zu_=froh and (f // 9) % 2 == 0)
    baerchen(bild, 58, 13 - h[3], f, froh=froh)
    # Stiel und Blätter
    if f >= DA - 6:
        q = weich(f, DA - 6, DA + 4)
        for k in range(round(8 * q)):
            bild.rechteck(MX + round(1.6 * math.sin(k * 0.3)) - (k > 5), MY + k, 2 if k > 4 else 1, 1, DUNKEL)
    for k, (x, y) in enumerate(ORTE):
        t = FLUG + TAKT * (1, 0, 2, 3)[k]               # erst der Hase, dann die Maus: ihr Herz fliegt frei über ihn hinweg
        if f < ZEIGT + 3 * k:
            continue
        if f < t + 16:                                  # das Herz über dem Kopf, dann im Flug
            hoch = {0: 2, 1: 0, 2: 3, 3: 1}[k] - 1
            wippt = (f // 9 + k) % 2 if f < t and k != 1 else 0
            p = max(0, (f - t) / 16)
            ex, ey = MX + 3.5 * math.sin(WINKEL[k]), MY - 3.5 * math.cos(WINKEL[k])
            px, py = x + (ex - x) * weich(f, t, t + 16), y + hoch + (ey - y - hoch) * weich(f, t, t + 16) - wippt
            c = HELL if f < t and (f // 9) % 4 == k else GRUEN
            if k == 0:
                py -= 2.5 * math.sin(min(1, p) * math.pi)
            if p < 0.8:
                bild.figur(round(px) - 2, max(0, round(py) - 1), [".g.g.", "ggggg", ".ggg.", "..g.."], {"g": c})
            else:
                herzblatt(bild, px - 3.5 * math.sin(WINKEL[k]), py + 3.5 * math.cos(WINKEL[k]), 5, WINKEL[k], c)
        else:
            blitz = f < t + 20 or froh and (f // 7) % 6 == k
            herzblatt(bild, MX, MY, 6.6, WINKEL[k], HELL if blitz else GRUEN, DUNKEL)
    if RATLOS <= f < FLUG:                              # ratlos: was macht man mit einem grünen Herz?
        frage(bild, 31, 5 + (f // 10) % 2)
    if froh:                                            # Glück für alle
        for k, x in enumerate((14, 51, 1)):         # nur in die Lücken zwischen den Freunden
            u = f - REGEN - 14 * k
            if u >= 0:
                taler(bild, x, min(12, -2 + (u % 48) * 0.42))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 185)
