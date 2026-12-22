"""Das Kind klopft aus einem Eisblock Stück für Stück einen Schwan heraus. Da landet ein echter Schwan daneben, verneigt sich vor ihm, und die beiden Hälse bilden zusammen ein großes Herz, das rot aufleuchtet."""
import math

from szene import eff, gestalt, szene
from _pfad import pfad
from basis import mischen

NAME = "eisschwan"
TITEL = "Der Eisschwan"
MODELL = "Opus 5.6"

HIMMEL, STERN, SCHNEE, SCHATTEN = (8, 18, 70), (150, 150, 190), (225, 232, 250), (120, 136, 192)
EIS, EIS_H, EIS_D = (70, 170, 245), (190, 238, 255), (34, 104, 196)
ROT = (255, 20, 70)
KF = {"a": (255, 255, 255), "b": (255, 40, 130), "c": (222, 180, 148), "d": (30, 14, 10), "e": (255, 150, 0), "g": (110, 90, 200), "s": (130, 72, 30), "m": (170, 0, 30)}
KIND = ["...aa...", "..bbbb..", ".bbbbbb.", ".accdcd.", "..cccc..", "..cmmc..", "..eeee..", "..eeee..", "..eeee..", "..g..g..", "..s..s.."]
SCHRITT = KIND[:-2] + ["...gg...", "...ss..."]
# der Schwan mit gebogenem Hals: die linke Hälfte des Herzens, die rechte ist sein Spiegelbild
SCHWAN = ["..........wwww....", ".........wwwwww...", ".........ww.wkww..", ".........ww..wwoo.", ".........ww.....oo", ".........www......", "..........www.....", "ww.........www....",
          "wwww..wwwww.www...", "wwwwwwwwwwwwwwww..", ".wwwwsssssswwwwwww", "..wwwwwsssswwwwwww", "....wwwwwwwwwwww.."]
VERNEIGT = [".........www......", "ww......wwwwww....", "wwww..wwww..www...", "wwwwwwwwwww.wkoo..", ".wwwwsssssww..oo..", "..wwwwwssssww.....", "....wwwwwwwww....."]
SF = {"w": (255, 255, 255), "k": (10, 8, 16), "o": (255, 96, 0), "s": (165, 180, 220)}
FLIEGT = [gestalt("schwan", "fliegt", k) for k in range(2)]
GEHT = [gestalt("schwan", "geht", k) for k in range(2)]
BX, OBEN = 14, 1                                        # linke obere Ecke des Eisblocks, 18×13
SCHLAEGE = (24, 40, 78, 94, 118)                        # bei diesen Schlägen bricht je ein Stück ab
FERTIG, KOMMT, STEHT, NAEHER, BEUGT, HERZ, GLUEHT, ENDE = 124, 132, 152, 164, 172, 190, 196, 250
KWEG = [(0, 4, 0), (SCHLAEGE[1] + 6, 4, 0), (SCHLAEGE[1] + 22, 34, 0), (SCHLAEGE[3] + 6, 34, 0), (SCHLAEGE[3] + 20, 4, 0), (FERTIG + 2, 4, 0), (FERTIG + 8, 2, 0), (ENDE, 2, 0)]


def stueck(i, j):
    """Zu welchem Bruchstück gehört das Eis bei Spalte i, Zeile j? None = es bleibt als Schwan stehen."""
    if SCHWAN[j][i] != ".":
        return None
    if i < 9:
        return 0 if j < 5 else 1 if j < 10 else 4
    if j < 4 and i > 11 and (j < 3 or i > 16):
        return 2
    return 3 if j < 11 else 4


STUECKE = [[(i, j) for j in range(13) for i in range(18) if stueck(i, j) == n] for n in range(5)]
# das Herz, das zwischen den beiden Hälsen aufleuchtet (linke obere Ecke: Spalte 13, Zeile 5 des Schwans)
HERZCHEN = ["hhhh..hhhh", "hhhhhhhhhh", ".hhhhhhhh.", "..hhhhhh..", "...hhhh..."]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        for x, y in ((9, 1), (57, 2)):
            b.setze(x, y, STERN)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)


def eis(bild, f):
    for j in range(13):
        for i in range(18):
            n = stueck(i, j)
            if n is not None and f >= SCHLAEGE[n]:
                continue
            farbe = EIS
            if n is None and f >= FERTIG:
                z = SCHWAN[j][i]
                farbe = EIS_D if z in "sk" else EIS_H if z == "o" or j < 13 and (j == 0 or SCHWAN[j - 1][i] == ".") else EIS
            elif j == 0 or i == 0:
                farbe = EIS_H
            bild.setze(BX + i, OBEN + j, farbe)
    for n, t in enumerate(SCHLAEGE):                    # die Stücke fallen herunter und zerspringen
        u = f - t
        if 0 <= u < 9:
            for i, j in STUECKE[n]:
                y = OBEN + j + 0.22 * u * u
                if y < 14 and (i + j + u) % (2 + u // 3) == 0:
                    s = -1 if n in (0, 1) else 1
                    bild.setze(BX + i + s * u * 0.5, y, EIS_H if (i + j) % 3 == 0 else EIS)
    if FERTIG <= f < FERTIG + 20 or GLUEHT <= f and f % 30 < 5:         # es blitzt
        k = (f // 5) % 3
        x, y = ((BX + 11, 2), (BX + 4, 10), (BX + 13, 11))[k]
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            bild.setze(x + dx, y + dy, (255, 255, 255))


def kind(bild, f):
    x = round(pfad(f, KWEG)[0])
    laeuft = abs(pfad(f + 1, KWEG)[0] - pfad(f - 1, KWEG)[0]) > 0.15
    rechts_vom_block = SCHLAEGE[1] + 20 <= f < SCHLAEGE[3] + 6
    links = rechts_vom_block or SCHLAEGE[3] + 6 <= f < SCHLAEGE[3] + 20 or FERTIG + 2 <= f < FERTIG + 8
    froh = FERTIG <= f < KOMMT + 4 or f >= HERZ
    hopp = round(1.6 * abs(math.sin(f * 0.3))) if froh else 0
    y = 3 - hopp
    bild.figur(x, y, SCHRITT if laeuft and (f // 3) % 2 else KIND, KF, spiegeln=links)
    if froh:
        for s, ax in ((-1, x + 1), (1, x + 6)):
            bild.setze(ax, y + 5, KF["e"])
            bild.rechteck(ax + s, y + 3, 1, 2, KF["c"])
        return
    if f >= FERTIG:                                     # Hände an den Backen: ein echter Schwan!
        return
    r = -1 if links else 1
    hx = x + 1 if links else x + 6                      # Hammer in der vorderen Hand
    schlag = min((t - f for t in SCHLAEGE if t - f >= -3), default=99)
    if laeuft or schlag > 14:
        bild.setze(hx, y + 7, KF["c"])
        bild.linie(hx + r, y + 7, hx + r, y + 4, (230, 140, 40))
        bild.rechteck(hx + r - 1, y + 3, 3, 2, (200, 210, 230))
    elif schlag <= 0 or schlag in (7, 8):               # klopf
        bild.linie(hx, y + 7, hx + 2 * r, y + 6, (230, 140, 40))
        bild.setze(hx, y + 7, KF["c"])
        bild.rechteck(hx + (1 if r > 0 else -2), y + 5, 2, 3, (200, 210, 230))
    else:                                               # ausholen
        bild.setze(hx, y + 6, KF["c"])
        bild.linie(hx, y + 5, hx, y + 2, (230, 140, 40))
        bild.rechteck(hx - 1, y + 1, 3, 2, (200, 210, 230))


def schwan(bild, f):
    if f < KOMMT:
        return
    if f < STEHT:                                       # er segelt von rechts oben heran
        p = (f - KOMMT) / (STEHT - KOMMT)
        x, y = 66 + (40 - 66) * p, -4 + 9 * p
        zeilen, farben = FLIEGT[(f // 4) % 2]
        bild.figur(round(x), round(y), zeilen, dict(farben), spiegeln=True)
    elif f < BEUGT:
        x = pfad(f, [(STEHT, 40, 0), (NAEHER, 34, 0)])[0]
        zeilen, farben = GEHT[(f // 4) % 2 if f < NAEHER else 0]
        bild.figur(round(x), 3, zeilen, dict(farben), spiegeln=True)
    elif f < HERZ - 6:
        bild.figur(BX + 18, OBEN + 6, VERNEIGT, SF, spiegeln=True)
    else:
        bild.figur(BX + 18, OBEN, SCHWAN, SF, spiegeln=True)


def extra(bild, f, leer):
    kind(bild, f)
    if f >= GLUEHT:                                     # das Herz zwischen den Hälsen glüht auf
        p = min(1, (f - GLUEHT) / 12) * (1 if (f // 12) % 2 else 0.8)
        bild.figur(BX + 13, OBEN + 5, HERZCHEN, {"h": mischen(HIMMEL, ROT, p)})
    eis(bild, f)
    schwan(bild, f)


bilder = szene("kammer", [], [eff("ausruf", STEHT + 2, 14, 12, 1), eff("herz", HERZ + 14, 28, 56, 7)], ende=ENDE, hinten=hinten, extra=extra)
