"""Das Kind wirft einen Schneeball nach dem anderen, und das Rentier fängt jeden geschickt mit seinem Geweih auf. Am Ende ist das Geweih so dicht verschneit, dass es aussieht wie eine kleine weiße Baumkrone, und ein Rotkehlchen fliegt herbei und setzt sich mitten hinein."""
import math

from szene import P, R, L, eff, fig, gestalt, szene
from _winterbild import winterhimmel

NAME = "geweihfang"
TITEL = "Geweih voll Schnee"
MODELL = "Opus 5.5"

WEISS, GEWEIH = (255, 255, 255), (225, 190, 130)
KX, RX = 6, 40                                      # linke Kanten von Kind und Rentier
STIEL = RX + 2                                      # Spalte, in der das Geweih auf dem Kopf sitzt
# Rentier nach links schauend, ohne Geweih: Kopf (Zeilen 5–6) und Rumpf (ab Zeile 7)
KOPF = [".bbb", "dbcb"]
RUMPF = ["..bb......e", "..ffbbbbbbe", "..gbbbbbbb.", "..b.b..b.b.", "..b.b..b.b.", "..b.b..b.b."]
FARBEN = gestalt("rentier")[1]
GEZWEIG = [".a.a.a.", "a..a..a", ".a.a.a.", "..aaa..", "...a..."]   # Geweih, Zeilen 0–4, Mitte über STIEL
KRONE = [".wwwww.", "wwwwwww", "wwwwwww", "..www.."]               # ganz verschneit
# welche Teile der Krone jeder gefangene Ball füllt (Spalte, Zeile relativ zur linken oberen Ecke)
BATZEN = [[(0, 1), (1, 0), (1, 1), (0, 2), (1, 2)],
          [(6, 1), (5, 0), (5, 1), (6, 2), (5, 2)],
          [(2, 2), (3, 2), (4, 2), (2, 3), (3, 3), (4, 3)],
          [(2, 1), (3, 1), (4, 1)],
          [(2, 0), (3, 0), (4, 0)]]
WURF = [22, 50, 78, 106, 134]                       # Bild, in dem der Ball die Hand verlässt
FLUG = 16
ZIEL = [(-3, 1), (2, 1), (-1, 2), (-1, 1), (-1, 0)]  # linke obere Ecke des Balls beim Auftreffen (relativ zum Stiel)
VOGEL_DA, FERTIG = 186, WURF[-1] + FLUG
ROTKEHLCHEN = {"r": (62, 42, 8), "o": (255, 85, 0)}
SITZT = ["rr.", "orr"]                              # klein, in der Krone
FLATTERT = [[".rr.", "orrr"], ["orrr", ".rr."]]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=False, boden=13)


def kind(f):
    """Haltung des werfenden Kindes."""
    if f >= VOGEL_DA + 12:
        return "jubelt" if (f // 8) % 2 else "steht"
    for t in WURF:
        u = f - t
        if -16 <= u < -10:
            return "duckt"                               # Schnee aufnehmen
        if -8 <= u < 0:
            return "ausholen"
        if 0 <= u < 6:
            return "wurf"
    return "steht"


def extra(bild, f, leer):
    haltung = kind(f)
    zeilen, farben = gestalt("knirps_rot", haltung)
    bild.figur(KX, 13 - len(zeilen), zeilen, farben)
    gefangen = sum(1 for t in WURF if f >= t + FLUG)
    neigt = -1 if any(0 <= f - t - FLUG + 2 < 5 for t in WURF) else 0   # fängt mit dem Kopf voran
    bild.figur(RX, 7, RUMPF, FARBEN)
    bild.figur(RX + neigt, 5, KOPF, FARBEN)
    links = STIEL - 3 + neigt
    bild.figur(links, 0, GEZWEIG, {"a": GEWEIH})
    for i in range(gefangen):
        for dx, dy in BATZEN[i]:
            bild.setze(links + dx, dy, WEISS)
    for i, t in enumerate(WURF):                        # fliegender Ball und kleiner Spritzer
        u = f - t
        zx, zy = STIEL + ZIEL[i][0], ZIEL[i][1]
        if 0 <= u < FLUG:
            p = u / FLUG
            x, y = KX + 8 + (zx - KX - 8) * p, 6 + (zy - 6) * p - 5 * math.sin(math.pi * p)
            bild.rechteck(round(x), round(y), 2, 2, WEISS)
        elif FLUG <= u < FLUG + 5:
            r = 2 + (u - FLUG) // 2
            for dx, dy in ((-r, -1), (r, -1), (-r + 1, -2), (r - 1, -2)):
                bild.setze(zx + dx + neigt, zy + dy, WEISS)
    # Rotkehlchen fliegt von rechts oben herbei und setzt sich in die Krone
    if FERTIG + 20 <= f < VOGEL_DA:
        p = (f - FERTIG - 20) / (VOGEL_DA - FERTIG - 20)
        x, y = 66 + (STIEL - 1 - 66) * p, 2 - p + 2 * math.sin(math.pi * p)
        bild.figur(round(x), round(y), FLATTERT[(f // 3) % 2], ROTKEHLCHEN)
    elif f >= VOGEL_DA:
        bild.figur(STIEL - 1 + neigt, 1, SITZT, ROTKEHLCHEN)


bilder = szene("kammer", [],
    [eff("note", VOGEL_DA + 6, 18, 49, 3), eff("note", VOGEL_DA + 30, 18, 50, 3),
     eff("herz", VOGEL_DA + 14, 40, 22, 3)],
    ende=240, extra=extra, hinten=hinten)
