"""Der Kater jagt die Maus quer durch die verschneite Silvesternacht, doch als um Mitternacht die erste Rakete platzt, bleiben beide wie angewurzelt stehen. Seite an Seite schauen sie friedlich dem Feuerwerk zu, und kaum ist der letzte Funke verglüht, saust die Maus davon und die Jagd geht weiter."""
from szene import blume, eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "mitternachtsfrieden"
TITEL = "Mitternachtsfrieden"
MODELL = "Opus 5.5"

MF = {"m": (150, 150, 170), "p": (255, 110, 150), "c": (10, 10, 20), "k": (255, 110, 150), "t": (255, 110, 150)}
MAUS = (["...p..", ".mmmcm", "tmmmmmk", "..m.m.."], ["...p..", ".mmmcm", "tmmmmmk", "...m.m."])
KNALL, SITZT, VORBEI, FLUCHT, HINTERHER = 62, 84, 184, 200, 208
# Wege (Bild, linke Kante, 0)
MAUSWEG = [(0, -10, 0), (KNALL - 4, 38, 0), (KNALL + 26, 38, 0), (SITZT + 6, 34, 0), (FLUCHT, 34, 0), (232, 72, 0)]
KATERWEG = [(0, -36, 0), (KNALL - 2, 16, 0), (KNALL + 10, 16, 0), (SITZT, 24, 0), (HINTERHER, 24, 0), (238, 74, 0)]
RAKETEN = ((KNALL, 50, 4, (255, 210, 60), 4), (96, 42, 3, (255, 0, 160), 3), (114, 56, 4, (0, 200, 255), 3),
           (132, 46, 2, (0, 220, 90), 3), (150, 54, 3, (255, 0, 160), 4), (166, 40, 4, (255, 210, 60), 3))


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def extra(bild, f, leer):
    for t, x, y, farbe, r in RAKETEN:
        if t - 12 <= f < t:                         # Rakete steigt auf
            ry = round(13 - (13 - y) * (f - t + 12) / 12)
            bild.setze(x, ry, (255, 200, 80))
            bild.setze(x, ry + 1, (120, 60, 0))
        blume(bild, f, t, x, y, farbe, r)
    kx = round(pfad(f, KATERWEG)[0])
    if f < KNALL - 2 or f >= HINTERHER:             # rennt in großen Sätzen
        zeilen, farben = gestalt("kater", "rennt", (f // 3) % 2)
        bild.figur(kx, 13 - len(zeilen) + 1 - (1 if (f // 3) % 2 else 0), zeilen, farben)
    elif f < SITZT:                                 # bleibt stehen, starrt hinauf und schleicht näher
        zeilen, farben = gestalt("kater", "steht") if f < KNALL + 10 else gestalt("kater", "geht", (f // 4) % 2)
        bild.figur(kx, 13 - len(zeilen) + 1, zeilen, farben)
    else:                                           # sitzt neben der Maus und schaut zu
        zeilen, farben = gestalt("kater", "sitzt", (f // 12) % 2)
        bild.figur(kx + 2, 13 - len(zeilen) + 1, zeilen, farben)
    mx = round(pfad(f, MAUSWEG)[0])
    laeuft = f < KNALL - 4 or KNALL + 26 <= f < SITZT + 6 or f >= FLUCHT
    zeilen = MAUS[(f // 2) % 2 if laeuft else 0]
    zurueck = KNALL + 26 <= f < SITZT + 6           # geht ein paar Schritte zum Kater zurück
    schaut = VORBEI <= f < FLUCHT                   # dreht sich zum Kater um
    bild.figur(mx, 10, zeilen, MF, spiegeln=zurueck or schaut)


bilder = szene("kammer", [],
    [eff("ausruf", KNALL + 2, 14, 42, 4), eff("ausruf", KNALL + 2, 14, 24, 1), eff("herz", 124, 36, 35, 4),
     eff("ausruf", FLUCHT - 10, 12, 37, 4)],
    ende=240, hinten=hinten, extra=extra)
