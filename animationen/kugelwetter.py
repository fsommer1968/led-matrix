"""Das Kind schüttelt die Schneekugel, und im selben Augenblick beginnt es auch draußen vor dem Fenster zu schneien. Es schüttelt noch kräftiger, da schneit draußen alles bis obenhin zu, erschrocken stellt es die Kugel wieder hin, und der Hase schaut kopfschüttelnd aus dem Schnee herein."""
import math

from szene import eff, szene
from _pfad import pfad

NAME = "kugelwetter"
TITEL = "Das Kugelwetter"
MODELL = "Opus 5.6"

WAND, BODEN, DIELE, RAHMEN = (62, 18, 52), (120, 60, 14), (70, 32, 6), (190, 120, 50)
NACHT, WIESE, SCHNEE = (6, 12, 60), (0, 70, 30), (240, 245, 255)
HAUS, DACH, LICHT, TANNE = (190, 40, 30), (120, 10, 40), (255, 200, 40), (0, 130, 50)
GLAS, SOCKEL, TISCH = (90, 150, 220), (255, 190, 0), (160, 90, 30)
FX, FB = 3, 27                                      # Fensterscheibe: linke Spalte, Breite; Zeilen 1 bis 9
# das Kind mit Gesicht, Blick nach links
STEHT = ["..mmmm..", ".mmmmmm.", ".wwwwww.", ".hkhhka.", ".hhhhha.", "..hrhh..", ".jjjjjj.", ".gjjjjj.", "..bb.bb."]
KF = {"m": (255, 190, 0), "w": (255, 255, 255), "h": (225, 180, 150), "k": (20, 10, 20), "a": (110, 50, 10), "r": (220, 60, 60), "j": (0, 150, 220), "g": (225, 180, 150), "b": (40, 60, 160)}
NIMMT, SANFT, PAUSE, WILD, STELLT, STEHT_T, HASE_T = 26, 34, 66, 104, 156, 172, 186
KX = 45                                             # Mitte der Kugel, wenn sie auf dem Tisch steht


def schuettelt(f):
    """Ausschlag der Kugel nach links und rechts."""
    if SANFT <= f < PAUSE:
        return (0, 1, 1, 0, -1, -1)[(f // 2) % 6]
    if WILD <= f < STELLT - 6:
        return (0, 2, 2, 0, -2, -2)[f % 6]
    return 0


def pegel(f):
    """So hoch liegt draußen der Schnee (0 bis 9 Zeilen)."""
    return pfad(f, [(0, 0, 0), (SANFT + 6, 0, 0), (PAUSE + 10, 1, 0), (WILD + 4, 1, 0), (STELLT, 9, 0), (240, 9, 0)])[0]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, WAND)
        b.rechteck(0, 13, 64, 1, BODEN)
        b.rechteck(0, 14, 64, 2, DIELE)
        b.rechteck(FX - 1, 0, FB + 2, 11, RAHMEN)
        b.rechteck(FX, 1, FB, 9, NACHT)
        b.rechteck(FX, 9, FB, 1, WIESE)
        haus(b, FX + 5, 9)
        b.rechteck(FX - 2, 10, FB + 4, 1, SCHNEE)
        b.rechteck(38, 11, 15, 1, TISCH)            # der kleine Tisch
        b.rechteck(40, 12, 2, 1, TISCH)
        b.rechteck(49, 12, 2, 1, TISCH)


def haus(b, x, unten):
    """Haus und Tanne, wie sie auch in der Kugel stehen."""
    for k in range(3):
        b.rechteck(x + 2 - k, unten - 6 + k, 3 + 2 * k, 1, DACH)
    b.rechteck(x + 1, unten - 3, 5, 3, HAUS)
    b.rechteck(x + 3, unten - 2, 1, 1, LICHT)
    for k in range(5):
        b.rechteck(x + 13 - k // 2, unten - 5 + k, 1 + 2 * (k // 2), 1, TANNE)


def extra(bild, f, leer):
    # draußen vor dem Fenster
    p = pegel(f)
    hoch = round(p)
    for x in range(FX, FX + FB):
        y = 9 - hoch
        if hoch:
            bild.rechteck(x, y + 1, 1, hoch, SCHNEE)
    if hoch and hoch < 8:                           # auf Dach und Tanne liegt er auch
        for x in (FX + 7, FX + 8, FX + 9, FX + 18):
            if 9 - hoch >= 4:
                bild.setze(x, 3 if x < FX + 12 else 4, SCHNEE)
    schneit = 0 if f < SANFT + 2 else 5 if f < PAUSE + 14 else 0 if f < WILD else 11 if f < STELLT + 4 else 0
    for k in range(schneit):
        tempo = 0.3 if schneit < 10 else 0.6
        x = FX + (k * 11 + 4 + (0 if schneit < 10 else f // 2)) % FB
        y = 1 + (k * 4.3 + (f - SANFT) * tempo) % 9
        if y < 10 - hoch:
            bild.setze(x, y, SCHNEE)
    # der Hase gräbt sich zum Fenster durch
    if f >= HASE_T:
        u = f - HASE_T
        r = min(4, 1 + u // 4)
        for k in range(min(8, r * 2)):              # ein rundes Loch im Schnee
            halb = r - (2 if k == min(8, r * 2) - 1 else 1 if k == min(8, r * 2) - 2 else 0)
            if halb >= 0:
                bild.rechteck(FX + 13 - halb, 9 - k, 2 * halb + 1, 1, NACHT)
        if u >= 12:
            auf = min(6, (u - 10) // 2)
            dreht = (0, 1, 0, -1)[(u // 5) % 4] if 24 < u < 46 else 0
            kopf = ["w...w", "wp.pw", "wp.pw", "wwwww", "wkwkw", "wwpww"]
            for k in range(auf):
                bild.figur(FX + 11 + (dreht if k > 2 else 0), 10 - auf + k, [kopf[k]], {"w": SCHNEE, "p": (255, 130, 160), "k": (10, 10, 20)})
    # die Kugel
    halten = min(1, max(0, (f - NIMMT) / 8), max(0, (STEHT_T - f) / 14))
    if f >= STEHT_T:
        halten = 0
    dx = schuettelt(f)
    x, y = round(KX + 1 * halten) + dx, 6 - round(2 * halten)
    for k, halb in enumerate((2, 3, 4, 4, 4, 4)):
        bild.rechteck(x - halb, y - 3 + k, 2 * halb + 1, 1, GLAS)
        if k:
            bild.rechteck(x - halb + 1, y - 3 + k, 2 * halb - 1, 1, NACHT)
    bild.rechteck(x - 3, y + 3, 7, 1, SOCKEL)
    bild.rechteck(x - 4, y + 4, 9, 1, SOCKEL)
    bild.rechteck(x - 2, y - 1, 3, 1, DACH)         # drinnen steht dasselbe Haus
    bild.setze(x - 1, y - 2, DACH)
    bild.rechteck(x - 2, y, 3, 2, HAUS)
    bild.setze(x - 1, y + 1, LICHT)
    bild.setze(x + 2, y, TANNE)
    bild.rechteck(x + 2, y + 1, 1, 1, TANNE)
    bild.rechteck(x - 3, y + 2, 7, 1, SCHNEE)
    wirbelt = SANFT <= f < PAUSE + 14 or WILD <= f < STEHT_T
    if wirbelt:
        for k in range(4 if f < WILD else 6):
            w = k * 2.4 + f * (0.25 if f < WILD else 0.5)
            bild.setze(x + 2.4 * math.cos(w), y - 0.2 + 1.7 * math.sin(w), SCHNEE)
    # das Kind
    zeilen = list(STEHT)
    kx, hopst = 54, 0
    if f < NIMMT or f >= STEHT_T:
        zeilen[7] = ".gjjjjg."
    if PAUSE + 6 <= f < WILD - 6 or STELLT - 4 <= f < STELLT + 8:           # es staunt
        zeilen[5] = "..rrhh.."
    if WILD <= f < STELLT - 6:                      # und lacht beim Schütteln
        zeilen[3] = ".hkhkha."
        zeilen[5] = ".hrrhh.."
        hopst = (f // 3) % 2
    bild.figur(kx + (1 if dx < 0 else 0), 4 - hopst, zeilen, KF)
    if halten > 0.3:                                # beide Hände an der Kugel
        bild.linie(kx + 1, 10 - hopst, x + 5, y + 3, KF["j"])
        bild.rechteck(x + 4, y + 2, 2, 2, KF["h"])


bilder = szene("kammer", [],
    [eff("ausruf", PAUSE + 6, 18, 36, 2), eff("ausruf", STELLT - 2, 14, 36, 2)],
    ende=240, hinten=hinten, extra=extra)
