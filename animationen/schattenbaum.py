"""Die Maus hat nur ein winziges Zweiglein als Christbaum und schaut traurig, da holt sie ihre Laterne. Je näher sie damit kommt, desto größer wird sein Schatten an der Wand, und zum Schluss setzen sich die Glühwürmchen aus der Laterne als Lichter hinein."""
import math

from basis import mischen
from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import stern
from _form import anteil
from _gestalten import maus
from _raffen import gerafft

NAME = "schattenbaum"
TITEL = "Der Schattenbaum"
MODELL = "Opus 5.6"

DUNKEL, HELL, SCHATTEN = (22, 26, 82), (246, 176, 84), (74, 34, 84)
BODEN, BODEN_D, GRUEN_, TOPF = (150, 84, 44), (90, 46, 26), (60, 210, 100), (240, 90, 70)
ZWEIG_X, MITTE = 21, 43
STUFEN_ = (0, 1, 2, 3, 2, 4, 5, 6, 4, 6, 8, 10, 11)     # halbe Breite des großen Schattens
# Lichter im Schatten: (x, y, Farbe)
LICHTER = ((43, 5, (255, 70, 90)), (40, 8, (90, 210, 255)), (46, 9, (255, 235, 90)), (38, 12, (255, 235, 90)), (43, 11, (130, 240, 130)), (49, 12, (255, 110, 200)), (34, 13, (255, 70, 90)), (53, 13, (90, 210, 255)))
HOLT, KOMMT, STEHT, SCHWARM, ENDE = 34, 62, 116, 136, 252


def licht(f):
    return weich(f, KOMMT - 4, STEHT)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, DUNKEL)
        b.rechteck(0, 14, 64, 1, BODEN)
        b.rechteck(0, 15, 64, 1, BODEN_D)
    p = round(licht(f) * 8) / 8
    if p:
        bild.rechteck(0, 0, 64, 14, mischen(DUNKEL, HELL, p))
        hoch = 3 + 11 * licht(f)                        # der Schatten wächst mit der nahenden Laterne
        s = hoch / 14
        for y in range(14):
            k = (y - (14 - hoch)) / s
            if 0 <= k < 14:
                h = STUFEN_[min(12, int(k * 13 / 14))] * s
                bild.rechteck(round(MITTE - h), y, 2 * round(h) + 1, 1, SCHATTEN)


def laterne(bild, x, y, f):
    x, y = round(x), round(y)
    bild.rechteck(x - 1, y - 5, 3, 1, (120, 70, 60))
    bild.rechteck(x - 1, y - 4, 3, 3, (255, 250, 190) if (f // 5) % 3 else (255, 232, 120))
    bild.rechteck(x - 2, y - 1, 5, 1, (120, 70, 60))
    bild.setze(x, y - 6, (120, 70, 60))


def extra(bild, f, leer):
    # das Zweiglein im Topf
    bild.rechteck(ZWEIG_X - 1, 12, 3, 2, TOPF)
    bild.rechteck(ZWEIG_X, 9, 1, 3, GRUEN_)
    bild.setze(ZWEIG_X - 1, 11, GRUEN_)
    bild.setze(ZWEIG_X + 1, 10, GRUEN_)
    # die Maus: traurig, holt die Laterne, freut sich
    if f < HOLT:
        maus(bild, 13, 13, f)
        if f % 22 > 6:                                  # eine Träne
            bild.setze(14, 12 + (f % 22 - 6) // 9, (130, 210, 255))
    elif f < KOMMT:
        p = anteil(f, HOLT, HOLT + 18)
        maus(bild, 13 - 20 * p, 13 - (f // 3) % 2, f, True)
    else:
        p = weich(f, KOMMT, STEHT)
        lx = -6 + 17 * p
        jubel = f >= STEHT + 6
        laterne(bild, lx + 1, 13, f)
        maus(bild, lx - 5, 13 - ((f // 3) % 2 if p < 1 else huepft(f, 2, 8) if jubel else 0), f)
    # die Glühwürmchen fliegen aus der Laterne in den Schattenbaum
    for k, (x, y, c) in enumerate(LICHTER):
        t = SCHWARM + 6 * k
        if f < t:
            continue
        p = weich(f, t, t + 20)
        gx = 12 + (x - 12) * p + 2 * math.sin(f * 0.4 + k) * (1 - p)
        gy = 9 + (y - 9) * p - 6 * math.sin(math.pi * p)
        hell = p >= 1 and (f // 6 + k) % 4 == 0
        if p < 1:
            bild.rechteck(round(gx), max(0, round(gy)), 1, 1, (255, 255, 210))
        else:
            bild.rechteck(x, y - 1, 2, 2, (255, 255, 230) if hell else c)
    if f >= SCHWARM + 70:
        stern(bild, MITTE, 2, (255, 230, 80))


bilder = gerafft(szene("kammer", [], [eff("ausruf", STEHT + 4, 14, 14, 1), eff("herz", SCHWARM + 74, 24, 8, 4)], ende=ENDE, hinten=hinten, extra=extra), 253)
