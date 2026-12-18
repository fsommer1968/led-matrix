"""Der Wichtel setzt sich auf den großen Zeiger der Turmuhr und fährt Minute für Minute nach oben. Um Mitternacht thront er ganz oben mitten im Feuerwerk, dann rückt der Zeiger weiter, und er rutscht wie auf einer Rutsche hinunter."""
import math

from szene import P, R, L, blume, eff, fig, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "zeigerfahrt"
TITEL = "Mit dem Zeiger nach oben"
MODELL = "Opus 5.5"

CX, CY, LANG = 32, 9, 5                             # Uhrmitte und Länge des großen Zeigers
AUF, TICK, TAKT = 34, 42, 7                         # aufgesprungen, erster Ruck, Bilder je Minute
OBEN = TICK + 15 * TAKT                             # Mitternacht
WEITER, RUTSCH, HOPS, UNTEN = 186, 196, 212, 222
TURM, SIMS, BLATT, ZEIGER = (40, 40, 62), (235, 240, 255), (200, 185, 120), (25, 25, 40)
WICHTEL = {"r": (255, 0, 0), "h": (214, 173, 143), "a": (50, 25, 10), "g": (0, 170, 0), "b": (150, 0, 20)}
SITZT = ["..r..", ".rrr.", ".hah.", ".ggg.", ".b.b."]
JUBELT = ["g.r.g", "grrrg", ".hah.", ".ggg.", ".b.b."]
GEHT = ["..r..", ".rrr.", ".hah.", ".ggg.", "..b.."]
FEUER = [(OBEN, 12, 4, (255, 40, 60)), (OBEN + 8, 52, 4, (255, 210, 0)), (OBEN + 16, 8, 8, (0, 200, 255)),
         (OBEN + 22, 56, 7, (60, 255, 60)), (OBEN + 30, 14, 3, (255, 0, 160))]


def minute(f):
    """Stellung des großen Zeigers: Viertel vor zwölf, dann ruckweise hinauf, nach dem Feuerwerk rasch weiter."""
    if f < TICK:
        return 45
    if f < OBEN:
        return 45 + (f - TICK) // TAKT + 1
    if f < WEITER:
        return 60
    return 60 + min(10, (f - WEITER) // 2 + 1)


def punkt(m, d):
    w = m * math.pi / 30
    return CX + d * math.sin(w), CY - d * math.cos(w)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        b.rechteck(24, 3, 17, 13, TURM)                 # Turm mit verschneitem Sims
        b.rechteck(23, 3, 19, 1, SIMS)
        b.kreis(CX, CY, 5, BLATT)
        for m in (0, 15, 30, 45):                       # Striche für 12, 3, 6 und 9
            x, y = punkt(m, 4)
            b.setze(round(x), round(y), ZEIGER)
        b.linie(CX, CY, CX, CY - 3, ZEIGER)             # kleiner Zeiger steht fast auf zwölf


def extra(bild, f, leer):
    m = minute(f)
    tx, ty = punkt(m, LANG)
    bild.linie(CX, CY, round(tx), round(ty), ZEIGER)
    if f < AUF - 10:                                    # kommt über die Dächer heran
        x, y = -6 + (f / (AUF - 10)) * 24, 13
        zeilen = GEHT if (f // 4) % 2 else SITZT
    elif f < AUF:                                       # Satz auf die Zeigerspitze
        p = (f - AUF + 10) / 10
        x, y = 18 + (tx - 18) * p, 13 + (ty - 13) * p - 5 * math.sin(math.pi * p)
        zeilen = SITZT
    elif f < RUTSCH:                                    # fährt mit dem Zeiger
        x, y = tx, ty
        zeilen = JUBELT if OBEN <= f < WEITER and (f // 6) % 2 else SITZT
    elif f < HOPS:                                      # rutscht den schrägen Zeiger hinab
        p = (f - RUTSCH) / (HOPS - RUTSCH)
        x, y = punkt(m, LANG - 4 * p * p)
        zeilen = JUBELT
    elif f < UNTEN:                                     # und hüpft von der Uhr herunter
        p = (f - HOPS) / (UNTEN - HOPS)
        sx, sy = punkt(m, 1)
        x, y = sx + (14 - sx) * p, sy + (13 - sy) * p - 4 * math.sin(math.pi * p)
        zeilen = SITZT
    else:
        x, y = 14, 13
        zeilen = JUBELT if (f // 6) % 2 else SITZT
    bild.figur(round(x) - 2, round(y) - 4, zeilen, WICHTEL)
    for t, fx, fy, farbe in FEUER:                      # Raketen steigen auf und blühen am Himmel
        if t - 10 <= f < t:
            bild.setze(fx, fy + (t - f), (255, 220, 160))
        blume(bild, f, t, fx, fy, farbe, r=4)


bilder = szene("kammer", [],
    [eff("stern", OBEN, 10, CX + 5, 1), eff("herz", UNTEN + 2, 20, 18, 5)],
    ende=240, extra=extra, hinten=hinten)
