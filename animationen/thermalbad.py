"""Thermalbad: Abends im dampfenden Becken im Schnee. Drei Badende mit Wollmützen, auf denen der
Schnee liegt, dösen im warmen Wasser. Eine einzelne helle Flocke schaukelt herab und landet dem
Roten auf der Nase: Er schielt sie an, holt Luft und niest – die Flocke fliegt im Bogen hinüber
auf die Nase des Blauen, dem Niesenden rutscht der Schnee von der Mütze und platscht ins Wasser.
Beide lachen, der Grüne links blinzelt kurz, dann dösen alle wieder, und auf der roten Mütze
wächst der Schnee nach, bis die Runde von vorn beginnt – 255 Bilder.

Sparsam gezeichnet: Himmel, Ufer und Wasser sind waagerechte Bänder (gleiche Nachbarspalten), die
Köpfe groß und flächig, nur wenige Dampffäden, drei Lichter auf dem Wasser, fünf Flocken im
Hintergrund, keine Tanne.
"""
import math

from basis import HAUT, NACHTBLAU, ROT, WEISS, Bild

NAME = "thermalbad"
TITEL = "Abends im Thermalbad"
MODELL = "Fable xhigh"

UFER_KANTE = (150, 160, 200)                   # Schneeufer hinter dem Becken
UFER = (56, 66, 110)
WASSER_RAND = (40, 160, 150)                   # Wasserlinie
WASSER = (0, 96, 104)
GLANZ = (40, 170, 165)
SCHNEEHUT = (235, 240, 255)
FLOCKE_HINTEN = (100, 110, 150)
DAMPF = [(120, 130, 155), (85, 95, 125), (52, 60, 84)]                # unten hell, oben blass
AUGE = (50, 25, 10)
MUND = (150, 0, 20)
NASE = (255, 40, 40)

WASSER_Y = 11
A_X, B_X, C_X = 25, 45, 8                      # linke Spalte der Köpfe; A blickt nach rechts, B nach links
A_NASE, B_NASE = A_X + 7, B_X                  # Spalte der Nasenspitze

# Kopf im Profil (Blick nach rechts), 8 breit: Mütze, Rand, Auge, Nase, Mund, Kinn
AUGEN = {"zu": ".hhhaah.", "auf": ".hhhhah.", "gross": ".hhhwah."}
MUENDER = {"zu": ".hhhhhh.", "auf": ".hhhhrr."}
SCHNEE_STUFEN = [[], ["...ss..."], ["..ssss.."], [".ssssss."], ["..ssss..", ".ssssss."]]

# Kopf von vorn, 7 breit
VORN_AUGEN = {"zu": "haahaah", "auf": "hhahhah"}


def profil(bild, x0, muetze, rand, dx, dy, auge, mund, schnee, nase, spiegeln):
    farben = {"m": muetze, "k": rand, "h": HAUT, "a": AUGE, "w": WEISS, "n": nase, "r": MUND,
              "s": SCHNEEHUT}
    bild.rechteck(x0 + (3 if spiegeln else 2), 8, 3, 2, HAUT)        # Hals
    bild.rechteck(x0 + (2 if spiegeln else 1), 10, 5, 1, HAUT)       # Schultern an der Wasserlinie
    kopf = [".mmmmmm.", ".kkkkkk.", AUGEN[auge], ".hhhhhhn", MUENDER[mund], "..hhhh.."]
    haube = SCHNEE_STUFEN[schnee]
    bild.figur(x0 + dx, 3 + dy - len(haube), haube + kopf, farben, spiegeln)


def von_vorn(bild, x0, muetze, rand, auge):
    farben = {"m": muetze, "k": rand, "h": HAUT, "a": AUGE, "n": NASE, "s": SCHNEEHUT}
    bild.rechteck(x0, 10, 7, 1, HAUT)
    bild.figur(x0, 1, ["..sss..", ".sssss.", ".mmmmm.", "kkkkkkk", VORN_AUGEN[auge], "hhhnhhh",
                       "hhhhhhh", ".hhhhh.", "..hhh.."], farben)


def a_zustand(f):
    """Der Rote: → (dx, dy, Auge, Mund, Schneestufe auf der Mütze)."""
    dx = dy = 0
    auge = mund = "zu"
    if 56 <= f < 84:                                                 # sieht die Flocke kommen
        auge = "auf"
    elif 84 <= f < 104:                                              # schielt sie auf der Nase an
        auge = "gross"
    elif 104 <= f < 111:                                             # „Ha …“
        dx, mund = -1, "auf"
    elif 111 <= f < 119:
        dx, dy, mund = -1, -1, "auf"
    elif 119 <= f < 124:                                             # „… tschi!“
        dx, dy, mund = 2, 1, "auf"
    elif 124 <= f < 128:
        dx = 1
    elif 128 <= f < 136:
        auge = "auf"
    elif 136 <= f < 177:                                             # lacht
        mund, dy = "auf", -((f - 136) // 3 % 2)
    elif 177 <= f < 196:
        auge = "auf"
    schnee = 4 if f < 124 else 0 if f < 166 else 1 if f < 190 else 2 if f < 212 else 3 if f < 234 else 4
    return dx, dy, auge, mund, schnee


def b_zustand(f):
    """Der Blaue gegenüber."""
    dx = dy = 0
    auge = mund = "zu"
    if 44 <= f < 130:                                                # schaut der Flocke zu
        auge = "auf"
    elif 130 <= f < 150:                                             # hat sie selbst auf der Nase
        auge, dx = "gross", 1 if f < 134 else 0
    elif 150 <= f < 177:                                             # lacht mit
        mund, dy = "auf", -((f - 148) // 3 % 2)
    elif 177 <= f < 188:
        auge = "auf"
    return dx, dy, auge, mund


def flocke(f):
    """Die eine helle Flocke: → (x, y, Farbe) oder None."""
    if 30 <= f < 84:                                                 # schaukelt herab auf A's Nase
        t = (f - 30) / 54
        return (A_NASE + 8 * (1 - t) + 2.5 * math.sin(t * 3 * math.pi) * (1 - t), -1 + 6 * t, WEISS)
    if 84 <= f < 119:
        dx, dy = a_zustand(f)[:2]
        return A_NASE + dx, 5 + dy, WEISS
    if 119 <= f < 130:                                               # geniest: im Bogen hinüber
        s = (f - 119) / 11
        return A_NASE + 2 + (B_NASE - A_NASE - 2) * s, 5 - 14 * s * (1 - s), WEISS
    if 130 <= f < 150:                                               # schmilzt auf B's Nase
        farbe = WEISS if f < 138 else (150, 170, 215) if f < 144 else (80, 92, 135)
        return B_NASE + b_zustand(f)[0], 5, farbe
    return None


def dampf(bild, f, x0, hoehe, phase):
    """Ein Dampffaden: kurze senkrechte Stücke, abwechselnd versetzt, die langsam nach oben wandern
    (40 Zeilen je Runde) und oben verblassen. Senkrechte Stücke sind billig (eine Spalte, ein Lauf)."""
    for k in range(hoehe):
        u = int((k + phase - f * 40 / 255) // 2)
        bild.setze(x0 + (0, 1, 0, -1)[u % 4], 10 - k, DAMPF[min(2, k * 3 // hoehe)])


DAEMPFE = [(19, 7, 3), (39, 4, 5), (58, 7, 1)]                               # x, Höhe, Phase
PLATSCH_X = A_X + 12                           # dort fällt der Schnee ins Wasser
FLOCKEN = [(3, 2, 3.0, 0.0), (16, 3, 9.0, 2.0), (22, 2, 14.0, 5.0), (55, 2, 12.0, 4.0), (62, 3, 6.0, 1.0)]   # x, Tempo, Phase y, Phase x
GLITZER = [(5, 13, 1), (40, 14, -1), (52, 12, 1)]                    # x, y, Richtung


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        bild.rechteck(0, 9, 64, 1, UFER_KANTE)
        bild.rechteck(0, 10, 64, 1, UFER)
        for x, tempo, py, px in FLOCKEN:                             # wenige Flocken im Hintergrund
            y = (py + f * tempo / 15) % 17 - 1
            x += round(math.sin(2 * math.pi * f * 3 / 255 + px))
            if bild.hole(x, y) == NACHTBLAU:
                bild.setze(x, y, FLOCKE_HINTEN)
        for x0, hoehe, phase in DAEMPFE:
            dampf(bild, f, x0, hoehe, phase)
        bild.rechteck(0, WASSER_Y, 64, 1, WASSER_RAND)
        bild.rechteck(0, WASSER_Y + 1, 64, 4, WASSER)
        for x, y, richtung in GLITZER:                               # Lichter treiben auf dem Wasser
            gx = (x + richtung * round(f * 64 / 255)) % 64
            bild.rechteck(gx, y, 2, 1, GLANZ)

        c_auge = "auf" if 121 <= f < 150 else "zu"
        von_vorn(bild, C_X, (0, 190, 50), (150, 255, 60), c_auge)
        dx, dy, auge, mund, schnee = a_zustand(f)
        nase = (255, 130, 130) if 96 <= f < 104 and f % 4 < 2 else NASE          # es kitzelt
        profil(bild, A_X, ROT, (255, 200, 0), dx, dy, auge, mund, schnee, nase, False)
        dx, dy, auge, mund = b_zustand(f)
        profil(bild, B_X, (0, 70, 255), (0, 200, 255), dx, dy, auge, mund, 4, NASE, True)

        if 124 <= f < 134:                                           # der Schnee rutscht von der Mütze
            k = f - 124
            bild.rechteck(A_X + 6 + round(k * 0.5), 2 + round(9 * (k / 9) ** 2), 3, 2, SCHNEEHUT)
        if 134 <= f < 142:                                           # es platscht
            k = f - 134
            h = [1, 2, 3, 3, 2, 1, 0, 0][k]
            for sx, sh in ((-2, h), (0, h + (h > 0)), (2, h)):
                if sh:
                    bild.setze(PLATSCH_X + sx + (sx > 0) * (k // 3) - (sx < 0) * (k // 3), 11 - sh, SCHNEEHUT)
        if 134 <= f < 154:                                           # Ringe laufen auseinander
            k = f - 134
            farbe = WEISS if k < 7 else (150, 230, 225) if k < 14 else (90, 195, 185)
            for seite in (-1, 1):
                bild.rechteck(PLATSCH_X + seite * (2 + k // 2) - (seite < 0), WASSER_Y, 2, 1, farbe)

        fl = flocke(f)
        if fl:
            x, y, farbe = fl
            if f < 84 and f % 6 < 2:                                 # funkelt beim Fallen
                for ax, ay in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    if bild.hole(x + ax, y + ay) == NACHTBLAU:
                        bild.setze(x + ax, y + ay, FLOCKE_HINTEN)
            bild.setze(x, y, farbe)
        liste.append(bild)
    return liste
