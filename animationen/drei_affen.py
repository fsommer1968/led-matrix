"""Drei Affen sitzen auf dem Ast, der erste hält sich die Augen zu, der zweite die Ohren und der dritte den Mund, da platzt die erste Rakete. Der erste blinzelt durch die Finger, der zweite hebt eine Hand vom Ohr, und beim größten Feuerwerk vergessen alle drei ihre Hände und jubeln laut."""
from szene import szene
from _buehne import huepft
from _form import mal
from _manege import herzen
from _raffen import gerafft
from _stell import zu
from _strahlen import strahlen

NAME = "drei_affen"
TITEL = "Nichts sehen, nichts hören, nichts sagen"
MODELL = "Opus 5.6"

NACHT, AST, AST_H = (22, 26, 96), (150, 96, 70), (238, 244, 255)
AFFE = ["...bbbbb...", "..bbbbbbb..", "hhbhhbhhbhh", "hhbhwhwhbhh", "..bhkhkhb..", "..hhhhhhh..", "..hhhmhhh..", "...hhhhh...", "..bbbbbbb..", ".bbbhhhbbb.", ".bbbhhhbbb.", ".hh.....hh."]
F = {"b": (190, 104, 62), "h": (252, 208, 160), "k": (24, 14, 34), "w": (255, 255, 255), "m": (150, 60, 70), "r": (180, 40, 70), "p": (255, 232, 200)}
ORTE = (11, 32, 53)
R1, BLINZELT, R2, HEBT, R3, GROSS, JUBEL, ENDE = 34, 50, 74, 92, 114, 140, 152, 254
SCHUESSE = ((R1, 21, 4), (R1 + 10, 43, 4), (R2, 43, 4), (R2 + 12, 21, 5), (R3, 21, 4), (R3 + 10, 43, 5), (GROSS, 21, 4), (GROSS + 2, 43, 4),
            (GROSS + 24, 2, 5), (GROSS + 26, 61, 5), (GROSS + 40, 21, 5), (GROSS + 42, 43, 4), (GROSS + 64, 21, 4), (GROSS + 66, 43, 5), (GROSS + 80, 2, 4), (GROSS + 82, 61, 4))


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, NACHT)
        b.rechteck(0, 14, 64, 2, AST)
        for x, w in ((0, 5), (17, 8), (39, 7), (60, 4)):
            b.rechteck(x, 14, w, 1, AST_H)
    for n, (t, x, y) in enumerate(SCHUESSE):
        strahlen(bild, f, t, x, y, ((255, 250, 210), ((255, 215, 70), (255, 100, 150), (110, 200, 255), (130, 240, 140), (230, 130, 255))[n % 5]), 4, NACHT, 26)


def hand(b, x, y, breit=3, hoch=2):
    b.rechteck(x, y, breit, hoch, F["p"])


def extra(bild, f, leer):
    jubel = f >= JUBEL
    for k, x in enumerate(ORTE):
        h = huepft(f + 5 * k, 1, 7) if jubel else 0
        y = 13 - h
        z = list(AFFE)
        if jubel:
            z[6] = "..hhrrrhh.."
            z[7] = "...hrrrh..."
        if zu(f, 48, 10 + 9 * k) or jubel and (f // 9 + k) % 3 == 0:
            z[3], z[4] = "hhbhhhhhbhh", "..bhkhkhb.."
        # der zweite staunt, sobald er etwas hört, der dritte schaut nach oben
        mal(bild, x + 0.5, y, z, F)
        o = y - 11                                      # oberste Zeile des Kopfes
        arm = F["b"]
        if jubel:                                       # alle Arme hoch
            s = (f // 6 + k) % 2
            for q in (-1, 1):
                ax = x + q * 6
                bild.rechteck(ax, o + 1 + s, 1, 8 - s, arm)
                bild.rechteck(ax - (0 if q > 0 else 1), o - 1 + s, 2, 2, F["p"])
        elif k == 0:                                    # die Augen zu
            auf = BLINZELT <= f < BLINZELT + 14 or R2 - 2 <= f < R2 + 18 or f >= R3
            hand(bild, x - 3, o + 3, 3, 2)
            if auf:                                     # er blinzelt durch die Finger
                hand(bild, x + 1, o + 5, 3, 2)
            else:
                hand(bild, x + 1, o + 3, 3, 2)
            bild.rechteck(x - 5, o + 5, 2, 4, arm)
            bild.rechteck(x + 4, o + 5, 2, 4, arm)
        elif k == 1:                                    # die Ohren zu
            auf = f >= HEBT
            hand(bild, x - 6, o + 2, 2, 3)
            bild.rechteck(x - 6, o + 5, 1, 4, arm)
            dx = 2 if auf else 0
            hand(bild, x + 5 + dx, o + 2 - (1 if auf else 0), 2, 3)
            bild.rechteck(x + 6 + dx, o + 5 - (1 if auf else 0), 1, 4, arm)
            if auf:
                bild.rechteck(x + 6, o + 8, 2, 1, arm)
        else:                                           # den Mund zu
            hand(bild, x - 2, o + 6, 5, 2)
            bild.rechteck(x - 4, o + 7, 2, 2, arm)
            bild.rechteck(x + 3, o + 7, 2, 2, arm)
            if f >= R3 + 8 and (f // 5) % 2:            # gleich platzt er heraus
                bild.rechteck(x - 2, o + 5, 5, 1, F["r"])
    if f > JUBEL + 20:
        herzen(bild, f, JUBEL + 20, ((20, 9), (42, 9)))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
