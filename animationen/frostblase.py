"""In der klirrenden Kälte pustet das Kind eine Seifenblase, und mitten in der Luft gefriert sie zu einer glitzernden Eiskugel. Die Kugel fällt in den Schnee, rollt bis vor den Schneemann und zerspringt dort in lauter Flocken, die ihm sogar auf den Hut rieseln."""
import math

from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "frostblase"
TITEL = "Die gefrorene Seifenblase"
MODELL = "Opus 5.5"

KIND, KIND_JUBEL = gestalt("kind_pink"), gestalt("kind_pink", "jubelt")
MANN = gestalt("schneemann")
MX = 47                                             # linke Kante des Schneemanns
RING, STAB = (255, 210, 0), (255, 150, 0)
SCHIMMER = ((255, 0, 160), (0, 200, 255), (170, 0, 255), (0, 255, 170))
EIS, KERN, FROST, GLANZ = (205, 235, 255), (40, 80, 160), (140, 195, 255), (255, 255, 255)
FLOCKE = ((240, 245, 255), (170, 210, 255))
BLASEN = ([".x.", "x.x", ".x."],
          [".xxx.", "x...x", "x...x", "x...x", ".xxx."],
          ["..xxx..", ".x...x.", "x.....x", "x.....x", "x.....x", ".x...x.", "..xxx.."])
PUSTET, LOS, FRIERT, FERTIG, FAELLT, AUF, ROLLT, PLATZT = 20, 56, 100, 116, 136, 150, 156, 188
# (Bild, linke Kante, obere Zeile) der großen Blase bzw. Kugel
FLUG = [(LOS, 11, 6), (80, 18, 3), (FRIERT, 24, 1), (FAELLT, 25, 1)]
GEHT = [(0, 3, 0), (ROLLT, 3, 0), (PLATZT, 17, 0), (240, 17, 0)]
# Flocken: Winkel nach oben (Grad), Weite, Fallgeschwindigkeit; dazu zwei Wege bis auf den Hut
SPLITTER = [(15, 7, .10), (35, 6, .14), (55, 7, .09), (75, 5, .12), (95, 6, .11), (115, 7, .13), (135, 6, .10),
            (160, 6, .12), (25, 3, .15), (65, 3, .13), (105, 3, .14), (150, 3, .12)]
HUT = [[(PLATZT, 44, 9), (PLATZT + 8, 48, 0), (PLATZT + 30, 50, 1)],
       [(PLATZT, 44, 9), (PLATZT + 9, 55, 0), (PLATZT + 36, 53, 1)],
       [(PLATZT, 44, 9), (PLATZT + 8, 51, -1), (PLATZT + 42, 52, 1)]]


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)
        b.figur(MX, 2, *MANN, spiegeln=True)        # schaut nach links, zum Kind hin


def blase(bild, f, x, y, muster, frost):
    """Seifenblase (frost=0) bis Eiskugel (frost=1): Rand, Füllung, Glanzpunkt."""
    n = len(muster)
    for dy, z in enumerate(muster):
        for dx, c in enumerate(z):
            if c == "x":
                if frost >= 1 or (dx + dy) / (2 * n) < frost:
                    farbe = EIS
                else:
                    farbe = SCHIMMER[(dx + 2 * dy + f // 4) % 4]
                bild.setze(x + dx, y + dy, farbe)
    if n < 7:
        return
    for dy in range(1, 6):                          # Füllung wächst von links oben zu
        links, rechts = (2, 4) if dy in (1, 5) else (1, 5)
        for dx in range(links, rechts + 1):
            if (dx + dy) / 12 < frost:
                bild.setze(x + dx, y + dy, KERN)
    if frost >= 1:                                   # Eisblume, im Rollen dreht sie sich
        lage = 0 if f < ROLLT else (f - ROLLT) // 4 % 2
        striche = ((1, 1), (-1, -1), (1, -1), (-1, 1)) if lage else ((1, 0), (-1, 0), (0, 1), (0, -1))
        for dx, dy in striche:
            bild.setze(x + 3 + dx, y + 3 + dy, FROST)
        bild.setze(x + 3, y + 3, FROST)
    bild.setze(x + 2, y + 2, GLANZ)


def kugel_ort(f):
    if f < FAELLT:
        x, y = pfad(f, FLUG)
        return round(x), round(y + (math.sin(f / 6) if f < FRIERT else 0))
    if f < AUF:                                     # fällt immer schneller und treibt nach rechts
        p = (f - FAELLT) / (AUF - FAELLT)
        return round(25 + 4 * p), round(1 + 6 * p * p)
    if f < ROLLT:                                   # kleiner Hopser im Schnee
        return 29 + (f - AUF) // 3, 6 if 1 <= f - AUF < 5 else 7
    p = (f - ROLLT) / (PLATZT - ROLLT)              # rollt aus bis an den Schneemann
    return round(31 + 9 * (1 - (1 - p) ** 2)), 7


def flocken(bild, f):
    u = f - PLATZT
    for k, (w, weite, fall) in enumerate(SPLITTER):
        w = math.radians(w)
        p = min(1, u / 8)
        x = 43.5 + weite * math.cos(w) * p
        y = 10 - weite * math.sin(w) * p
        if u > 8:                                   # rieseln langsam und schaukelnd herab
            y += (u - 8) * fall
            x += math.sin((u - 8) / 7 + k)
        if y < 12.5:
            bild.setze(round(x), round(y), FLOCKE[k % 2])


def extra(bild, f, leer):
    x = round(pfad(f, GEHT)[0])
    laeuft = ROLLT <= f < PLATZT
    y = 6 - (1 if laeuft and (f // 4) % 2 else 0)
    jubel = f >= PLATZT + 6 and (f // 8) % 2
    if jubel:
        bild.figur(x, y, *KIND_JUBEL)
        for dx, dy in ((6, -2), (5, -1), (7, -1), (6, 0)):
            bild.setze(x + dx, y + dy, RING)
    else:
        bild.figur(x, y, *KIND)
        bild.setze(x + 6, y + 4, STAB)              # Pustestab vor dem Mund
        for dx, dy in ((7, 2), (6, 3), (8, 3), (7, 4)):
            bild.setze(x + dx, y + dy, RING)
    if PUSTET <= f < LOS:                           # Blase wächst am Ring
        stufe = min(2, (f - PUSTET) // 10)
        blase(bild, f, 11, 8 - stufe, BLASEN[stufe], 0)
    elif LOS <= f < PLATZT:
        bx, by = kugel_ort(f)
        frost = min(1, max(0, (f - FRIERT) / (FERTIG - FRIERT)))
        blase(bild, f, bx, by, BLASEN[2], frost)
        if FERTIG <= f < FAELLT and f % 10 < 3:     # glitzert in der Luft
            bild.setze(bx + 6 + (f // 10) % 2, by - (f // 10) % 2, GLANZ)
    elif PLATZT <= f < PLATZT + 60:
        if f < PLATZT + 4:                          # heller Splitterkranz
            for dx, dy in ((0, -3), (-3, 0), (3, 0), (-2, -2), (2, -2), (0, -1), (-1, 0), (1, 0)):
                bild.setze(43 + dx, 10 + dy, GLANZ)
        flocken(bild, f)
    if f >= PLATZT:                                 # zwei Flocken fliegen hoch und bleiben auf dem Hut liegen
        for weg in HUT:
            x, y = pfad(f, weg)
            bild.setze(round(x), round(y), FLOCKE[0])
    if f >= PLATZT + 42:                            # eine kleine Schneehaube auf dem Hut
        bild.rechteck(50, 1, 4, 1, FLOCKE[0])


bilder = szene("kammer", [],
    [eff("ausruf", FRIERT + 4, 14, 8, 0), eff("frage", FAELLT + 2, 18, 8, 0), eff("herz", PLATZT + 16, 40, 22, 1)],
    ende=240, hinten=hinten, extra=extra)
