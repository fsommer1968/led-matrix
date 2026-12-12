"""Ein Schwarzwälder spaltet aus einem Holzklotz Schindel um Schindel. Damit deckt er Reihe für Reihe das Dach, gerade rechtzeitig, bevor der Schnee kommt."""
from basis import WEISS
from szene import eff, szene, zwischen

NAME = "schindelmacher"
TITEL = "Der Schindelmacher"
MODELL = "Opus 5.5"

SPALTEN, TRAGEN, DECKEN, SCHNEE = 10, 96, 116, 212
MANN = ["..kk..", ".kkkk.", "kkkkkk", "..hh..", "..ha..", ".rrrr.", "hrrrrh", ".rrrr.", ".bbbb.", ".b..b.", ".k..k."]
FM = {"k": (20, 20, 30), "h": (214, 173, 143), "a": (0, 0, 0), "r": (220, 20, 30), "b": (40, 40, 60)}
HELL, DUNKEL = (215, 160, 90), (160, 105, 55)
DACH = [(y, 47 - 2 * (y - 2), 48 + 2 * (y - 2)) for y in range(2, 11)]    # Zeile, von, bis
SCHLAEGE = [SPALTEN + 8 * k for k in range(10)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, (4, 6, 30))
        b.rechteck(0, 13, 64, 1, (215, 225, 250))
        b.rechteck(0, 14, 64, 2, (120, 130, 175))
        b.rechteck(36, 10, 24, 3, (190, 175, 150))     # Haus mit Dachstuhl
        b.rechteck(46, 11, 3, 2, (255, 200, 90))
        for y, a, e in DACH:
            b.setze(a, y, (110, 70, 34))
            b.setze(e, y, (110, 70, 34))
        b.rechteck(8, 11, 5, 2, (130, 85, 45))         # Hackklotz


def extra(bild, f, leer):
    gedeckt = 0 if f < DECKEN else min(len(DACH), (f - DECKEN) // 10 + 1)
    for i, (y, a, e) in enumerate(reversed(DACH)):     # Reihe für Reihe von unten
        if i < gedeckt:
            for x in range(a + 1, e):
                bild.setze(x, y, HELL if (x + y) // 2 % 2 else DUNKEL)
    if f >= SCHNEE:                                     # Schnee auf dem fertigen Dach
        for y, a, e in DACH[: min(len(DACH), (f - SCHNEE) // 4 + 1)]:
            bild.setze(a + 1, y, WEISS)
            bild.setze(e - 1, y, WEISS)
            if y == 2:
                bild.rechteck(a, y, e - a + 1, 1, WEISS)
    gespalten = sum(1 for t in SCHLAEGE if f >= t + 3)
    if f < TRAGEN:                                      # der Stapel Schindeln
        for k in range(gespalten):
            bild.rechteck(1 + (k % 2), 12 - k // 2 if k < 12 else 7, 4, 1, HELL if k % 2 else DUNKEL)
    if f < TRAGEN:
        mx = 14
        oben = any(0 <= t - f < 4 for t in SCHLAEGE)
        bild.figur(mx, 3, MANN, FM, spiegeln=True)
        if oben:
            bild.linie(mx - 1, 8, mx - 2, 4, (150, 100, 50))
            bild.rechteck(mx - 3, 3, 3, 2, (120, 120, 130))
        else:
            bild.linie(mx - 1, 9, mx - 4, 10, (150, 100, 50))
            bild.rechteck(mx - 6, 10, 3, 2, (120, 120, 130))
        for t in SCHLAEGE:
            if 0 <= f - t < 3:
                bild.setze(10, 9, WEISS)
                bild.setze(7, 10, WEISS)
    else:
        mx = round(zwischen(f, TRAGEN, DECKEN, 14, 30))
        hopp = f // 4 % 2 if f < DECKEN else 0
        jubel = f >= SCHNEE + 8
        bild.figur(mx, 3 - hopp, MANN, FM)
        if f < DECKEN:
            bild.rechteck(mx - 1, 1 - hopp, 4, 2, HELL)
        elif not jubel:                                 # er klopft die Schindeln fest
            hoch = f // 5 % 2
            bild.linie(mx + 6, 9, mx + 8, 6 + hoch * 2, (150, 100, 50))
        else:
            bild.setze(mx, 8, (214, 173, 143))
            bild.setze(mx + 5, 8, (214, 173, 143))
            bild.setze(mx - 1, 7, (214, 173, 143))
            bild.setze(mx + 6, 7, (214, 173, 143))
    if f >= SCHNEE:                                     # Schneefall
        for k in range(10):
            x, y = (k * 13 + f // 3) % 64, (k * 7 + f // 2) % 13
            bild.setze(x, y, (200, 210, 240))


bilder = szene("kammer", [], [eff("stern", DECKEN + 92, 18, 47, 0), eff("herz", SCHNEE + 12, 24, 33, 0)], ende=246, hinten=hinten, extra=extra)
