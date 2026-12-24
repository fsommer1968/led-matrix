"""Die 3 fällt vom Himmel und die 2 und die 1, und alle warten auf die Null, doch ihr Platz bleibt leer. Die Maus sucht und hört es unter dem Schneehaufen schnarchen, sie zieht die verschlafene Null heraus und rollt sie an ihren Platz. Da reißt sie die Augen auf, saust hoch hinauf, und am Himmel platzt das Feuerwerk."""
import math

from szene import szene
from _beiwerk import ausruf
from _form import mal
from _fundstuecke import DREI, ZWEI
from _gestalten import huepft, maus
from _krimskrams import dreh, schneestaub, wegpunkt
from _raffen import gerafft
from _sammelkiste import huegel
from _setzkasten import SCHNEE, feuerblume, nacht
from _stoeberkiste import EINS
from _zutaten import zett

NAME = "null_fehlt"
TITEL = "Wo bleibt die Null?"
MODELL = "Opus 5.6"

STERNE = ((13, 1), (30, 2))
FARBEN = ((255, 90, 120), (90, 210, 255), (120, 240, 120))
NULL = [".yyyyy.", "yyyyyyy", "yywwwyy", "yywwwyy", "yywwwyy", "yywwwyy", "yywwwyy", "yywwwyy", "yyyyyyy", ".yyyyy."]
PLATZ, SX = 37, 54                                      # Mitte des leeren Platzes, Mitte des Schneehaufens
REIN = (4, 20, 36)
WARTET, SUCHT, HORCHT, RAUS, ROLLT, DA, WACH, STEIGT, KNALL, ENDE = 56, 84, 104, 122, 142, 168, 182, 196, 210, 282


def hinten(bild, f, leer):
    nacht(bild, leer, STERNE)


def null(b, x, y, winkel, augen):
    """Die Null mit Gesicht, um ihre Mitte (x, y) gedreht."""
    z = [list(r) for r in NULL]
    if augen == "zu":
        for c in (2, 4):
            z[4][c] = "k"
        z[4][3] = "w"
    else:
        for r in (3, 4):
            for c in (2, 4):
                z[r][c] = "k"
        z[6][3] = "m"
    dreh(b, x, y, ["".join(r) for r in z], {"y": (255, 214, 60), "w": (255, 246, 210), "k": (40, 20, 60), "m": (230, 50, 90)}, winkel)


def extra(bild, f, leer):
    froh = f >= KNALL
    # 3, 2 und 1 hüpfen herein und schauen dann ungeduldig
    for n, (z, x1) in enumerate(((DREI, 5), (ZWEI, 15), (EINS, 25))):
        t = REIN[n]
        if f < t:
            continue
        p = min(1, (f - t) / 18)
        x = x1                                          # sie fallen von oben an ihren Platz und federn nach
        y = 14 * min(1, p / 0.55) ** 2 - 1 if p < 0.55 else 13 - 2 * math.sin(math.pi * (p - 0.55) / 0.45)
        if WARTET <= f < SUCHT and (f // 5) % 3 == n:
            y -= 1
        if froh:
            y -= huepft(f + 4 * n, 1, 9)
        mal(bild, x + 0.5, y, z, {"y": FARBEN[n]})
    # der leere Platz blinkt gestrichelt
    if WARTET - 6 <= f < DA - 8 and (f // 8) % 3 < 2:
        for k in range(16):
            w = 2 * math.pi * k / 16
            if k % 2:
                bild.setze(PLATZ + 3.4 * math.cos(w), 8.5 + 4.6 * math.sin(w), (226, 226, 255))
    # der Schneehaufen mit der schlafenden Null
    if f < DA + 40:
        weg = max(0, (f - RAUS) / 12)
        hoch = 8 if f < RAUS else 8 * (1 - weg)
        if f < RAUS and (f // 14) % 2:
            hoch = 7
        if f >= RAUS and weg < 1.6:
            null(bild, SX, 10.5, math.pi / 2, "zu")
        if hoch > 1:
            huegel(bild, SX - 8, SX + 8, hoch, (200, 212, 246), SCHNEE)
        if f < RAUS:
            zett(bild, f, SX + 1, 3, (255, 230, 120))
        schneestaub(bild, SX, 13, f - RAUS, 6)
    # die Maus sucht, horcht und rollt sie an ihren Platz
    if f < SUCHT - 20:
        mx = None
    elif f < RAUS + 14:                                 # sie kommt von rechts am Haufen vorbei
        mx = wegpunkt(f, ((SUCHT - 20, 68), (SUCHT, 41), (HORCHT, 41)))
    else:
        mx = wegpunkt(f, ((ROLLT, 61), (DA, 46), (WACH, 48)))
    nx = wegpunkt(f, ((ROLLT, SX), (DA, PLATZ)))
    if RAUS + 19 <= f < STEIGT:
        p = (SX - nx) / (SX - PLATZ)
        w = math.pi / 2 - p * 2.5 * math.pi             # beim Rollen bleibt sie immer über dem Schnee
        null(bild, nx, 13.4 - 5 * max(abs(math.cos(w)), 0.7 + 0.25 * abs(math.sin(2 * w))), w, "zu" if f < WACH else "auf")
    if mx is not None:
        hop = huepft(f, 2, 8) if RAUS - 14 <= f < RAUS else (f // 6) % 2 if froh else (f // 4) % 2 if ROLLT <= f < DA else 0
        my = 13 - hop
        if RAUS + 14 <= f < ROLLT:                      # sie springt über die liegende Null auf die andere Seite
            p = min(1, (f - RAUS - 14) / (ROLLT - RAUS - 16))
            mx, my = 41 + 20 * p, 13 - 9 * math.sin(math.pi * p) ** 0.45
        maus(bild, mx, my, f, links=f < SUCHT + 6 or ROLLT - 2 <= f, schal=(255, 150, 60))
    if HORCHT <= f < RAUS - 4:
        ausruf(bild, 41, 2)
    # die Null saust hinauf und platzt
    if STEIGT <= f < KNALL:
        p = ((f - STEIGT) / (KNALL - STEIGT)) ** 1.6     # sie saust oben aus dem Bild hinaus
        null(bild, PLATZ, 8.5 - 18 * p, 0, "auf")
        for k, c in enumerate(((255, 214, 60), (255, 150, 40), (230, 80, 50))):
            y = round(13.5 - 18 * p) + k
            if 0 <= y < 14:
                bild.rechteck(PLATZ - 1 + (f // 2 + k) % 2, y, 2, 1, c)
    if froh:
        u = f - KNALL
        for k, (t, x, c) in enumerate(((0, 37, (255, 90, 170)), (13, 58, (255, 214, 60)), (24, 47, (90, 220, 255)), (36, 38, (120, 240, 120)), (45, 57, (255, 170, 60)))):
            feuerblume(bild, u - t, x, 3, c, 4, 28)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 210)
