"""Über dem Hund platzt eine Konfettirakete, und die bunten Schnipsel rieseln ihm aufs helle Fell, bis er ganz gesprenkelt dasteht. Da schüttelt er sich kräftig, das Konfetti fliegt nach allen Seiten, und nun sind die Katze und der Schneemann neben ihm bunt, nur er selbst ist wieder sauber."""
import math

from szene import eff, gestalt, blume, szene
from _winterbild import winterhimmel

NAME = "konfettischuettler"
TITEL = "Der Konfettischüttler"
MODELL = "Opus 5.5"

FARBEN = ((255, 0, 160), (255, 220, 0), (0, 200, 255), (120, 255, 80), (255, 40, 20), (170, 0, 255))
HX, HY = 24, 8                                      # Hund (linke obere Ecke)
KX, KY = 6, 6                                       # Katze
SX, SY = 46, 2                                      # Schneemann
RAKETE, PLATZ, LIEGT, SCHUETTEL, WEG = 20, 34, 76, 104, 124
HUND, KATZE, MANN = gestalt("hund"), gestalt("katze", "sitzt"), gestalt("schneemann")


def flecken(zeilen, x0, y0, zeichen, n, saat):
    """n gleichmäßig verteilte Stellen der Figur, auf denen Konfetti haften kann."""
    stellen = [(x0 + x, y0 + y) for y, z in enumerate(zeilen) for x, c in enumerate(z) if c in zeichen]
    return [stellen[(saat + k * 7) % len(stellen)] for k in range(n)]


AUF_HUND = flecken(HUND[0][1:4], HX, HY + 1, "a", 12, 3)
ZIELE = flecken(KATZE[0][3:], KX, KY + 3, "c", 6, 1) + flecken(MANN[0][6:11], SX, SY + 6, "w", 6, 2)


def schnipsel(k):
    """Wohin Schnipsel k nach dem Schütteln fliegt: die linke Hälfte zur Katze, die rechte zum Schneemann."""
    links = AUF_HUND[k][0] < HX + 6
    ziele = ZIELE[:6] if links else ZIELE[6:]
    return ziele[k % 6]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
    for k, t in enumerate((150, 196)):                  # ferne Raketen
        blume(bild, f, t, (24, 36)[k], 2, FARBEN[k + 1], 3)


def extra(bild, f, leer):
    bild.figur(KX, KY, *KATZE)
    bild.figur(SX, SY, *MANN)
    zittert = SCHUETTEL <= f < WEG - 4
    dx = (1 if (f // 2) % 2 else -1) if zittert else 0
    bild.figur(HX + dx, HY, *HUND)
    if RAKETE <= f < PLATZ:                             # die Konfettirakete steigt auf
        y = 7 - (f - RAKETE) * 5 // (PLATZ - RAKETE)
        bild.setze(HX + 6, y, (255, 200, 120))
        bild.setze(HX + 6, y + 1, (255, 90, 0))
    blume(bild, f, PLATZ, HX + 6, 2, (255, 255, 255), 4)
    for k, (zx, zy) in enumerate(AUF_HUND):
        farbe = FARBEN[k % len(FARBEN)]
        start = PLATZ + 4 + k * 3
        if f < start:
            continue
        if f < start + 24:                              # rieselt taumelnd herab
            p = (f - start) / 24
            x = zx + round(1.5 * math.sin(f / 3 + k))  * (1 - p)
            bild.setze(x, 2 + (zy - 2) * p, farbe)
        elif f < SCHUETTEL:                             # klebt im Fell
            bild.setze(zx, zy, farbe)
        elif f < WEG:                                   # fliegt im Bogen davon
            p = (f - SCHUETTEL) / (WEG - SCHUETTEL)
            tx, ty = schnipsel(k)
            bild.setze(zx + (tx - zx) * p, zy + (ty - zy) * p - 5 * math.sin(math.pi * p), farbe)
        else:                                           # die Nachbarn sind nun bunt
            bild.setze(*schnipsel(k), farbe)


bilder = szene("kammer", [],
    [eff("frage", LIEGT + 6, 20, HX + 10, 0), eff("ausruf", WEG + 2, 14, KX + 5, 0), eff("ausruf", WEG + 4, 14, SX - 2, 1),
     eff("herz", WEG + 30, 30, HX + 6, 3), eff("herz", WEG + 70, 30, HX + 2, 3)],
    ende=240, hinten=hinten, extra=extra)
