"""Puderzucker rieselt auf den Christstollen, die Maus hält das für Schnee und zieht eine Nussschale hinauf. Jubelnd rodelt sie den Stollen hinunter, landet im Zuckerhaufen und schaut schneeweiß wieder heraus."""
import math

from szene import eff, szene
from _pfad import pfad

NAME = "stollenrodeln"
TITEL = "Rodeln auf dem Stollen"
MODELL = "Opus 5.6"

WAND, TISCH, KANTE = (0, 46, 58), (74, 34, 6), (130, 66, 16)
KRUSTE, UNTEN, ROSINE, ZUCKER, ZUCKER_S = (178, 88, 18), (128, 56, 8), (66, 14, 20), (250, 250, 255), (178, 190, 225)
MF = {"b": (150, 150, 168), "a": (255, 110, 150), "k": (10, 10, 20), "n": (255, 60, 110), "s": (150, 150, 168)}
WEISS = {"b": (235, 238, 252), "a": (255, 175, 200), "k": (10, 10, 20), "n": (255, 60, 110), "s": (200, 208, 235)}
MAUS = [[".aa.aa.", ".abbab.", "bbbbkbn", "bbbbbb.", ".b..b.."], [".aa.aa.", ".abbab.", "bbbbkbn", "bbbbbb.", "..bb..."]]
SCHAUT = [".aa.aa.", ".abbabn", "bbbkbb.", "bbbbbb.", ".b..b.."]                    # die Nase nach oben
JUBELT = [["b.aa.aa", "b.abbab", ".bbbkbn", "bbbbbbb", "......."], ["..aa.aa", "b.abbab", "bbbbkbn", ".bbbbbb", "......."]]
NF = {"n": (120, 60, 14), "h": (196, 118, 44)}
NUSS = ["h.....h", "nhhhhhn", ".nnnnn."]
SIEB = ["g........g", "gg......gg", ".gggggggg.", "..g.g.g.g."]
SF = {"g": (170, 178, 195), "h": (110, 50, 10)}
LINKS, KUPPE, HANG, RECHTS = 9, 14, 24, 49                                          # der Stollen: Spalten
STREUT, WEG_SIEB, FREUT, HOLT, OBEN, LOS, UNTEN_T, RAUS = 14, 72, 76, 90, 128, 142, 172, 188
HAUFEN = 56                                                                         # Mitte des Zuckerhaufens


def oben(x):
    """Oberste Zeile des Stollens in Spalte x (13 = Tisch)."""
    if x < LINKS or x > RECHTS:
        return 13
    if x < KUPPE:
        return (11, 10, 9, 8, 8)[x - LINKS]
    if x <= HANG:
        return 7
    return min(12, 7 + round((x - HANG) * 5 / (RECHTS - HANG)))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, WAND)
        b.rechteck(0, 13, 64, 1, KANTE)
        b.rechteck(0, 14, 64, 2, TISCH)
        for x in range(LINKS, RECHTS + 1):
            y = oben(x)
            b.rechteck(x, y, 1, 13 - y, KRUSTE)
            b.rechteck(x, 12, 1, 1, UNTEN)
        for x, y in ((13, 11), (18, 10), (23, 11), (28, 10), (34, 11)):
            b.setze(x, y, ROSINE)
    # der Zucker auf dem Stollen: so weit das Sieb schon gekommen ist
    weit = siebmitte(f) if f < WEG_SIEB else 64
    spur = pfad(f, RODELT)[0] if f >= LOS else 0
    for x in range(LINKS, RECHTS + 1):
        if x < weit - 1 and f > STREUT + 6:
            y = oben(x)
            bild.setze(x, y, ZUCKER)
            if x > LINKS and y < 11:
                bild.setze(x, y + 1, ZUCKER_S if x % 5 == 2 or LOS <= f and HANG - 4 < x < spur else ZUCKER)
            if x % 7 == 3 and y < 10:
                bild.setze(x, y + 2, ZUCKER)
    if weit > RECHTS + 2:                               # daneben ist ein kleiner Haufen gelandet
        hoch = pfad(f, [(60, 0, 0), (WEG_SIEB + 2, 4, 0)])[0]
        for k in range(round(hoch)):
            b = 6 - k - (k > 2)
            bild.rechteck(HAUFEN - b, 12 - k, 2 * b + 1, 1, ZUCKER)


def siebmitte(f):
    return pfad(f, [(0, -8, 0), (STREUT, 8, 0), (56, 52, 0), (WEG_SIEB - 6, 57, 0), (WEG_SIEB + 6, 74, 0)])[0]


# die Nussschale mit der Maus: Mitte, unterste Zeile
RODELT = [(LOS, 19, 0), (LOS + 8, 24, 0), (LOS + 24, RECHTS - 3, 0), (UNTEN_T, HAUFEN - 1, 0)]


def boden(x):
    return min(oben(max(0, min(63, round(x + d)))) for d in (-2, 0, 2)) - 1


def extra(bild, f, leer):
    # das Sieb
    if f < WEG_SIEB + 6:
        x, r = round(siebmitte(f)), (f // 2) % 2
        if STREUT <= f < WEG_SIEB - 4:
            for k in range(9):
                n, u = divmod(f + (0, 7, 3, 10, 5, 1, 8, 4, 11)[k], 12)
                sx = x - 4 + (k + n * 4) % 9
                if 3 + u < min(13, oben(max(0, min(63, sx)))):
                    bild.setze(sx, 3 + u, ZUCKER)
        bild.figur(x - 5 + r, 0, SIEB, SF)
        bild.rechteck(x - 10 + r, 0, 5, 1, SF["h"])
    # die Maus
    if f < HOLT:
        kommt = pfad(f, [(0, -8, 0), (20, 1, 0)])[0]
        hopp = round(2 * abs(math.sin((f - FREUT) * 0.45))) if f >= FREUT else 0
        zeilen = MAUS[(f // 4) % 2] if f < 20 else SCHAUT if f < FREUT else MAUS[0]
        bild.figur(round(kommt), 8 - hopp, zeilen, MF)
    elif f < LOS:                                       # sie läuft hinaus und zieht die Nussschale herein und hinauf
        x = pfad(f, [(HOLT, 4, 0), (HOLT + 7, -8, 0), (HOLT + 9, -8, 0), (OBEN, 22, 0), (LOS, 22, 0)])[0]
        links = f < HOLT + 8
        if f < OBEN:
            y = boden(x)
            if not links:
                nx = x - 11
                ny = boden(nx)
                bild.linie(round(nx) + 3, ny - 2, round(x) - 3, y - 1, (255, 220, 120))
                bild.figur(round(nx) - 3, ny - 2, NUSS, NF)
            bild.figur(round(x) - 3, y - 4, MAUS[(f // 3) % 2], MF, spiegeln=links)
        else:                                           # oben: hinein in die Schale
            p = min(1, (f - OBEN) / 7)
            nx = round(11 + 8 * min(1, (f - OBEN) / 5))
            hopp = round(4 * p * (1 - p))
            bild.figur(round(22 - 3 * p) - 3, boden(20) - 4 - max(hopp, round(p)), JUBELT[0] if p == 1 else MAUS[0], MF)
            bild.figur(nx - 3, boden(nx) - 2, NUSS, NF)
    elif f < UNTEN_T:                                   # huiii
        x = pfad(f, RODELT)[0]
        y = boden(x)
        if x > RECHTS - 3:                              # am Ende hebt sie ab
            p = (x - RECHTS + 3) / (HAUFEN - 1 - RECHTS + 3)
            y = 10 - round(4 * p * (1 - p) * 4)
        for k in range(5):                              # Zucker stiebt hinter ihr auf
            sx = x - 5 - (k * 3 + f) % 9
            if sx > HANG - 4:
                bild.setze(sx, boden(sx) - (k + f) % 3, ZUCKER)
        bild.figur(round(x) - 3, y - 5, JUBELT[(f // 3) % 2], MF)
        bild.figur(round(x) - 3, y - 2, NUSS, NF)
    else:
        u = f - UNTEN_T
        # die Schale bleibt kopfüber liegen, der Haufen stiebt auf
        bild.figur(41, 9 if u > 3 else 8, NUSS[::-1], NF)
        if u < 14:
            for k in range(12):
                w = math.pi * (k + 0.5) / 12
                r = 3 + u * 0.7
                y = 11 - r * math.sin(w) + u * u * 0.03
                if y < 12.5:
                    bild.setze(HAUFEN + r * math.cos(w), y, ZUCKER)
        if f < RAUS:                                    # nur die Ohren schauen heraus
            if f >= UNTEN_T + 6:
                wackelt = 1 if (f // 3) % 4 == 0 else 0
                bild.figur(HAUFEN - 3 + wackelt, 7, ["aa.aa", "aa.aa"], WEISS)
        else:                                           # und dann die ganze weiße Maus
            v = f - RAUS
            hopp = round(2 * abs(math.sin(v * 0.3))) if v > 14 else 0
            hoch = min(5, v)
            for k, z in enumerate(MAUS[0][:hoch]):
                bild.figur(HAUFEN - 3 + (v // 2 % 2 if v < 14 else 0), 9 - hoch + k - hopp, [z], WEISS)
            if v < 14 and v % 3 == 0:
                for k in range(5):
                    bild.setze(HAUFEN - 6 + k * 3, 3 + (k * 5 + v) % 5, ZUCKER)


bilder = szene("kammer", [], [eff("ausruf", FREUT, 14, 11, 0), eff("herz", RAUS + 18, 28, 46, 5)], ende=240, hinten=hinten, extra=extra)
