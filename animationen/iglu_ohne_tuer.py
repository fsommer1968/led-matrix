"""Der Eisbär baut sich ein Iglu, Block für Block rings um sich herum, bis er oben den letzten Block aufsetzt und sich damit selbst eingemauert hat. Mit einem kräftigen Ruck bricht er seitlich heraus, und durch das Loch, das nun die Tür ist, ziehen die drei Pinguine ein."""
import math

from szene import eff, gestalt, szene
from _winterbild import winterhimmel
from _pfad import pfad

NAME = "iglu_ohne_tuer"
TITEL = "Iglu ohne Tür"
MODELL = "Opus 5.5"

EIS, HELL, FUGE = (150, 185, 235), (225, 235, 255), (70, 95, 160)
TUER = (10, 14, 40)
BX = 22                                             # linke Kante des Bären im Iglu
SCHICHTEN = [(12, 20, 22, 0), (10, 20, 22, 2), (8, 21, 20, 0), (6, 23, 16, 2), (4, 26, 10, 3)]  # Zeile, links, Breite, Versatz
START, TAKT = 12, 4
ZU, RUCK, RAUS, LIEGT, STEHT, LOS = 118, 128, 142, 152, 182, 152
PF = {"s": (40, 70, 190), "w": (255, 255, 255), "o": (255, 140, 0), "f": (255, 110, 0)}
PINGUIN = [([".sss.", "ssswo", "swws.", "swws.", "swws.", ".ff.."], PF),
           ([".sss.", "ssswo", "swws.", "swws.", "swws.", "f..f."], PF)]
TRUPP = ((14, 0), (8, 6), (2, 12))                 # Startkante und Verzögerung der Pinguine
TUER_X = 34


def bloecke():
    """Alle Blöcke in Bauordnung: Schicht für Schicht, abwechselnd von außen links und rechts."""
    liste = []
    for zeile, links, breite, versatz in SCHICHTEN:
        kanten = [0] + list(range(versatz or 4, breite, 4))
        teile = [(links + a, zeile, min(breite, b) - a) for a, b in zip(kanten, kanten[1:] + [breite])]
        while teile:
            liste.append(teile.pop(0))
            if teile:
                liste.append(teile.pop())
    return liste


BLOECKE = bloecke()


def block(bild, x, y, b, dx=0):
    bild.rechteck(x + dx, y, b, 2, EIS)
    bild.rechteck(x + dx, y, b, 1, HELL)
    bild.setze(x + dx, y + 1, FUGE)


def hinten(bild, f, leer):
    for b in (bild, leer):
        winterhimmel(b, nacht=True, boden=13)


def pinguin_x(f, i):
    x0, warte = TRUPP[i]
    return x0 + max(0, f - LOS - warte) * 0.6


def extra(bild, f, leer):
    # Bär im Bauplatz: schaut zu der Seite, auf die der nächste Block kommt
    n = min(len(BLOECKE), max(0, (f - START) // TAKT + 1))
    if f < RAUS:
        links = n < len(BLOECKE) and BLOECKE[n][0] < BX + 6
        bild.figur(BX, 7, *gestalt("eisbaer"), spiegeln=links)
    wackeln = (f // 2) % 2 if RUCK <= f < RAUS - 2 else 0
    for i, (x, y, b) in enumerate(BLOECKE):
        t = START + i * TAKT
        if f >= t + TAKT:
            block(bild, x, y, b, wackeln if y >= 8 else 0)
        elif f >= t:                                    # fliegt aus den Pranken an seinen Platz
            p = (f - t) / TAKT
            hx = BX + 8 if i < len(BLOECKE) - 1 else x + 2
            block(bild, round(hx + (x - hx) * p), round(6 + (y - 6) * p - 2 * math.sin(math.pi * p)), b)
            if i == len(BLOECKE) - 1:                   # die Pranke schiebt den letzten Block hinauf
                bild.rechteck(x + 2, round(6 + (y - 6) * p) + 2, 2, 3, (255, 250, 232))
    if f >= RAUS:                                       # herausgebrochenes Loch wird zur Tür
        bild.rechteck(TUER_X - 1, 9, 5, 5, TUER)
        bild.rechteck(TUER_X, 8, 3, 1, TUER)
        for k, (zx, zy) in enumerate(((44, 12), (41, 12), (47, 11), (39, 12))):    # Trümmer
            u = f - RAUS - k
            if u >= 0:
                p = min(1, u / 12)
                x, y = TUER_X + (zx - TUER_X) * p, 9 + (zy - 9) * p - 5 * math.sin(math.pi * p)
                bild.rechteck(round(x), round(y), 2, 2, EIS)
                bild.setze(round(x), round(y), HELL)
    # Bär nach dem Ausbruch
    if RAUS <= f < LIEGT:
        x, y = pfad(f, [(RAUS, BX + 6, 7), (RAUS + 5, BX + 15, 4), (LIEGT, 46, 9)])
        bild.figur(round(x), round(y), *gestalt("eisbaer"))
    elif LIEGT <= f < STEHT:
        bild.figur(46, 10, *gestalt("eisbaer", "liegt"))
        if f < STEHT - 6:                               # benommen: kreisende Sternchen
            for k in range(2):
                w = f / 5 + k * math.pi
                bild.setze(round(57 + 3 * math.cos(w)), round(8 + math.sin(w)), (255, 220, 0))
    elif f >= STEHT:
        bild.figur(46, 7, *gestalt("eisbaer"), spiegeln=f >= STEHT + 14)
    # Pinguine schauen erst zu und ziehen dann ein
    for i in range(3):
        x = pinguin_x(f, i)
        if x >= TUER_X - 1:
            continue                                    # schon drin
        laeuft = x > TRUPP[i][0]
        zeilen, farben = PINGUIN[(f // 5) % 2 if laeuft else 0]
        dy = 1 if laeuft and (f // 5) % 2 else 0
        if TUER_X - 4 <= x:                             # tritt ins Dunkel der Tür
            farben = {k: tuple(c // 2 for c in v) for k, v in farben.items()}
        bild.figur(round(x), 8 - dy, zeilen, farben)


bilder = szene("kammer", [],
    [eff("frage", ZU + 4, 18, 31, 0), eff("ausruf", RUCK + 4, 12, 31, 0), eff("stern", RAUS, 12, 36, 6),
     eff("frage", STEHT + 18, 22, 52, 0), eff("herz", 220, 20, 35, 2)],
    ende=240, extra=extra, hinten=hinten)
