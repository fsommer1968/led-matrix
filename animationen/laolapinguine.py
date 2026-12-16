"""Unter dem Silvesterfeuerwerk machen die Pinguine eine Welle, einer nach dem anderen springt mit hochgerissenen Flügeln auf. Nur der letzte schläft und lässt die Welle zweimal verpuffen, bis ihn der große Knall weckt und die dritte Welle endlich bis ans Ende läuft."""
import math

from szene import eff, gestalt, blume, schnarchen, szene
from _winterbild import winterhimmel

NAME = "laolapinguine"
TITEL = "Die Pinguinwelle"
MODELL = "Opus 5.5"

XS = (2, 14, 26, 38, 50)                            # linke Kanten der Pinguine
WELLEN, ABSTAND, SPRUNG = (24, 72, 176), 6, 10
SCHUBS, KNALL = 104, 136
FARBEN = ((255, 0, 160), (255, 220, 0), (0, 200, 255), (120, 255, 80))
STEHT = gestalt("pinguin")
SCHLAEFT = (["........"] + STEHT[0][:3] + [z.replace("k", "s") for z in STEHT[0][4:]], STEHT[1])   # Mütze über den Augen


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
    for k, t in enumerate(range(8, 232, 26)):          # kleine Raketen über den Köpfen
        if not KNALL - 20 < t < KNALL + 20:
            blume(bild, f, t, 11 + 12 * (k % 4), 2 + k % 2, FARBEN[k % 4], 3)
    blume(bild, f, KNALL, 32, 4, (255, 240, 180), 9)    # der große Knall
    blume(bild, f, KNALL + 4, 20, 3, (255, 60, 40), 6)
    blume(bild, f, KNALL + 8, 44, 3, (0, 200, 255), 6)


def extra(bild, f, leer):
    wach = f >= KNALL + 4
    for i, x in enumerate(XS):
        letzter = i == len(XS) - 1
        hoch = 0
        for w in WELLEN:
            if letzter and w < KNALL:
                continue
            u = f - w - i * ABSTAND
            if 0 <= u < SPRUNG:
                hoch = round(3 * math.sin(math.pi * u / SPRUNG))
        if letzter and KNALL + 4 <= f < KNALL + 12:      # schreckt hoch
            hoch = 2
        if i == 3 and SCHUBS <= f < SCHUBS + 20 and (f // 5) % 2:
            x += 4                                       # der Nachbar stupst ihn an
        if letzter and not wach:
            zeilen, farben = SCHLAEFT
            bild.figur(x, 4, zeilen, farben)
        else:
            haltung = "jubelt" if hoch or (f >= 230) else "steht"
            bild.figur(x, 4 - hoch, *gestalt("pinguin", haltung))
    if f < KNALL:
        schnarchen(bild, f, XS[-1] + 7, 0)


bilder = szene("kammer", [],
    [eff("frage", 96, 30, XS[3] + 4, 0), eff("ausruf", KNALL + 4, 14, XS[-1] + 4, 0),
     eff("herz", 212, 28, XS[-1] + 4, 3), eff("herz", 218, 22, XS[0] + 4, 3)],
    ende=240, hinten=hinten, extra=extra)
