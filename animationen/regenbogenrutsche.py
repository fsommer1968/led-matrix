"""Nach dem Schneeschauer steht ein großer Regenbogen über der Wiese, drei weiße Schafe rutschen nacheinander darauf hinunter und kommen rot, gelb und blau unten an. Zuletzt rutscht das schwarze Schaf und ist geringelt in allen Farben."""
import math

from basis import mischen
from szene import eff, szene
from _buehne import draussen, scheibe, weich
from _form import mal
from _stell import platzer, zu

NAME = "regenbogenrutsche"
TITEL = "Die Regenbogenrutsche"
MODELL = "Opus 5.6"

HIMMEL = (84, 156, 232)
BOGEN = [(255, 60, 60), (255, 220, 50), (40, 70, 245)]
RINGEL = [(255, 60, 60), (255, 220, 50), (60, 210, 90), (40, 70, 245), (200, 80, 230)]
SCHAF = [".wwww..", "wwwwwkk", "wwwwwka", "wwwwwkk", ".k..k.."]
CX, CY, R = 20, 21.3, 20.0                                # Mittelpunkt und Halbmesser des Bogens
WAECHST, STEIGT, FLOTT, ENDE = 10, 36, 36, 228          # FLOTT = Abstand zwischen zwei Schafen
RUTSCHT = 27                                            # so lange dauert eine Rutschpartie
ZIEL = [60, 52, 44]
W0, W1 = -0.66, 1.2                                    # Winkel oben auf der Wolke und am Boden


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def punkt(w, r=R):
    return CX + r * math.sin(w), CY - r * math.cos(w)


def regenbogen(bild, f):
    p = weich(f, WAECHST, STEIGT - 4)
    if p <= 0:
        return
    grenze = W0 + (W1 + 0.12 - W0) * p
    for y in range(0, 14):
        for x in range(6, 44):
            r = math.hypot(x - CX, y - CY)
            w = math.atan2(x - CX, CY - y)
            if w <= grenze and w >= W0 - 0.06:
                k = int(math.floor((R + 0.5 - r) / 1.5))
                if 0 <= k < 3:
                    bild.setze(x, y, BOGEN[k])


def wolke(bild):
    for x, y, r in ((0, 11, 2.6), (4.5, 10.6, 3), (9.5, 11, 2.6)):
        scheibe(bild, x, y, r, (246, 249, 255))
    bild.rechteck(0, 12, 12, 2, (205, 218, 246))


def schaf(bild, x, y, fell, f, geringelt=False, versatz=0, froh=False):
    z = list(SCHAF)
    c = {"w": fell, "k": (84, 70, 110), "a": (255, 255, 255)}
    if fell == DUNKEL:
        c["k"] = (150, 120, 105)
    if zu(f, 44, 8 + versatz) or froh and (f // 9) % 2:
        z[2] = z[2].replace("a", "k")
    mal(bild, x, y, z, c)
    if geringelt:
        x0, y0 = round(x - 3.5), round(y) - 4
        for k in range(5):
            bild.rechteck(x0 + k, y0 + (1 if k == 0 else 0), 1, 3 if k == 0 else 4, RINGEL[k])


DUNKEL = (58, 48, 84)


def schafe(bild, f):
    for n in range(4):
        t = STEIGT + 8 + FLOTT * n
        schwarz = n == 3
        grund = DUNKEL if schwarz else (252, 252, 255)
        ziel = ZIEL[n] if n < 3 else 26
        # auf der Wolke warten sie hintereinander, das nächste rückt nach
        if f < t:
            if f < t - FLOTT + 2 and n:
                continue
            p = weich(f, t - (FLOTT - 4 if n else 40), t - 10)
            x = -6 + 12.5 * p
            schaf(bild, x, 7 - (1 if 0 < p < 1 and (f // 4) % 2 else 0), grund, f, versatz=8 * n)
        elif f < t + RUTSCHT:
            p = ((f - t) / RUTSCHT) ** 1.25
            w = W0 + (W1 - W0) * p
            x, y = punkt(w, R - 4)
            farbe = grund if schwarz else mischen(grund, BOGEN[n], min(1, p * 1.2))
            schaf(bild, x, min(13, y), farbe, f, geringelt=schwarz and p > 0.55)
        else:
            u = f - t - RUTSCHT
            p = min(1, u / 12)
            x0 = punkt(W1, R - 4)[0]
            x = x0 + (ziel - x0) * p
            hoch = round(3 * math.sin(math.pi * p)) if p < 1 else round(2 * abs(math.sin(f * 0.22 + n))) if f >= STEIGT + 8 + 3 * FLOTT + RUTSCHT + 14 else 0
            schaf(bild, x, 13 - hoch, grund if schwarz else BOGEN[n], f, geringelt=schwarz, versatz=8 * n, froh=hoch > 0)


def flocken(bild, f):
    if f < WAECHST + 14:                                # der Schauer hört gerade auf
        for k in range(8):
            y = (f * 0.6 + 5 * k) % 18
            if f < WAECHST or y > (f - WAECHST) * 1.2:
                bild.setze(6 + 7.5 * k, y, (255, 255, 255))


def extra(bild, f, leer):
    flocken(bild, f)
    regenbogen(bild, f)
    schafe(bild, f)
    wolke(bild)
    for n in range(4):
        platzer(bild, f, STEIGT + 8 + FLOTT * n + RUTSCHT, 38, 12, BOGEN[n] if n < 3 else RINGEL[4], 5, 9)


LETZT = STEIGT + 8 + 3 * FLOTT + RUTSCHT
bilder = szene("kammer", [], [eff("ausruf", LETZT + 4, 12, 50, 2), eff("herz", LETZT + 18, 24, 50, 5)], ende=ENDE, hinten=hinten, extra=extra)
