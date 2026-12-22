"""Die Frühlingssonne scheint auf den Schneemann, seine Zweigarme bekommen grüne Blätter und rosa Blüten, und ein Vogel setzt sich darauf. Der Schneemann lächelt und schmilzt, und zurück bleiben zwei blühende Bäumchen mit seinem Hut dazwischen."""
import math

from basis import mischen
from szene import eff, szene
from _buehne import huepft, scheibe, weich
from _form import mal, oval, strich
from _raffen import gerafft
from _stell import zu

NAME = "zweigarme"
TITEL = "Die Zweigarme"
MODELL = "Opus 5.6"

KALT, WARM = (40, 62, 156), (92, 180, 250)
SCHNEE, SCHATTEN, WIESE, ERDE = (230, 237, 255), (130, 148, 210), (76, 200, 84), (30, 130, 60)
MANN, AUGE, MOEHRE, HUT, BAND = (252, 252, 255), (24, 20, 44), (255, 140, 40), (150, 80, 230), (255, 215, 70)
HOLZ, BLATT, BLUETE, HERZ_ = (150, 84, 44), (60, 210, 80), (255, 120, 180), (255, 235, 120)
VOGEL = [".bb...", "bbkb..", "obbbbb", ".gggb.", "..o..."]
VF = {"b": (50, 110, 240), "k": (255, 255, 255), "o": (255, 160, 40), "g": (255, 200, 90)}
CX = 32
SONNE, BLAETTER, BLUETEN, VOGEL_T, SITZT, SCHMILZT, WECHSEL, BAUM, ENDE = 14, 40, 76, 100, 126, 142, 180, 204, 252
# Zweige am Arm: (Anteil der Länge, Winkel zum Arm, Länge)
ZWEIGE = ((0.45, 0.8, 4), (0.62, -0.75, 4), (0.85, 0.6, 3))
BLUETE_AN = ((0.5, 0.8, 4), (0.66, -0.75, 4), (0.85, 0.6, 3), (1.0, 0, 0))


def waerme(f):
    return weich(f, SONNE, SONNE + 90)


def hinten(bild, f, leer):
    for b, w in ((leer, 0), (bild, round(waerme(f) * 6) / 6)):
        b.rechteck(0, 0, 64, 14, mischen(KALT, WARM, w))
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    p = weich(f, SONNE, SONNE + 50)
    scheibe(bild, 59, 16 - 12.5 * p, 3, (255, 225, 70))
    # Gras kommt durch den Schnee, erst außen, dann bis zur Mitte
    g = weich(f, SCHMILZT, BAUM)
    if g:
        weit = round(32 * g)
        for x0 in (0, 64 - weit):
            bild.rechteck(x0, 14, weit, 1, WIESE)
            bild.rechteck(x0, 15, weit, 1, ERDE)
    else:
        bild.rechteck(0, 14, 64, 2, SCHATTEN)
        bild.rechteck(0, 14, 64, 1, SCHNEE)


def arm(bild, f, s, p):
    """Zweigarm; p = 0: am Schneemann, p = 1: steht als Bäumchen im Gras. Liefert die Spitze."""
    lang = 15 - 3.5 * p
    x0, y0 = CX + s * (4 + 10 * p), 8.6 + 4.6 * min(1, 2.4 * p)
    w = -0.18 - 1.33 * p                                # Winkel über der Waagrechten
    def ort(q, dreh=0.0, weiter=0.0):
        x, y = x0 + s * q * lang * math.cos(w), y0 + q * lang * math.sin(w)
        return x + s * weiter * math.cos(w + dreh), y + weiter * math.sin(w + dreh)
    x1, y1 = ort(1)
    strich(bild, [(x0, y0), (x1, y1)], HOLZ)
    if p > 0.4:                                         # der Stamm wird kräftiger
        a, b = ort(0.45)
        strich(bild, [(x0 - s, y0), (a - s, b)], HOLZ)
    for q, dreh, l in ZWEIGE:
        a, b = ort(q)
        c, d = ort(q, dreh, l)
        strich(bild, [(a, b), (c, d)], HOLZ)
    for k, (q, dreh, l) in enumerate(((0.3, 0.9, 1.6), (0.45, 0.8, 2.6), (0.62, -0.75, 2.4), (0.78, -0.4, 1.4), (0.85, 0.6, 1.8), (0.95, -0.6, 1.2))):
        if f >= BLAETTER + 6 * k + (3 if s > 0 else 0):
            a, b = ort(q, dreh, l)
            bild.rechteck(round(a), round(b), 2, 1 if f < BLAETTER + 6 * k + 9 else 2, BLATT)
    for k, (q, dreh, l) in enumerate(BLUETE_AN):
        if f >= BLUETEN + 8 * k + (4 if s > 0 else 0):
            a, b = ort(q, dreh, l)
            a, b = round(a), round(b)
            for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                bild.setze(a + dx, b + dy, BLUETE)
            bild.setze(a, b, HERZ_)
    return ort(0.7)


def extra(bild, f, leer):
    p = weich(f, SCHMILZT, BAUM)
    g = 1 - p
    # der Schneemann sinkt lächelnd in sich zusammen
    r1, r2 = 4.3 * g, 2.5 * g
    cy, ky = 13.4 - r1 * 0.95, 13.4 - r1 * 1.75 - r2 * 0.85
    for s in (-1, 1):
        arm(bild, f, s, p)
    if g > 0.12:
        oval(bild, CX, cy, r1, r1 * 0.92, MANN)
        oval(bild, CX, ky, r2, r2 * 0.95, MANN)
        kx, y = CX, round(ky)
        if g > 0.45:
            for d in (-1, 1):
                bild.setze(kx + d, y, AUGE if not zu(f, 52) else (150, 165, 205))
            if f >= SITZT and g > 0.8:                  # er lächelt
                bild.rechteck(kx - 1, y + 2, 2, 1, (120, 60, 90))
        bild.rechteck(kx, y + 1, 3, 1, MOEHRE)
        for k in range(2):
            if g > 0.5:
                bild.setze(CX, round(cy) - 1 + 2 * k, AUGE)
        h = min(12, round(ky - r2))
    else:
        h = 12
        bild.rechteck(CX - 6, 13, 3, 1, MOEHRE)
    bild.rechteck(CX - 3, h + 1, 7, 1, HUT)
    bild.rechteck(CX - 2, h - 1, 5, 2, HUT)
    bild.rechteck(CX - 2, h, 5, 1, BAND)
    # der Vogel setzt sich auf den blühenden Arm und fliegt später auf den Hut
    if f >= VOGEL_T:
        ax, ay = CX - 11, 5
        if f < WECHSEL:
            q = weich(f, VOGEL_T, SITZT)
            x, y = -6 + (ax + 6) * q, ay - 2 * math.sin(math.pi * q)
            y += 1.2 * weich(f, SCHMILZT, WECHSEL)
        else:
            q = weich(f, WECHSEL, WECHSEL + 20)
            x, y = ax + (CX - ax) * q, ay + 1.2 + (h - 3.2 - ay) * q - 2 * math.sin(math.pi * q)
        singt = f >= BAUM and (f // 12) % 2
        z = list(VOGEL)
        if 0 < q < 1 and (f // 3) % 2:                  # flattert
            z[0] = "bbb..."
        mal(bild, x, max(4, y) - (1 if singt else 0), z, VF, True)


bilder = gerafft(szene("kammer", [], [eff("herz", SITZT + 2, 24, 24, 3), eff("note", BAUM + 4, 22, 40, 8), eff("note", BAUM + 22, 22, 25, 7)], ende=ENDE, hinten=hinten, extra=extra), 250)
