"""Die kleine Spinne hängt staunend an ihrem Faden und schaut dem Feuerwerk zu, dann spinnt sie es Strahl für Strahl und Ring für Ring nach. Erst sieht ihr Netz grau aus, doch der Raureif lässt es genauso bunt glitzern wie das Feuerwerk am Himmel."""
import math

from szene import eff, szene
from _pfad import pfad
from basis import mischen

NAME = "netzfeuerwerk"
TITEL = "Das Netzfeuerwerk"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN, HOLZ, HOLZHELL = (5, 7, 38), (235, 241, 255), (118, 134, 192), (112, 60, 20), (150, 88, 34)
FADEN, REIF, WEISS = (112, 122, 160), (225, 240, 255), (255, 255, 255)
SF = {"v": (176, 92, 255), "b": (120, 50, 210), "w": WEISS, "k": (10, 8, 24), "r": (255, 90, 150)}
SPINNE = (["b.b...b.b", ".bvvvvvb.", "bvwwvwwvb", ".vwwvwwv.", "bvvvrvvvb", ".bvvvvvb.", "b.b...b.b"],
          [".b.b.b.b.", "b.vvvvv.b", ".vwwvwwv.", "bvwwvwwvb", ".vvvrvvv.", "b.vvvvv.b", ".b.b.b.b."])
FX, WX, CY = 13, 48, 6                                  # Mitte des Feuerwerks und des Netzes
INNEN = [(-5, 0), (-3, -2), (0, -3), (3, -2), (5, 0), (3, 2), (0, 3), (-3, 2)]
AUSSEN = [(-9, 0), (-6, -4), (0, -6), (6, -4), (9, 0), (6, 4), (0, 6), (-6, 4)]
RINGE = (INNEN, AUSSEN)
STRAHL, BUNT = (255, 200, 0), ((255, 40, 130), (0, 200, 255))
HANG = (30, 6)                                          # ihr Platz am Faden
STAUNT, HIN, SPINNT, JE, RING, JR, FERTIG, FROST, BUNTAB, ENDE = 14, 44, 56, 10, 98, 23, 144, 162, 180, 238
KNALLE = (8, 60, 104, 182, 212)


def strecke(a, e):
    """Alle Punkte einer Linie zwischen zwei Punkten."""
    n = max(abs(e[0] - a[0]), abs(e[1] - a[1]), 1)
    return [(round(a[0] + (e[0] - a[0]) * j / n), round(a[1] + (e[1] - a[1]) * j / n)) for j in range(n + 1)]


FAEDEN = [[p for p in strecke(AUSSEN[k], (0, 0))[:-1] + strecke((0, 0), AUSSEN[k + 4]) if abs(p[0]) != 1] for k in range(4)]
FAEDEN[0] = [(x, 0) for x in range(-9, 10)]
KREISE = [sum((strecke(r[k], r[(k + 1) % 8])[:-1] for k in range(8)), []) for r in RINGE]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
        for x in (37, 58):                              # zwei Zaunpfähle mit Schneehauben
            b.rechteck(x, 2, 2, 12, HOLZ)
            b.rechteck(x, 2, 1, 12, HOLZHELL)
            b.rechteck(x - 1, 1, 4, 1, SCHNEE)


def feuerwerk(bild, f):
    """Goldene Strahlen und zwei bunte Ringe – genau so, wie nachher das Netz aussieht."""
    for t in KNALLE:
        u = f - t
        if -10 <= u < 0:
            y = 13 - (13 - CY) * (u + 10) / 10
            bild.setze(FX, y, (255, 240, 180))
            bild.setze(FX, y + 1, (255, 140, 0))
        elif 0 <= u < 38:
            weit = min(1, 0.15 + u * 0.09)
            hell = 1 if u < 26 else 0.55 if u < 32 else 0.25
            for faden in FAEDEN:
                for dx, dy in faden:
                    if max(abs(dx) / 9, abs(dy) / 6) <= weit:
                        bild.setze(FX + dx, CY + dy, mischen(HIMMEL, STRAHL, hell))
            for i, ring in enumerate(KREISE):
                if weit >= (0.6, 1)[i]:
                    for j, (dx, dy) in enumerate(ring):
                        c = WEISS if (j * 5 + f // 6) % 9 == 0 else BUNT[i]
                        bild.setze(FX + dx, CY + dy, mischen(HIMMEL, c, hell))
            bild.setze(FX, CY, WEISS)


def netz(bild, f):
    """So viel, wie sie schon gesponnen hat; liefert die Stelle, an der sie gerade spinnt."""
    stelle = None
    for s, faden in enumerate(FAEDEN):                  # vier Fäden quer durch die Mitte
        n = round((f - SPINNT - s * JE) / JE * len(faden))
        punkte = faden if s % 2 == 0 else faden[::-1]
        for dx, dy in punkte[:max(0, n)]:
            bild.setze(WX + dx, CY + dy, farbe(f, WX + dx, 0, None))
        if 0 < n < len(faden):
            stelle = WX + punkte[n][0], CY + punkte[n][1]
    for i, ring in enumerate(KREISE):                   # zwei Ringe von innen nach außen
        n = round((f - RING - i * JR) / JR * len(ring))
        for j, (dx, dy) in enumerate(ring[:max(0, n)]):
            bild.setze(WX + dx, CY + dy, farbe(f, WX + dx, j, i))
        if 0 <= n < len(ring):
            stelle = WX + ring[n][0], CY + ring[n][1]
    if f >= BUNTAB:
        bild.setze(WX, CY, WEISS)
    return stelle


def farbe(f, x, j, ring):
    if f < FROST + (x - 38) * 0.5:
        return FADEN
    if f < BUNTAB:
        return REIF
    if ring is None:
        return STRAHL
    return WEISS if (j * 5 + f // 6) % 9 == 0 else BUNT[ring]


def spinne(bild, x, y, schritt, blick, froh=False):
    x0, y0 = round(x) - 4, round(y) - 3
    bild.figur(x0, y0, SPINNE[schritt], SF)
    for ax in (2, 5):                                   # die Augen schauen mit
        if froh:                                        # vor Freude zugekniffen
            bild.rechteck(x0 + ax, y0 + 2, 2, 1, SF["v"])
            bild.rechteck(x0 + ax, y0 + 3, 2, 1, SF["k"])
        else:
            bild.setze(x0 + ax + (0 if blick < 0 else 1), y0 + 3, SF["k"])


def extra(bild, f, leer):
    feuerwerk(bild, f)
    stelle = netz(bild, f)
    if f < HIN or f >= FERTIG + 14:                     # hängt an ihrem Faden und schaut
        schaukelt = math.sin(f * 0.12)
        x, y = HANG[0] + schaukelt, HANG[1] + (1 if f >= BUNTAB and (f // 6) % 2 else 0)
        bild.linie(HANG[0], 0, round(x), round(y) - 3, FADEN)
        spinne(bild, x, y, 0, -1 if f < HIN or (f // 24) % 2 else 1, froh=f >= BUNTAB and (f // 12) % 3 == 0)
    elif f < SPINNT:                                    # läuft hinüber
        p = (f - HIN) / (SPINNT - HIN)
        z = WX - 9, CY
        spinne(bild, HANG[0] + (z[0] - HANG[0]) * p, HANG[1] + (z[1] - HANG[1]) * p - 2 * math.sin(p * math.pi), (f // 2) % 2, 1)
    elif f < FERTIG:
        if stelle:
            spinne(bild, stelle[0], min(10, max(3, stelle[1])), (f // 2) % 2, 1 if (f // 10) % 2 else -1)
    else:                                               # und wieder zurück an ihren Platz
        p = (f - FERTIG) / 14
        z = WX - 9, CY
        spinne(bild, z[0] + (HANG[0] - z[0]) * p, z[1] + (HANG[1] - z[1]) * p - 2 * math.sin(p * math.pi), (f // 2) % 2, -1)
    if FROST - 6 <= f < BUNTAB + 6:                     # der kalte Hauch mit Schneekristallen
        for k in range(9):
            x = 26 + (f - FROST + 6) * 1.6 - k * 2.3
            y = (k * 5 + 2) % 13
            if 34 < x < 63:
                bild.setze(x, y + round(math.sin(f * 0.3 + k)), WEISS)


bilder = szene("kammer", [], [eff("ausruf", STAUNT, 14, 24, 1)], ende=ENDE, hinten=hinten, extra=extra)
