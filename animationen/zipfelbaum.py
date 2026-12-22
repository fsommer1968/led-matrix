"""Der Wichtel mit der grünen Zipfelmütze ist eingeschlafen, da halten zwei Mäuse seine Mütze für einen Christbaum und schmücken sie mit Kugeln und einem Stern. Als er aufwacht, erstarren sie vor Schreck, doch er lacht, und die ganze Mütze leuchtet."""
import math

from szene import eff, schnarchen, szene
from _pfad import pfad

NAME = "zipfelbaum"
TITEL = "Der Zipfelmützenbaum"
MODELL = "Opus 5.6"

WAND, BODEN, DIELE = (74, 24, 40), (140, 72, 18), (76, 36, 8)
GRUEN, HELL, REIF, PELZ = (0, 150, 50), (40, 205, 80), (0, 100, 36), (245, 248, 255)
WF = {"h": (225, 178, 146), "k": (30, 14, 10), "n": (255, 110, 90), "b": (235, 238, 250), "m": (170, 0, 30), "r": (245, 120, 105)}
JACKE = (220, 20, 40)
MF = {"b": (165, 165, 182), "a": (255, 120, 160), "k": (10, 10, 20), "n": (255, 60, 110)}
MAUS = [[".aa.aa.", ".abbab.", "bbbbkbn", "bbbbbb.", ".b..b.."], [".aa.aa.", ".abbab.", "bbbbkbn", "bbbbbb.", "..bb..."]]
STARR = [".aa.aa.", ".abbab.", ".bkbkb.", ".bbnbb.", "bbbbbbb"]                    # von vorn, große Augen
GESICHT = {"schlaeft": ["hhhhhhhhh", "hkkhhhkkh", "hhhhnhhhh", ".bbbbbbb."],
           "wach": ["hkkhhhkkh", "hkkhhhkkh", "hhhhnhhhh", ".bbbbbbb."],
           "lacht": ["hkkhhhkkh", "hrrhnhrrh", "hbmmmmmbh", ".bbmmmbb."]}
MX, SPITZE = 32, 2                                      # Mitte des Wichtels, oberste Zeile der Mütze
KUGELN = ((56, -2, 4, (255, 30, 50)), (78, 1, 5, (255, 200, 0)), (100, -4, 7, (80, 150, 255)), (122, 3, 7, (255, 90, 190)))       # Bild, Versatz, Zeile, Farbe
STERN_T, WACHT, LACHT, LEUCHTET, ENDE = 144, 164, 182, 192, 240


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, BODEN)
        b.rechteck(0, 15, 64, 1, DIELE)


def muetze(bild, f):
    """Die Mütze: ein Kegel in drei Stufen, wie ein Bäumchen."""
    leuchtet = f >= LEUCHTET
    for y in range(SPITZE, 10):
        k = y - SPITZE
        halb = (0, 1, 2, 2, 3, 4, 4, 5)[k]
        bild.rechteck(MX - halb, y, 2 * halb + 1, 1, HELL if leuchtet and (f // 8) % 2 else GRUEN)
        if k in (2, 4, 6):
            bild.rechteck(MX + halb - 1, y, 2, 1, REIF)
    bild.rechteck(MX - 5, 9, 11, 1, PELZ)
    for n, (t, dx, y, farbe) in enumerate(KUGELN):
        if f >= t:
            an = not leuchtet or (f // 6 + n) % 3
            bild.rechteck(MX + dx, y, 2, 2, farbe if an else PELZ)
    if f >= STERN_T:
        for dx, dy in ((0, 0), (-1, 0), (1, 0), (0, -1), (0, 1)):
            bild.setze(MX + dx, SPITZE - 1 + dy, (255, 255, 200) if dx == dy == 0 or leuchtet and (f // 6) % 2 else (255, 205, 0))
        if leuchtet:
            for k in range(8):                          # Strahlen um den Stern
                w, r = k * math.pi / 4, 3 + (f // 4) % 3
                bild.setze(MX + r * math.cos(w), SPITZE - 1 + r * math.sin(w), (255, 215, 90) if (f // 4 + k) % 2 else (120, 70, 20))


def wichtel(bild, f):
    if f < WACHT:
        zeilen = GESICHT["schlaeft"]
    elif f < LACHT:
        zeilen = GESICHT["wach"]
    else:
        zeilen = GESICHT["lacht"]
    bild.rechteck(MX - 6, 12, 13, 2, JACKE)           # der Bauch sitzt auf dem Boden
    bild.rechteck(MX - 8, 13, 3, 1, (95, 50, 20))       # Stiefel
    bild.rechteck(MX + 6, 13, 3, 1, (95, 50, 20))
    bild.figur(MX - 4, 10, zeilen, WF)
    if WACHT <= f < LACHT:                              # er schielt nach links und rechts
        d = -1 if f < WACHT + 9 else 1
        for ax in (MX - 3, MX + 2):
            bild.rechteck(ax, 10, 2, 2, (255, 255, 255))
            bild.rechteck(ax + (0 if d < 0 else 1), 10, 1, 2, WF["k"])
    muetze(bild, f)


def maus(bild, x, y, f, links, traegt=None, starr=False, laeuft=True):
    if starr:
        bild.figur(round(x) - 3, y - 4, STARR, MF)
        return
    bild.figur(round(x) - 3, y - 4, MAUS[(f // 3) % 2 if laeuft else 0], MF, spiegeln=links)
    if traegt:
        kx = round(x) + (-4 if links else 4)
        bild.rechteck(kx - (1 if links else 0), y - 4, 2, 2, traegt)


def weg(f, t, seite):
    """Eine Maus bringt bis Bild t eine Kugel (Mitte x) und läuft wieder weg."""
    aussen, innen = (-6, 20) if seite < 0 else (69, 44)
    return pfad(f, [(t - 26, aussen, 0), (t - 8, innen, 0), (t + 4, innen, 0), (t + 18, aussen, 0)])[0]


def extra(bild, f, leer):
    wichtel(bild, f)
    if 10 < f < WACHT:
        schnarchen(bild, f, MX + 9, 5, (150, 165, 235))
    for n, (t, dx, y, farbe) in enumerate(KUGELN):
        seite = -1 if n % 2 == 0 else 1
        if t - 26 <= f < t + 18:
            x = weg(f, t, seite)
            bringt = f < t - 8
            links = seite > 0 if f < t + 4 else seite < 0
            maus(bild, x, 13, f, links, farbe if bringt else None, laeuft=bringt or f >= t + 4)
        if t - 8 <= f < t:                              # die Kugel fliegt im Bogen an ihren Platz
            p = (f - t + 8) / 8
            sx = 24 if seite < 0 else 40
            bild.rechteck(round(sx + (MX + dx - sx) * p), round(9 + (y - 9) * p - 16 * p * (1 - p)), 2, 2, farbe)
    if f >= STERN_T - 26:                               # zum Schluss kommen beide, eine bringt den Stern
        starr = WACHT <= f < LEUCHTET
        for seite in (-1, 1):
            if seite > 0 and f < KUGELN[3][0] + 18:
                continue
            aussen, innen, t0 = (-6, 19, STERN_T - 26) if seite < 0 else (69, 45, KUGELN[3][0] + 18)
            x = pfad(f, [(t0, aussen, 0), (t0 + 18, innen, 0)])[0]
            hopp = round(2 * abs(math.sin(f * 0.3 + seite))) if f >= LEUCHTET else 0
            maus(bild, x, 13 - hopp, f, seite > 0, starr=starr, laeuft=f < t0 + 18)
            if seite < 0 and f < STERN_T:
                if f < STERN_T - 8:
                    sx, sy = x + 5, 10
                else:
                    p = (f - STERN_T + 8) / 8
                    sx, sy = 24 + (MX - 24) * p, 10 + (SPITZE - 1 - 10) * p - 10 * p * (1 - p)
                for dx, dy in ((0, 0), (-1, 0), (1, 0), (0, -1), (0, 1)):
                    bild.setze(sx + dx, sy + dy, (255, 205, 0))


bilder = szene("kammer", [], [eff("ausruf", WACHT + 1, 16, 19, 2), eff("ausruf", WACHT + 1, 16, 45, 2), eff("herz", LEUCHTET + 6, 34, 45, 4)], ende=ENDE, hinten=hinten, extra=extra)
