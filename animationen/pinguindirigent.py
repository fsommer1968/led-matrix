"""Der Pinguin steht auf dem Eisberg und schwingt die Flossen wie ein Dirigent, und links und rechts platzen die Raketen genau im Takt. Bei der Verbeugung kippt er rücklings ins Wasser und taucht prustend wieder auf."""
from szene import blume, eff, gestalt, szene
from _winterbild import winterhimmel

NAME = "pinguindirigent"
TITEL = "Der Feuerwerksdirigent"
MODELL = "Opus 5.5"

FLOSSE = (110, 140, 255)
WASSER, WELLE, EIS, EIS_S = (0, 30, 100), (40, 90, 170), (190, 235, 255), (90, 160, 220)
PX = 28                                             # linke Kante des Pinguins
STEHT, PF = gestalt("pinguin", "steht")
TAKT, _ = gestalt("pinguin", "jubelt", 0)
# rücklings gekippt: Kopf nach links, Bauch nach oben (um 90° gegen den Uhrzeiger gedreht)
KIPPT = ["".join(z[len(z) - 1 - r] for z in STEHT) for r in range(len(STEHT[0]))]
KIPPT = [z for z in KIPPT if z.strip(".")]
FARBEN = ((255, 0, 160), (0, 200, 255), (255, 200, 0), (0, 230, 80), (190, 90, 255), (255, 60, 0), (255, 255, 255))
SCHLAG, ERSTER, SCHLAEGE = 22, 18, 7                # alle 22 Bilder ein Schlag
VERBEUGT, KIPP, PLATSCH = 170, 190, 202


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=12)
        b.rechteck(0, 12, 64, 4, WASSER)
    for x in range(3, 64, 9):                       # Wellen
        bild.rechteck(x + (f // 16) % 3, 13 + (x // 9) % 2, 2, 1, WELLE)


def eisberg(bild):
    for i, (a, w) in enumerate(((1, 12), (0, 14), (0, 14))):
        bild.rechteck(PX - 3 + a, 10 + i, w, 1, EIS)
        bild.setze(PX - 3 + a + w - 1, 10 + i, EIS_S)
    bild.rechteck(PX - 2, 13, 12, 1, EIS_S)


def extra(bild, f, leer):
    for k in range(SCHLAEGE):                       # Raketen im Takt, abwechselnd rechts und links
        t = ERSTER + k * SCHLAG
        rechts = k % 2 == 0
        blume(bild, f, t + 4, 52 if rechts else 11, 4 + k % 2, FARBEN[k], 4)
    eisberg(bild)
    if f < ERSTER:
        bild.figur(PX, 0, STEHT, PF)
    elif f < VERBEUGT:
        k = (f - ERSTER) // SCHLAG                  # Flosse hoch, zur Seite des nächsten Knalls
        hoch = (f - ERSTER) % SCHLAG < 10
        links = k % 2 == 1
        bild.figur(PX, 0, TAKT if hoch else STEHT, PF, spiegeln=links)
        if hoch:                                    # die Flosse schwingt hoch zur Seite des Knalls
            d = -1 if links else 1
            x = PX + (0 if links else 7)
            for i in range(3):
                bild.setze(x + d * i, 6 - i, FLOSSE)
    elif f < KIPP:                                  # Verbeugung: der Oberkörper neigt sich vor
        tief = 1 if f - VERBEUGT < 6 else 2
        bild.figur(PX + tief, tief, STEHT[:6], PF)
        bild.figur(PX, 6, STEHT[6:], PF)
    elif f < PLATSCH:                               # kippt rücklings vom Eisberg
        p = (f - KIPP) / (PLATSCH - KIPP)
        bild.figur(round(PX - 4 - 10 * p), round(2 + 8 * p * p), KIPPT, PF)
    elif f < PLATSCH + 16:                          # Platsch
        u = f - PLATSCH
        for dx, h in ((-3, 3), (0, 5), (3, 3), (-5, 1), (5, 1)):
            hy = 11 - max(0, h - abs(u - 5) * h // 6)
            bild.setze(PX - 11 + dx, hy, (235, 240, 255))
    else:                                           # taucht wieder auf und prustet
        h = min(6, 1 + (f - PLATSCH - 16) // 3)
        bild.figur(PX - 15, 12 - h, STEHT[:h], PF)


bilder = szene("kammer", [],
    [eff("stern", VERBEUGT, 18, PX + 3, 0), eff("ausruf", KIPP, 12, PX + 2, 0),
     eff("note", PLATSCH + 30, 26, PX - 14, 0)],
    ende=240, hinten=hinten, extra=extra)
