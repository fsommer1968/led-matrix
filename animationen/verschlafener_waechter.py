"""Der Nachtwächter ist auf der Bank eingenickt und verschläft, wie die Turmuhr auf Mitternacht springt und die ersten Raketen platzen. Erst ein gewaltiger Knall reißt ihn hoch, er schaut erschrocken zur Uhr und läutet dann hastig seine Glocke hinterher, während das Feuerwerk längst in vollem Gang ist."""
import math

from szene import eff, gestalt, blume, schnarchen, szene
from _winterbild import winterhimmel

NAME = "verschlafener_waechter"
TITEL = "Verschlafen"
MODELL = "Opus 5.5"

MITTERNACHT, KNALL, LAEUTET, FERTIG = 60, 112, 136, 206
UX, UY = 5, 4                                       # Mitte des Zifferblatts
BX = 18                                             # linke Kante der Bank
TURM, DACH, BLATT, ZEIGER = (45, 45, 70), (30, 30, 50), (200, 195, 150), (20, 20, 30)
HOLZ, GLOCKE = (80, 40, 8), (255, 190, 0)
FARBEN = ((255, 0, 160), (0, 200, 255), (120, 255, 80), (255, 220, 0), (255, 40, 20), (170, 0, 255))
_, F = gestalt("nachtwaechter")
F = dict(F, k=(0, 0, 0))
STEHT = ["...ccc...", "..ccccc..", "...dde...", "...ddd...", "..ccccc..", "..ffffffd", "..fffff..", "..fffff..",
         "...g.g...", "...g.g..."]
SITZT = STEHT[:7] + ["..fffggg.", "......g..", "......g.."]
SCHLAEFT = ["........."] + [z.replace("e", "d") for z in SITZT[:4]] + SITZT[5:]   # Kinn auf der Brust


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        b.rechteck(0, 0, 11, 13, TURM)                  # der Kirchturm mit Uhr
        b.rechteck(0, 0, 11, 1, DACH)
        b.rechteck(3, 9, 3, 4, DACH)
        b.kreis(UX, UY, 2.2, BLATT)
        b.rechteck(BX, 12, 11, 1, HOLZ)                 # die Bank, von der Seite
        b.rechteck(BX, 8, 1, 4, HOLZ)
        b.setze(BX + 1, 13, HOLZ)
        b.setze(BX + 9, 13, HOLZ)
    w = min(1, f / MITTERNACHT) * math.pi / 2 - math.pi / 2 if f < MITTERNACHT else 0
    glanz = MITTERNACHT <= f < MITTERNACHT + 16 and (f // 3) % 2
    if glanz:
        bild.kreis(UX, UY, 2.2, GLOCKE)                 # Mitternacht: die Uhr leuchtet auf
    bild.setze(UX, UY, ZEIGER)
    bild.setze(UX, UY - 1, ZEIGER)                      # Stundenzeiger steht auf zwölf
    for r in (1, 2):                                    # Minutenzeiger wandert hinauf
        bild.setze(UX + r * math.cos(w - math.pi / 2), UY + r * math.sin(w - math.pi / 2), ZEIGER)
    for k, t in enumerate(range(MITTERNACHT + 6, 236, 16)):   # Feuerwerk über den Dächern
        if t != KNALL:
            blume(bild, f, t, 40 + (k * 9) % 20, 3 + k % 3, FARBEN[k % len(FARBEN)], 3 + k % 2)
    blume(bild, f, KNALL - 4, 36, 4, (255, 255, 230), 7)


def extra(bild, f, leer):
    if f < LAEUTET:
        bild.rechteck(BX + 9, 10, 2, 2, GLOCKE)          # die Glocke liegt noch auf der Bank
    if f < KNALL:
        bild.figur(BX + 2, 4, SCHLAEFT, F)
        schnarchen(bild, f, BX + 8, 1)
        return
    if f < LAEUTET:                                     # aufgeschreckt, Blick zur Uhr
        hoch = 2 if f < KNALL + 4 else 0
        bild.figur(BX + 9, 4 - hoch, STEHT, F, spiegeln=f >= KNALL + 8)
        return
    if f < FERTIG:                                      # läutet hastig hin und her
        u = f - LAEUTET
        x = round(BX + 9 + 12 * (0.5 - 0.5 * math.cos(u / 12)))
        y = 4 - (f // 3) % 2
        links = math.sin(u / 12) < 0
        bild.figur(x, y, STEHT, F, spiegeln=links)
        hx = x if links else x + 8
        s = 1 if (f // 2) % 2 else -1
        gx = hx + (-2 if links else 1)
        bild.rechteck(gx, y + 3 + s // 2, 2, 2, GLOCKE)     # die Glocke schwingt wild
        bild.setze(gx + (0 if s > 0 else 1), y + 5 + s // 2, (255, 255, 200))
        if f % 4 < 2:
            for dy in (-1, 0, 1):
                bild.setze(gx + (-2 if links else 3), y + 4 + dy, (255, 255, 200))
        return
    bild.figur(BX + 9, 4, STEHT, F)                     # geschafft, er schnauft durch
    bild.rechteck(BX + 17, 9, 2, 2, GLOCKE)


bilder = szene("kammer", [],
    [eff("ausruf", KNALL + 2, 12, BX + 19, 1), eff("frage", KNALL + 10, 14, BX + 6, 1),
     eff("herz", FERTIG + 6, 24, BX + 14, 2)],
    ende=240, hinten=hinten, extra=extra)
