"""Der Pinguin angelt am Eisloch, und unter dem Eis hängt ihm die Robbe kichernd erst einen Gummistiefel, dann einen Seestern an den Haken. Beim dritten Mal beißt sie selbst hinein und zieht den Pinguin mit einem Ruck zu sich ins Wasser."""
import math

from szene import eff, szene
from _pfad import pfad

NAME = "robbe_am_haken"
TITEL = "Was hängt am Haken?"
MODELL = "Opus 5.6"

HIMMEL, EIS_O, EIS_U, WASSER = (56, 104, 190), (245, 250, 255), (150, 200, 240), (0, 62, 134)
RUTE, SCHNUR = (255, 190, 40), (235, 240, 255)
PF = {"p": (255, 255, 255), "m": (235, 0, 25), "s": (10, 12, 44), "w": (255, 255, 255), "k": (8, 8, 20), "o": (255, 150, 0), "f": (255, 110, 0)}
SITZT = ["...p....", "..mmm...", ".mmmmm..", ".sswksoo", ".swwws..", "sswwwss.", "..wwfff."]
STEHT = ["..ppp...", ".mmmmm..", ".sswksoo", ".swwws..", "sswwwss.", ".swwws..", ".ff.ff.."]
TAUCHT = [".ff.", ".ss.", "ssss", "swws", "swws", "swws", "ssss", "sswk", ".mmo", ".mmo", ".pp."]
SCHWIMMT = [".......mmp..", "f.ssssssmmm.", ".fssssssskoo", "f.wwwwwwww.."]
RF = {"s": (150, 164, 198), "d": (104, 118, 158), "w": (226, 232, 246), "k": (8, 8, 20), "m": (190, 30, 60)}
# die Robbe schwimmt nach links
ROBBE = ["..sss..........", ".sksssssss....s", "ksssssssdsssss.", ".wwwssssssssdss", "..wwwwwwsss...s", "......dd......."]
LACHT = ["..sss..........", ".sksssssss....s", "ksssssssdsssss.", ".mmwssssssssdss", "..wwwwwwsss...s", "......dd......."]
STIEFEL = ["gg...", "gg...", "ggg..", "ggggg", "kkkkk"]
STERN = ["..o..", "ooooo", ".oyo.", "oo.oo"]
DINGE = ((STIEFEL, {"g": (255, 205, 0), "k": (190, 40, 20)}), (STERN, {"o": (255, 90, 60), "y": (255, 190, 120)}))
PX, SX = 5, 25                                          # linke Kante des Pinguins, Spalte der Schnur
ABLAGE = (42, 34)                                       # hier legt er seine Beute ab, den Stiefel weiter hinten
# je Runde: Robbe kommt, hängt an, Biss, oben, ablegen, liegt, Haken wieder unten
RUNDEN = ((10, 32, 39, 53, 67, 75, 81), (78, 100, 107, 121, 133, 141, 147))
KOMMT, BEISST_AN, RUCK, PLUMPS, UNTEN, ENDE = 148, 169, 181, 193, 202, 250


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 7, HIMMEL)
        b.rechteck(0, 7, 64, 1, EIS_O)
        b.rechteck(0, 8, 64, 1, EIS_U)
        b.rechteck(0, 9, 64, 7, WASSER)
        b.rechteck(21, 7, 9, 2, WASSER)


def haken(f):
    """Zeile, in der der Haken hängt (oder die Oberkante seiner Beute)."""
    for kommt, haengt, biss, oben, legt, liegt, unten in RUNDEN:
        if biss <= f < unten:
            return pfad(f, [(biss, 10, 0), (biss + 6, 10, 0), (oben, 2, 0), (legt, 2, 0), (liegt, 2, 0), (unten, 10, 0)])[0]
    if f >= RUCK:
        return pfad(f, [(RUCK, 11, 0), (PLUMPS, 13, 0)])[0]
    return 10 + round(0.6 * math.sin(f * 0.12))


def robbenort(f):
    """(x, y, Blick nach rechts?, lacht?) der Robbe oder None."""
    for k, (kommt, haengt, biss, oben, legt, liegt, unten) in enumerate(RUNDEN):
        if kommt <= f < oben + 14:
            x = pfad(f, [(kommt, 66, 0), (haengt, 28, 0), (biss - 4, 28, 0), (biss + 8, 40, 0), (oben, 40, 0), (oben + 14, 66, 0)])[0]
            return x, 9, f >= oben - 2, biss + 4 <= f < oben
    if f >= KOMMT:
        x = pfad(f, [(KOMMT, 66, 0), (BEISST_AN, 26, 0), (RUCK, 26, 0), (RUCK + 6, 31, 0), (PLUMPS + 4, 39, 0), (UNTEN + 10, 39, 0), (UNTEN + 24, 32, 0), (ENDE, 32, 0)])[0]
        return x, 9, False, f >= BEISST_AN - 6
    return None


def ding(bild, k, x, y):
    zeilen, farben = DINGE[k]
    bild.figur(round(x), round(y) + (1 if k else 0), zeilen, farben)


def dinge(bild, f):
    for k, (kommt, haengt, biss, oben, legt, liegt, unten) in enumerate(RUNDEN):
        if kommt <= f < haengt:                         # vor der Robbenschnauze
            ding(bild, k, robbenort(f)[0] - 5, 10)
        elif haengt <= f < legt:
            ding(bild, k, SX - 2 + (round(0.8 * math.sin(f * 0.4)) if f > biss else 0), max(2, haken(f)))
        elif legt <= f < liegt:
            p = (f - legt) / (liegt - legt)
            ding(bild, k, SX - 2 + (ABLAGE[k] - SX + 2) * p, max(0, 2 - 9 * p * (1 - p)))
        elif f >= liegt:
            ding(bild, k, ABLAGE[k], 2)


def pinguin(bild, f):
    if f < RUCK:
        zieht = any(r[2] <= f < r[3] for r in RUNDEN)
        x = PX - (1 if zieht and (f // 3) % 2 else 0)
        bild.figur(x, 0, SITZT, PF)
        return x
    if f < PLUMPS - 4:                                  # hui, er schlittert zum Loch
        x = PX + (18 - PX) * ((f - RUCK) / (PLUMPS - 4 - RUCK)) ** 1.3
        bild.figur(round(x), 0, STEHT, PF)
        return round(x)
    if f < UNTEN:
        bild.figur(23, round(-3 + 1.1 * (f - PLUMPS + 4)), TAUCHT, PF)
        return None
    x = pfad(f, [(UNTEN, 18, 0), (UNTEN + 10, 12, 0), (UNTEN + 24, 17, 0), (ENDE, 17, 0)])[0]
    bild.figur(round(x), 11 + round(0.9 * math.sin(f * 0.25)), SCHWIMMT, PF)
    return None


def extra(bild, f, leer):
    ort = robbenort(f)
    dinge(bild, f)
    if ort:
        x, y, rechts, lacht = ort
        wackelt = (f // 3) % 2 if lacht and f < KOMMT else 0
        bild.figur(round(x), y + wackelt, LACHT if lacht else ROBBE, RF, spiegeln=rechts)
    px = pinguin(bild, f)
    # Rute und Schnur
    if px is not None:
        biegt = 1 if any(r[2] <= f < r[3] - 6 for r in RUNDEN) or f >= RUCK else 0
        tx = SX if f < RUCK else max(SX, px + 9)
        bild.linie(px + 7, 5, tx, biegt, RUTE)
        hy = round(haken(f))
        if f >= BEISST_AN and ort:
            bild.linie(tx, biegt + 1, round(ort[0]), 11, SCHNUR)
        else:
            traegt = any(r[1] <= f < r[4] for r in RUNDEN)
            legt = any(r[4] <= f < r[5] for r in RUNDEN)
            if not legt:
                bild.rechteck(tx, biegt + 1, 1, hy - biegt - 1 + (0 if traegt else 2), SCHNUR)
                if not traegt:                          # der Haken
                    bild.setze(tx - 1, hy + 1, RUTE)
                    bild.setze(tx, hy + 1, RUTE)
                    bild.setze(tx - 1, hy, RUTE)
    u = f - PLUMPS
    if 0 <= u < 16:                                     # Platsch!
        for k in range(12):
            w = math.pi * (k + 0.5) / 12
            bild.setze(25 + 0.75 * u * math.cos(w), 7 - 1.6 * u * math.sin(w) + 0.11 * u * u, (215, 240, 255))
    if f >= UNTEN - 4:                                  # Luftblasen
        for k in range(4):
            v = (f + k * 6) % 24
            bild.setze(24 + (k * 5) % 9 + round(math.sin(v * 0.5)), 15 - v // 4, (150, 210, 255))


bilder = szene("kammer", [], [eff("ausruf", 41, 12, 2, 0), eff("frage", 54, 14, 2, 0), eff("ausruf", 109, 12, 2, 0), eff("frage", 122, 13, 2, 0), eff("ausruf", RUCK - 8, 10, 2, 0), eff("herz", UNTEN + 22, 26, 30, 10)], ende=ENDE, hinten=hinten, extra=extra)
