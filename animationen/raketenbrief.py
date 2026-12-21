"""Der Pinguin legt sein Herz in eine kleine Rakete, sie steigt über dem Eis auf, und heraus schwebt das Herz zur Robbe hinunter. Die Robbe schickt eine viel größere Rakete zurück, und am Himmel geht ein riesiges Herz auf."""
import math

from szene import eff, gestalt, szene
from _pfad import pfad

NAME = "raketenbrief"
TITEL = "Die Herzrakete"
MODELL = "Opus 5.6"

HIMMEL, KANTE, EIS, STERN = (4, 6, 30), (240, 245, 255), (90, 150, 215), (150, 150, 190)
KLEIN = ["..r..", ".www.", ".whw.", ".www.", "bwwwb"]
GROSS = ["...r...", "..rrr..", ".rrrrr.", ".wwwww.", ".whwhw.", ".whhhw.", ".wwhww.", "bwwwwwb", "bb.w.bb"]
RF = {"r": (255, 0, 30), "w": (255, 200, 30), "h": (255, 0, 40), "b": (0, 110, 255)}
HERZEN = (["r.r", "rrr", ".r."],
          [".r.r.", "rrrrr", "rrrrr", ".rrr.", "..r.."],
          [".rr.rr.", "rRrrrrr", "rrrrrrr", ".rrrrr.", "..rrr..", "...r..."],
          gestalt("herz")[0],
          ["..rrr...rrr..", ".rrrrr.rrrrr.", "rRRrrrrrrrrrr", "rRrrrrrrrrrrr", "rrrrrrrrrrrrr", "rrrrrrrrrrrrr",
           ".rrrrrrrrrrr.", "..rrrrrrrrr..", "...rrrrrrr...", "....rrrrr....", ".....rrr.....", "......r......"])
HF = {"r": (255, 0, 40), "R": (255, 130, 140)}
PINGUIN, PF = gestalt("pinguin", "steht")
JUBELT = [gestalt("pinguin", "jubelt", k)[0] for k in range(2)]
GEHT = [gestalt("pinguin", "geht", k)[0] for k in range(2)]
ROBBE, ROF = gestalt("robbe", "steht")
RX = 47                                             # linke Kante der Robbe
STEIGT = 20
EINS, HOCH, ZWEI = 38, 106, 140                     # erste Rakete, die zweite taucht auf, zweite Rakete
AUF1, AUF2 = EINS + STEIGT + 5, ZWEI + STEIGT + 5           # sie gehen auf
BEI_IHR, WEG = AUF1 + 26, AUF1 + 34
BAHN1 = (14, 10, 20, -5)                            # von wo bis wohin: oben aus dem Bild hinaus
BAHN2 = (41, 8, 37, -8)


def rakete(bild, x, y, zeilen, feuer=0):
    """Rakete mit Mitte (x, y); feuer = Länge des Feuerschweifs."""
    breit = len(zeilen[0])
    x0, y0 = round(x) - breit // 2, round(y) - len(zeilen) // 2
    for k, z in enumerate(zeilen):
        if y0 + k < 13:
            bild.figur(x0, y0 + k, [z], RF)
    for k in range(feuer):
        halb = 1 if breit > 5 and k < 2 else 0
        yy = y0 + len(zeilen) + k
        if yy < 12:
            bild.rechteck(round(x) - halb, yy, 2 * halb + 1, 1, ((255, 230, 120), (255, 150, 0), (255, 60, 0), (150, 30, 0))[k])


def fliegt(bild, f, start, bahn, zeilen):
    """Steil hinauf und oben aus dem Bild, erst langsam, dann schneller."""
    p = (f - start) / STEIGT
    x0, y0, x1, y1 = bahn
    rakete(bild, x0 + (x1 - x0) * p * p, y0 + (y1 - y0) * (0.35 * p + 0.65 * p * p), zeilen, 3 + (f // 2) % 2)


def herz(bild, x, y, stufe):
    z = HERZEN[stufe]
    bild.figur(round(x - (len(z[0]) - 1) / 2), round(y - (len(z) - 1) / 2), z, HF)


def funkenkranz(bild, f, t, x, y, weit):
    u = f - t
    if 0 <= u < 14:
        r = 2 + u * weit / 13
        for k in range(8):
            w = k * math.pi / 4 + 0.4
            bild.setze(x + r * 1.2 * math.cos(w), y + r * 0.8 * math.sin(w), (255, 210, 0) if u < 9 else (110, 80, 0))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        for x, y in ((1, 1), (57, 1), (62, 6)):
            b.setze(x, y, STERN)
        b.rechteck(0, 13, 64, 1, KANTE)
        b.rechteck(0, 14, 64, 2, EIS)


def huegelchen(bild, x, breit):
    bild.rechteck(x - breit // 2, 12, breit, 1, KANTE)


def extra(bild, f, leer):
    # die kleine Rakete
    if f < EINS:
        ruettelt = (f // 2) % 2 if f >= EINS - 6 else 0
        rakete(bild, 14 + ruettelt, 10, KLEIN)
    elif f < EINS + STEIGT:
        fliegt(bild, f, EINS, BAHN1, KLEIN)
    huegelchen(bild, 14, 7)
    # ihr Herz schwebt zur Robbe
    funkenkranz(bild, f, AUF1, 36, 4, 4)
    if AUF1 <= f < WEG:
        x, y = pfad(f, [(AUF1, 36, 4), (AUF1 + 8, 36, 4), (BEI_IHR, 44, 7), (WEG, 48, 9)])
        x += round(math.sin(f / 4)) if AUF1 + 8 <= f < BEI_IHR else 0
        herz(bild, x, y, 0 if f < AUF1 + 3 else 1 if f < AUF1 + 7 else 2 if f < WEG - 5 else 1 if f < WEG - 2 else 0)
    # die große Rakete schiebt sich neben der Robbe aus dem Schnee
    if HOCH <= f < ZWEI:
        ruettelt = (f // 2) % 2 if f >= ZWEI - 6 else 0
        rakete(bild, 41 + ruettelt, 8 + max(0, 9 - (f - HOCH) * 9 // 14), GROSS)
    elif ZWEI <= f < ZWEI + STEIGT:
        fliegt(bild, f, ZWEI, BAHN2, GROSS)
    if f >= HOCH - 4:
        huegelchen(bild, 41, 9)
    funkenkranz(bild, f, AUF2, 27, 6, 8)
    if f >= AUF2:
        u = f - AUF2
        stufe = min(4, 1 + u // 4) if u < 20 else 4 if (f // 9) % 2 else 3
        herz(bild, 27, 5.5 if stufe == 4 else 5, stufe)
    # der Pinguin legt sein Herz in die Rakete
    k = (f // 5) % 2
    if f < 14:
        bild.figur(round(-8 + 10 * f / 14), 3, GEHT[(f // 3) % 2], PF)
    elif EINS <= f < AUF1 + 10 or f >= AUF2:
        bild.figur(2, 3 - k, JUBELT[k], PF)
    else:
        bild.figur(2, 3, PINGUIN, PF)
    if 16 <= f < 32:
        x, y = pfad(f, [(16, 10, 3), (22, 11, 3), (27, 14, 4), (32, 14, 9)])
        herz(bild, x, y, 0)
    # die Robbe
    froh = WEG <= f < HOCH or f >= ZWEI and (f < ZWEI + 14 or f >= AUF2 + 8)
    bild.figur(RX, 6 - (1 if froh and k else 0), ROBBE, ROF, spiegeln=True)
    if ZWEI - 18 <= f < ZWEI - 4:                   # auch sie legt ihr Herz hinein
        x, y = pfad(f, [(ZWEI - 18, 48, 3), (ZWEI - 13, 47, 2), (ZWEI - 9, 41, 2), (ZWEI - 4, 41, 7)])
        herz(bild, x, y, 0 if f >= ZWEI - 7 else 1)


bilder = szene("kammer", [],
    [eff("ausruf", AUF1 + 4, 14, 49, 0), eff("herz", WEG + 1, 14, 50, 2), eff("ausruf", AUF2 + 2, 12, 13, 1), eff("herz", AUF2 + 22, 40, 13, 5),
     eff("herz", AUF2 + 30, 34, 44, 5)],
    ende=240, hinten=hinten, extra=extra)
