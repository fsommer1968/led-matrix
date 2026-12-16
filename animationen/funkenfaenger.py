"""Das Kind hält in der Silvesternacht eine sprühende Wunderkerze, und der Kater schleicht sich heran und schaut gebannt zu. Immer wieder stellt er sich auf und schlägt mit der Tatze nach den Funken, und als er endlich einen erwischt, ist die Pfote leer."""
import math

from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "funkenfaenger"
TITEL = "Funken fangen"
MODELL = "Opus 5.5"

KIND = gestalt("kind_rot", "winkt")
SITZT, LAUERT, AUFRECHT = gestalt("kater", "sitzt"), gestalt("kater", "lauert"), gestalt("kater", "aufgerichtet")
TX, TY = 20, 3                                      # Spitze der Wunderkerze
STAB = (150, 150, 160)
FUNKEN = [(255, 255, 230), (255, 230, 90), (255, 150, 0)]
HER, DA, LETZTER, FAENGT = 30, 66, 176, 204
KATERWEG = [(0, 38, 0), (HER, 38, 0), (DA, 23, 0), (240, 23, 0)]
SCHLAEGE = [(78, 92), (104, 116), (126, 134), (142, 154), (FAENGT - 6, FAENGT + 26)]   # aufgerichtet, Tatze erhoben


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        b.linie(17, 6, TX - 1, TY + 1, STAB)


def extra(bild, f, leer):
    bild.figur(10, 6, *KIND)
    # sprühende Funken: fliegen von der Spitze weg und sinken dabei
    for k in range(9):
        u = (f + k * 4) % 12
        w = k * 1.9 + (f + k * 4) // 12 * 2.3
        x, y = TX + u * 0.45 * math.cos(w), TY + u * 0.35 * math.sin(w) + u * u * 0.04
        bild.setze(x, y, FUNKEN[min(2, u // 4)])
    bild.setze(TX, TY, FUNKEN[0])
    # der eine Funke, der langsam herabschwebt
    if LETZTER <= f < FAENGT:
        p = (f - LETZTER) / (FAENGT - LETZTER)
        x, y = round(TX + 1 + p * 2 + math.sin(f / 4)), round(TY + 1 + p * 4)
        for dx, dy in ((0, 0), (1, 0), (0, 1), (1, 1)):
            bild.setze(x + dx - 1, y + dy - 1, FUNKEN[0] if (dx + dy) % 2 else FUNKEN[1])
    kx = round(pfad(f, KATERWEG)[0])
    if HER <= f < DA:
        bild.figur(kx - 3, 8, *LAUERT, spiegeln=True)            # schleicht geduckt heran
    elif any(a <= f < b for a, b in SCHLAEGE):
        bild.figur(kx, 5, *AUFRECHT, spiegeln=True)             # steht auf, Tatze nach den Funken
        if f >= FAENGT and (f // 8) % 2:                         # schaut auf die leere Pfote
            bild.setze(kx + 1, 7, (255, 105, 0))
    else:
        bild.figur(kx, 7, *SITZT, spiegeln=True)


bilder = szene("kammer", [],
    [eff("ausruf", LETZTER + 2, 12, 28, 1), eff("frage", FAENGT + 6, 28, 28, 0), eff("herz", FAENGT + 18, 30, 11, 0)],
    ende=240, hinten=hinten, extra=extra)
