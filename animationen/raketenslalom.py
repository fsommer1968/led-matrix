"""Die Rentiere ziehen den leeren Schlitten heim und geraten mitten ins Silvesterfeuerwerk, also weichen sie den Raketen im Zickzack aus. Die letzte Rakete platzt direkt hinter ihnen und zieht ihnen wie ein bunter Schweif hinterher."""
import math

from szene import blume, eff, gestalt, szene
from _winterbild import winterhimmel

NAME = "raketenslalom"
TITEL = "Raketenslalom"
MODELL = "Opus 5.5"

TF = {"a": (225, 190, 130), "b": (100, 50, 16), "n": (255, 0, 0), "g": (255, 190, 0), "k": (10, 10, 20)}
RENTIER = [["......a.a.", ".......a..", ".......bkn", "bbbbbgbbb.", ".bbbbbbb..", "b.b...b.b."],
           ["......a.a.", ".......a..", ".......bkn", "bbbbbgbbb.", ".bbbbbbb..", "..bb..bb.."]]
SCHLITTEN = gestalt("schlitten")
LEINE, FUNKE = (255, 190, 0), (255, 230, 120)
BUNT = [(255, 0, 160), (0, 200, 255), (120, 255, 80), (255, 210, 0)]
TEMPO, LOS = 0.5, 20                                # Bildpunkte je Bild; ab hier fliegt das Gespann herein
# Spur: (x, obere Zeile) – hoch, runter unter der ersten Rakete durch, wieder hoch über die zweite
SPUR = [(-40, 1), (20, 1), (30, 7), (42, 7), (52, 1), (120, 1)]
# Raketen: (x, Bild des Platzens, Zeile des Platzens)
RAKETEN = [(31, 76, 3, BUNT[0]), (52, 112, 10, BUNT[1])]
SCHWEIF = 164                                       # da platzt die letzte Rakete hinter dem Schlitten


def spur(x):
    for (x0, y0), (x1, y1) in zip(SPUR, SPUR[1:]):
        if x <= x1:
            p = max(0, (x - x0) / (x1 - x0))
            return y0 + (y1 - y0) * (p * p * (3 - 2 * p))
    return SPUR[-1][1]


def vorne(f):
    """Rechte Kante des Leittiers."""
    return -2 + (f - LOS) * TEMPO


def rakete(bild, f, x, t, y, farbe):
    u = f - (t - 12)
    if 0 <= u < 12:
        ry = round(13 - (13 - y) * u / 11)
        bild.setze(x, ry, FUNKE)
        if u % 2:
            bild.setze(x, ry + 1, (255, 110, 0))
    blume(bild, f, t, x, y, farbe, 4)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=14)


def extra(bild, f, leer):
    for x, t, y, farbe in RAKETEN:
        rakete(bild, f, x, t, y, farbe)
    for t, x in ((30, 56), (200, 20), (222, 44)):       # Feuerwerk in der Ferne
        blume(bild, f, t, x, 3, BUNT[t % 4], 2)
    if f < LOS:
        return
    v = vorne(f)
    teile = [(v - 10, RENTIER[(f // 4) % 2], TF, 0), (v - 21, RENTIER[(f // 4 + 1) % 2], TF, 0),
             (v - 34, *SCHLITTEN, 1)]
    lage = []
    for x0, zeilen, farben, dy in teile:
        x0 = math.floor(x0)
        y0 = round(spur(x0 + 5)) + dy
        lage.append((x0, y0))
        bild.figur(x0, y0, zeilen, farben)
    for (xa, ya), (xb, yb) in zip(lage[1:], lage):      # Leinen zwischen Schlitten und Rentieren
        bild.linie(xa + 9, ya + 3, xb, yb + 3, LEINE)
    sx, sy = lage[2]
    t = SCHWEIF - 12                                    # die letzte Rakete steigt hinter dem Schlitten auf
    if t <= f < SCHWEIF:
        rx = round(vorne(SCHWEIF) - 36)
        bild.setze(rx, round(13 - (13 - sy - 2) * (f - t) / 11), FUNKE)
    elif f >= SCHWEIF:                                  # bunter Schweif zieht hinterher
        u = f - SCHWEIF
        lang = min(18, 4 + u // 2)
        hell = 1 if u < 40 else max(0.3, 1 - (u - 40) / 30)
        for k in range(1, lang):
            for reihe in (0, 1):
                if (k + reihe + f // 2) % 3:
                    farbe = BUNT[(k + 2 * reihe + f // 3) % 4]
                    welle = round(1.2 * math.sin(k * 0.8 + f / 3 + reihe * 2))
                    bild.setze(sx - k, sy + 1 + 2 * reihe + welle, tuple(round(c * hell) for c in farbe))
        if u < 8:                                       # Knall direkt hinter dem Schlitten
            for w in range(8):
                r = 1 + u // 2
                bild.setze(sx - 2 + r * math.cos(w * math.pi / 4), sy + 2 + r * math.sin(w * math.pi / 4), (255, 255, 255))


bilder = szene("kammer", [],
    [eff("ausruf", 64, 14, 18, 0), eff("ausruf", 98, 14, 44, 8)],
    ende=240, hinten=hinten, extra=extra)
