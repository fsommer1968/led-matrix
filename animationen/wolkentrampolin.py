"""Der kleine Engel hüpft auf einer Wolke wie auf einem Trampolin und kommt mit jedem Sprung ein Stück höher. Beim letzten Satz stupst er mit dem Kopf an einen blassen Stern, der daraufhin hell aufleuchtet."""
import math

from szene import eff, gestalt, sternchen, szene

NAME = "wolkentrampolin"
TITEL = "Wolkentrampolin"
MODELL = "Opus 5.5"

HIMMEL, FUNKEL = (4, 6, 30), (110, 110, 150)
WOLKE, KANTE = (140, 150, 195), (215, 225, 250)
MX = 32                                             # Mitte von Engel und Stern
EX, SY = MX - 3, 1                                  # linke Kante des Engels, Zeile des Sterns
BLASS, BLASS_MITTE = (70, 60, 10), (110, 95, 20)
FARBEN = gestalt("engel")[1]
RUHE = ["..ggg..", "..hhh..", ".fwwwf.", "ffwwwff", "..www.."]       # Flügel unten
FLATTERN = ["..ggg..", "f.hhh.f", "ffwwwff", ".fwwwf.", "..www.."]   # Flügel oben
HOCH = (1.5, 2.5, 3.5, 4.5, 6, 2, 1)                # Sprunghöhen; beim fünften stößt er an den Stern
DRUCK = 6                                           # so lange drückt er die Wolke ein
START = 26


def spruenge():
    """Liste (Beginn des Eindrückens, Absprung, Landung, Höhe)."""
    t, liste = START, []
    for h in HOCH:
        dauer = round(2 * math.sqrt(2 * h / 0.085))
        liste.append((t, t + DRUCK, t + DRUCK + dauer, h))
        t += DRUCK + dauer
    return liste


SPRUENGE = spruenge()
STUPS = (SPRUENGE[4][1] + SPRUENGE[4][2]) // 2      # Scheitel des fünften Sprungs


def zustand(f):
    """(Höhe über der Wolke, Wolke eingedrückt?) im Bild f."""
    for t, ab, an, h in SPRUENGE:
        if t <= f < ab:
            return 0, True
        if ab <= f < an:
            p = (f - ab) / (an - ab)
            return 4 * h * p * (1 - p), False
    return 0, False


def wolke(bild, gedrueckt):
    for y, (a, b), (c, d) in ((11, (18, 21), (43, 46)), (12, (16, 23), (41, 48)), (13, (15, 25), (39, 49))):
        bild.rechteck(a, y, b - a + 1, 1, WOLKE)
        bild.rechteck(c, y, d - c + 1, 1, WOLKE)
    bild.rechteck(15, 14, 35, 1, WOLKE)
    bild.rechteck(14, 15, 37, 1, WOLKE)
    for a, b in ((18, 21), (43, 46)):                   # helle Oberkante der Bäusche
        bild.rechteck(a, 11, b - a + 1, 1, KANTE)
    for x, y in ((16, 12), (17, 12), (22, 12), (23, 12), (15, 13), (24, 13), (25, 13),
                 (41, 12), (42, 12), (47, 12), (48, 12), (39, 13), (40, 13), (49, 13)):
        bild.setze(x, y, KANTE)
    if gedrueckt:                                       # die Mitte gibt nach wie ein Sprungtuch
        bild.rechteck(26, 14, 13, 1, HIMMEL)
        bild.rechteck(26, 15, 13, 1, KANTE)
        bild.setze(26, 14, KANTE)
        bild.setze(38, 14, KANTE)
    else:
        bild.rechteck(26, 14, 13, 1, KANTE)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, HIMMEL)
        for x, y in ((5, 3), (13, 9), (51, 2), (59, 8), (45, 6), (21, 4)):
            b.setze(x, y, FUNKEL)


def stern(bild, f):
    if f < STUPS:                                       # blass, flackert nur ein wenig
        farbe = BLASS if (f // 9) % 5 else (40, 34, 6)
        sternchen(bild, MX, SY, farbe=farbe)
        bild.setze(MX, SY, BLASS_MITTE)
        return
    sternchen(bild, MX, SY)
    bild.setze(MX, SY, (255, 255, 255))
    u = f - STUPS
    if u < 24 or (f // 6) % 8 == 0:                     # strahlt beim Aufleuchten und blinkt danach ab und zu
        r = 2 if u < 24 and (u // 3) % 2 else 1 + (u < 24)
        for dx, dy in ((-r, -r), (r, -r), (-r, r), (r, r)):
            bild.setze(MX + dx, SY + dy, (255, 240, 150))
        if u < 24:
            for dx in (-3, 3):
                bild.setze(MX + dx, SY, (255, 200, 0))


def extra(bild, f, leer):
    h, gedrueckt = zustand(f)
    wolke(bild, gedrueckt)
    stern(bild, f)
    oben = round(9 - h) + (1 if gedrueckt else 0)
    if h > 0.6:
        zeilen = FLATTERN if (f // 3) % 2 else RUHE
    elif f >= SPRUENGE[-1][2] + 10:                     # danach freut er sich und flattert
        zeilen = FLATTERN if (f // 6) % 2 else RUHE
    else:
        zeilen = RUHE
    bild.figur(EX, oben, zeilen, FARBEN)


bilder = szene("kammer", [],
    [eff("frage", 8, 18, MX + 5, 3), eff("funken", STUPS + 2, 30, MX, 3),
     eff("herz", SPRUENGE[-1][2] + 14, 40, MX + 9, 5), eff("herz", SPRUENGE[-1][2] + 60, 40, MX - 9, 5)],
    ende=240, hinten=hinten, extra=extra)
