"""Zwei Wichtel ziehen am Knallbonbon, hin und her, bis es knallt und beide rückwärts umpurzeln. Heraus fliegt eine winzige goldene Papierkrone und landet genau auf dem Kopf der Katze."""
from szene import eff, gestalt, szene

NAME = "bonbonkrone"
TITEL = "Die Knallbonbonkrone"
MODELL = "Opus 5.5"

WAND, LEISTE, BODEN = (45, 20, 55), (80, 40, 90), (33, 11, 0)
BONBON, ENDE, STREIF = (220, 0, 120), (255, 200, 0), (255, 255, 255)
KRONE = ["k.k.k", "kkkkk"]
KRF = {"k": (255, 210, 0)}
WICHTEL, WF = gestalt("wichtel", "steht")
LIEGT, _ = gestalt("wichtel", "steht", liegend=True)
KATZE, KF = gestalt("katze", "sitzt")
KNALL, LANDET = 110, 140
KX = 48                                             # Katze


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, WAND)
        b.rechteck(0, 11, 64, 2, LEISTE)
        b.rechteck(0, 13, 64, 3, BODEN)


def extra(bild, f, leer):
    bild.figur(KX, 5, KATZE, KF)
    if f < KNALL:                                   # ziehen: hin und her
        d = (0, 1, 0, -1)[(f // 8) % 4] if f >= 20 else 0
        lx, rx = 10 + d, 29 + d
        bild.figur(lx, 5, WICHTEL, WF)
        bild.figur(rx, 5, WICHTEL, WF, spiegeln=True)
        bild.rechteck(lx + 5, 9, 2, 3, ENDE)        # Knallbonbon zwischen den Händen
        bild.rechteck(lx + 7, 9, 8, 3, BONBON)
        bild.rechteck(lx + 9, 9, 1, 3, STREIF)
        bild.rechteck(lx + 12, 9, 1, 3, STREIF)
        bild.rechteck(lx + 15, 9, 2, 3, ENDE)
    else:                                           # beide purzeln auf den Rücken
        u = f - KNALL
        p = min(1, u / 8)
        bild.figur(round(10 - 4 * p), 13 - len(LIEGT), LIEGT, WF)
        bild.figur(round(29 + 4 * p), 13 - len(LIEGT), LIEGT, WF, spiegeln=True)
        if u < 20:                                  # die beiden Hälften fliegen auseinander
            bild.rechteck(14 - u // 2, 10, 4, 2, BONBON)
            bild.rechteck(24 + u // 2, 10, 4, 2, BONBON)
    # die Krone fliegt zur Katze
    if KNALL <= f < LANDET:
        p = (f - KNALL) / (LANDET - KNALL)
        x = 20 + (KX + 3 - 20) * p
        y = 8 + (3 - 8) * p - 10 * p * (1 - p)
        bild.figur(round(x), round(y), KRONE, KRF)
    elif f >= LANDET:
        bild.figur(KX + 3, 3, KRONE, KRF)


bilder = szene("kammer", [],
    [eff("funken", KNALL, 12, 20, 8), eff("stern", KNALL, 10, 20, 4), eff("ausruf", KNALL + 4, 14, 52, 0),
     eff("herz", LANDET + 20, 40, 44, 1)],
    ende=240, hinten=hinten, extra=extra)
