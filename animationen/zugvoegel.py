"""Drei kleine Vögel zittern im Schnee und wollen in den Süden, sie flattern los, doch der Wind bläst sie zurück. Da kommt der Zug, sie steigen ein, jeder schaut aus einem Fenster, und draußen wird aus dem Schnee ein Strand mit Palme und Sonne."""
import math

from basis import mischen
from szene import eff, szene
from _buehne import scheibe, weich
from _form import mal
from _gestalten import wurf
from _stell import zu

NAME = "zugvoegel"
TITEL = "Die Zugvögel"
MODELL = "Opus 5.6"

KALT, WARM = (52, 78, 150), (70, 190, 255)
SCHNEE, SAND = (232, 238, 252), (255, 214, 110)
ROT, ROT_H, SCHWARZ, GOLD = (225, 45, 55), (255, 130, 110), (30, 30, 50), (255, 210, 70)
VOGEL = [".bbb..", "bbkboo", "bbbbb.", ".www..", ".o.o.."]
FARBEN = [(40, 130, 255), (255, 95, 60), (60, 200, 90)]
PLATZ = [8, 17, 26]                                     # wo die Vögel im Schnee sitzen
FLATTERT, ZURUECK, KOMMT, HAELT, STEIGT, FAEHRT, WECHSEL, WARMDA, STEHT, RAUS, FORT, ABEND, ENDE = 18, 40, 46, 66, 68, 94, 100, 122, 144, 146, 174, 208, 228
ZUG = 31                                                # Mitte des Zuges, wenn er steht


def lage(f):
    """0 = Winter, 1 = Süden; zum Schluss geht die Sonne unter, und die Runde beginnt wieder im Winter."""
    return weich(f, WECHSEL, WARMDA) * (1 - weich(f, ABEND, ENDE))


def strecke(f):
    """Wie weit die Landschaft schon vorbeigezogen ist."""
    if f < FAEHRT:
        return 0
    if f < FAEHRT + 16:
        return (f - FAEHRT) ** 2 / 26
    s = 9.8 + 1.95 * (f - FAEHRT - 16)
    if f < STEHT - 16:
        return s
    u = min(16, f - STEHT + 16)
    return 9.8 + 1.95 * (STEHT - 32 - FAEHRT) + 1.95 * (u - u * u / 32)


def hinten(bild, f, leer):
    p = lage(f)
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, mischen(KALT, WARM, p))
        b.rechteck(0, 14, 64, 2, mischen(SCHNEE, SAND, p))
    w = strecke(f)
    ende = strecke(STEHT)
    for x0 in (52,):                                 # Tannen im Schnee ziehen vorbei
        x = round(x0 - w)
        if -6 < x < 70:
            for k in range(8):
                bild.rechteck(x - (k // 3 + k % 3), 6 + k, 2 * (k // 3 + k % 3) + 1, 1, (20, 130, 70) if k % 3 else (240, 246, 255))
    for x0 in (56,):                                 # und dann Palmen
        x = round(x0 + ende - w)
        if -8 < x < 72 and x0 + ende > 100:
            for k in range(9):
                bild.setze(x + (1 if k < 4 else 0), 5 + k, (200, 130, 70))
            for dx, dy in ((-1, 4), (-2, 3), (-3, 3), (-4, 4), (-5, 5), (2, 4), (3, 3), (4, 3), (5, 4), (6, 5), (0, 3), (1, 3), (1, 2), (-1, 2), (3, 2)):
                bild.setze(x + dx, dy, (30, 185, 80))
    if p > 0:                                           # die Sonne geht auf
        scheibe(bild, 38, 12 - 9 * p, 2.6, (255, 240, 120))


def vogel(bild, x, y, n, f, links=False, schlaegt=False, brille=False, oben=5):
    z = list(VOGEL)
    if zu(f, 44, 8 + 9 * n):
        z[1] = z[1].replace("k", "b")
    if schlaegt and (f // 2) % 2:
        z[4] = "......"
    mal(bild, x, y - (5 - oben), z[:oben], {"b": FARBEN[n], "k": (10, 10, 25), "o": (255, 200, 50), "w": (255, 255, 255)}, links)
    if schlaegt:
        s = 1 if links else -1
        bild.rechteck(round(x) - 2, round(y) - (6 if (f // 2) % 2 else 2), 3, 2, tuple(min(255, c + 70) for c in FARBEN[n]))
    if brille:
        s = -1 if links else 1
        bild.rechteck(round(x) - (2 if links else 0), round(y) - 3, 3, 1, (15, 15, 35))


def zugort(f):
    if f < KOMMT or f >= FORT + 24:
        return None
    if f >= FORT:                                       # der Zug fährt weiter
        return ZUG + 72 * ((f - FORT) / 24) ** 1.6
    return ZUG - 66 * (1 - weich(f, KOMMT, HAELT))


def zug(bild, f):
    x = zugort(f)
    if x is None:
        return
    x = round(x)
    ruckelt = 1 if (KOMMT < f < HAELT - 6 or FAEHRT + 8 < f < STEHT - 6) and (f // 5) % 2 else 0
    y = -ruckelt
    # der Wagen mit drei Fenstern
    bild.rechteck(x - 28, 4 + y, 34, 1, (255, 255, 255) if f < WARMDA else ROT_H)
    bild.rechteck(x - 27, 5 + y, 32, 7, ROT)
    bild.rechteck(x - 27, 11 + y, 32, 1, GOLD)
    for k in range(3):
        bild.rechteck(x - 25 + 10 * k, 5 + y, 8, 5, (255, 236, 170))
    # die Lok
    bild.rechteck(x + 5, 10 + y, 3, 1, SCHWARZ)
    bild.rechteck(x + 8, 3 + y, 7, 9, (40, 90, 200))
    bild.rechteck(x + 7, 2 + y, 9, 1, (255, 255, 255) if f < WARMDA else (120, 170, 255))
    bild.rechteck(x + 10, 4 + y, 3, 3, (255, 236, 170))
    bild.rechteck(x + 15, 6 + y, 11, 6, (40, 90, 200))
    bild.rechteck(x + 21, 2 + y, 3, 4, SCHWARZ)
    bild.rechteck(x + 20, 2 + y, 5, 1, GOLD)
    bild.rechteck(x + 26, 8 + y, 1, 2, GOLD)
    for rx in (-23, -15, -3, 10, 17, 23):   # Räder
        bild.rechteck(x + rx - 1, 12, 3, 2, SCHWARZ)
        bild.setze(x + rx + ((f // 3) % 2 if ruckelt or KOMMT < f < HAELT or f >= FORT else 0), 12, (190, 195, 215))
    for k in range(2):                                  # Dampf
        u = (f + 12 * k) % 24
        if f < HAELT or FAEHRT - 6 < f < STEHT or f >= FORT:
            scheibe(bild, x + 22 - u * 0.9, max(0, 1.5 - u * 0.1), 0.8 + u * 0.05, (240, 244, 255))


def voegel(bild, f):
    zx = zugort(f) if f < FORT else ZUG
    for n in range(3):
        t = STEIGT + 7 * n
        if f < FLATTERT:                                # sie zittern
            vogel(bild, PLATZ[n] + ((f // 2) % 2 if (f + 5 * n) % 24 < 15 else 0), 13, n, f)
        elif f < ZURUECK:                               # hinauf – und der Wind bläst sie zurück
            p = math.sin(math.pi * (f - FLATTERT) / (ZURUECK - FLATTERT))
            vogel(bild, PLATZ[n] + 16 * p, 13 - 7 * p, n, f, schlaegt=True)
        elif f < t:
            hoch = 1 if f >= HAELT - 8 and (f // 4 + n) % 2 else 0
            if KOMMT + 6 <= f:                          # vor dem Zug stehen sie im Schnee
                vogel(bild, PLATZ[n], 14 - hoch, n, f)
            else:
                vogel(bild, PLATZ[n], 13, n, f, links=False)
        else:
            fx = zx - 21 + 10 * n
            r = RAUS + 7 * n
            if f < t + 10:                              # hopp, ins Fenster
                x, y = wurf((f - t) / 10, PLATZ[n], 14, fx, 9, 3)
                vogel(bild, x, y, n, f, schlaegt=True)
            elif f < r:
                nickt = 1 if (f // 9 + n) % 2 and f >= FAEHRT else 0
                vogel(bild, round(fx), 11 - (0 if nickt else 1), n, f, oben=4 if nickt else 5)
                y = 0
                bild.rechteck(round(zx) - 25 + 10 * n, 10, 8, 1, ROT)
            else:                                       # und hinaus in die Sonne
                p = min(1, (f - r) / 12)
                x, y = wurf(p, fx, 10, PLATZ[n] + 1, 14, 3)
                hoch = round(1.6 * abs(math.sin(f * 0.25 + n))) if p >= 1 else 0
                vogel(bild, x, y - hoch, n, f, schlaegt=p < 1, brille=p >= 1)


def wind(bild, f):
    if FLATTERT + 6 <= f < ZURUECK + 6:
        for k in range(4):
            x = 62 - ((f - FLATTERT) * 2.6 + 17 * k) % 66
            bild.rechteck(round(x), 2 + 3 * k, 6, 1, (225, 235, 255))


def extra(bild, f, leer):
    zug(bild, f)
    voegel(bild, f)
    wind(bild, f)


bilder = szene("kammer", [], [eff("ausruf", KOMMT - 6, 14, 32, 2), eff("herz", FORT + 22, 26, 17, 4)], ende=ENDE, hinten=hinten, extra=extra)
