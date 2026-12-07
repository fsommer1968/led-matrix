"""Glatteis im Dorf: Ein Passant mit roter Bommelmütze kommt von links, tritt auf die blaue Eisfläche
und schlittert mit rudernden Armen und fliegenden Beinen darüber, strampelt auf der Stelle, die Füße
schießen nach vorn – er landet auf dem Hosenboden, Sternchen kreisen um die Mütze. Erst jetzt eilt
der Streumann in Orange mit dem Eimer herbei, greift sich an die Kappe und wirft Hand um Hand Splitt
aufs Eis. Der Passant schimpft mit der Faust, rappelt sich auf und humpelt nach rechts davon, der
Streumann geht mit dem Eimer zurück. Ein Glanz wischt über das Eis, es ist wieder blank – 255 Bilder,
die Runde geht ohne Sprung in sich über.

Neubau 07.12.2026: zwei große Figuren (zehn Pixel hoch) aus Bausteinen – Beine, Rumpf mit Neigung,
Kopf, Arme in acht Richtungen –, damit das Rudern flüssig wird. Ruhiger Grund: Nachthimmel, ein
Haus, eine Laterne, Schnee und die Eisfläche in zwei Blautönen.
"""
import math

from basis import B, GELB, HAUT, NACHTBLAU, ROT, WEISS, Bild

NAME = "glatteis"
TITEL = "Glatteis im Dorf"
MODELL = "Fable xhigh"

KANTE = (215, 225, 250)                        # Oberkante des Schnees
SCHNEE_TIEF = (78, 90, 140)                    # darunter gedämpft
EIS_OBEN = (0, 150, 255)                       # Eis: helle Oberkante, tiefes Blau darunter
EIS = (0, 50, 210)
GLANZ = (150, 225, 255)
SPLITT = (255, 190, 40)
WAND = (40, 28, 56)
DACH = (120, 130, 170)
FENSTER = (200, 120, 10)
MAST = (70, 70, 82)
LICHT = (255, 200, 60)
STERN = (255, 240, 200)
BLECH = (150, 150, 175)
AUGE = (50, 25, 10)

BODEN = 12                                     # unterste Zeile der Figuren; ab 13 Schnee und Eis
EIS_X0, EIS_X1 = 13, 47

PASSANT = {"m": ROT, "w": WEISS, "h": HAUT, "a": AUGE, "s": GELB, "j": (0, 190, 70), "k": (0, 190, 70),
           "b": (150, 70, 255), "g": GELB}
STREUER = {"m": (0, 90, 255), "w": (0, 90, 255), "h": HAUT, "a": AUGE, "s": (255, 90, 0), "j": (255, 90, 0),
           "k": (255, 255, 200), "b": (120, 120, 140), "g": HAUT}

# Beine: je zwei Linien ab der Hüfte (vorderes, hinteres Bein), Blick nach rechts
SCHRITT = ([(1, 0), (1, 1), (2, 2)], [(-1, 0), (-1, 1), (-2, 2)])
ENG = ([(0, 0), (0, 1), (1, 2)], [(0, 0), (0, 1), (0, 2)])
STEH = ([(1, 0), (1, 1), (1, 2)], [(-1, 0), (-1, 1), (-1, 2)])
SPAGAT = ([(1, 0), (2, 1), (3, 2)], [(-1, 0), (-2, 1), (-3, 2)])
KICK = ([(1, 0), (2, 0), (3, -1)], [(-1, 0), (-1, 1), (-1, 2)])
KICK_H = ([(1, 0), (1, 1), (1, 2)], [(-1, 0), (-2, 0), (-3, -1)])
LAUF = [([(1, 0), (2, 1), (3, 1)], [(-1, 0), (-1, 1), (-2, 2)]),
        ([(1, 0), (1, 1), (1, 2)], [(-1, 0), (-2, 1), (-3, 1)])]
BEIDE_HOCH = ([(1, 0), (2, -1), (3, -2)], [(-1, 0), (0, 1), (1, 1), (2, 1)])
HOCKE = ([(1, 0), (2, 0), (2, 1)], [(-1, 0), (-1, 1)])
SITZ = ([(-1, 0), (0, 0), (1, 0), (2, 0), (3, 0), (4, 0)], [(4, -1)])

# waagerecht in der Luft: Kopf links, Gesicht nach oben, die Füße hoch, die Arme rudern
FLUG = [["....g.....b", "....j....b.", "mmahsjjbb..", "mmhhsjjb...", "wmhhsjj....", "....j......", "...g......."],
        ["...g......b", "....j....b.", "mmahsjjbb..", "mmhhsjjb...", "wmhhsjj....", "....j......", "....g......"]]

# Arme ab der Schulter in acht Richtungen (0 nach vorn, dann über oben nach hinten und unten herum)
ARM = [[(2, 0), (3, 0), (4, 0)], [(2, -1), (3, -2), (4, -3)], [(2, -1), (2, -2), (2, -3)],
       [(-2, -1), (-3, -2), (-4, -3)], [(-2, 0), (-3, 0), (-4, 0)], [(-2, 1), (-3, 2), (-4, 3)],
       [(-2, 1), (-2, 2), (-2, 3)], [(2, 1), (3, 2), (4, 3)]]
HAENGT = {"v": [(2, 1), (2, 2)], "h": [(-2, 1), (-2, 2)]}
NEIGUNG = {0: (0, 0, 0, 0), 1: (0, 0, 1, 1), 2: (0, 1, 1, 2), 3: (0, 1, 2, 3)}   # Rumpf unten/Mitte/oben, Kopf

# Würfe des Streumanns: Beginn, Standort, Körner (Landespalte, Zeile)
WUERFE = [(134, 9, [(16, 13), (19, 14), (22, 13)]), (150, 12, [(24, 14), (27, 13), (30, 14)]),
          (166, 15, [(26, 15), (32, 13), (35, 14)]), (182, 18, [(21, 15), (37, 13), (39, 14)])]
WISCH = 238                                    # ab hier wischt der Glanz den Splitt weg


def mensch(bild, x, boden, fa, beine, arm_v, arm_h, neig=0, tief=0, rechts=True, blick=1, eimer=False):
    """Figur aus Bausteinen: x Hüftmitte, boden Fußzeile; neig kippt Rumpf und Kopf (+ nach vorn),
    tief senkt die Hüfte (1 Hocke, 2 Sitzen), blick -1 schaut zurück."""
    r = 1 if rechts else -1
    hy = boden - 2 + tief
    vz = 1 if neig >= 0 else -1
    unten, mitte, oben, kopf = (vz * a for a in NEIGUNG[abs(neig)])

    def p(dx, dy, farbe):
        bild.setze(x + r * dx, hy + dy, farbe)

    for bein in beine:
        for dx, dy in bein:
            p(dx, dy, fa["b"])
    if eimer:                                                        # Eimer in der hinteren Hand
        for dx in (-4, -3, -2):
            p(dx, 0, SPLITT)
            p(dx, 1, BLECH)
            p(dx, 2, BLECH)
    for dx in (-1, 0, 1):
        p(unten + dx, -1, fa["j"])
        p(mitte + dx, -2, fa["k"])
        p(oben + dx, -3, fa["s"])
        p(kopf + dx, -4, fa["h"])
        p(kopf + dx, -5, fa["h"])
        p(kopf + dx, -6, fa["m"])
        p(kopf + dx, -7, fa["m"])
    p(kopf + blick, -5, fa["a"])
    p(kopf - blick, -7, fa["w"])                                     # Bommel hinten oben
    if eimer:
        p(kopf + 2 * blick, -6, fa["m"])                             # Schirm der Kappe
    for arm in (arm_h, arm_v):
        if arm is None:
            continue
        punkte = HAENGT[arm] if arm in HAENGT else ARM[arm]
        for i, (dx, dy) in enumerate(punkte):
            p(oben + dx, -3 + dy, fa["g"] if i == len(punkte) - 1 else fa["j"])


def kulisse(bild, f):
    for x, y in ((27, 0), (44, 1)):
        bild.setze(x, y, STERN)
    bild.rechteck(4, 4, 1, 9, MAST)                                  # Laterne links
    bild.rechteck(3, 3, 3, 1, LICHT)
    bild.rechteck(53, 6, 10, 7, WAND)                                # Haus rechts
    bild.rechteck(52, 5, 12, 1, DACH)
    bild.rechteck(54, 4, 8, 1, DACH)
    bild.rechteck(56, 3, 4, 1, DACH)
    bild.rechteck(55, 8, 2, 2, FENSTER)
    bild.rechteck(59, 8, 2, 2, FENSTER)
    bild.rechteck(0, 13, B, 1, KANTE)
    bild.rechteck(0, 14, B, 2, SCHNEE_TIEF)
    bild.rechteck(EIS_X0, 13, EIS_X1 - EIS_X0 + 1, 1, EIS_OBEN)
    bild.rechteck(EIS_X0, 14, EIS_X1 - EIS_X0 + 1, 2, EIS)
    for x, y in ((22, 14), (23, 14), (36, 15), (37, 15)):            # feste Glanzlichter
        bild.setze(x, y, EIS_OBEN)


def splitt(bild, f):
    """Liegender Splitt, fliegende Körner und zum Schluss der Glanz, der das Eis wieder blank wischt."""
    glanz = EIS_X0 + 2 * (f - WISCH) if f >= WISCH else None
    for start, xs, koerner in WUERFE:
        for i, (lx, ly) in enumerate(koerner):
            t = f - start - 6 - i                                    # Abwurf beim sechsten Bild
            if t >= 7:
                if glanz is None or lx > glanz:
                    bild.setze(lx, ly, SPLITT)
            elif t >= 0:
                u = t / 7
                x0, y0 = xs + 5, 4
                bild.setze(x0 + (lx - x0) * u, y0 + (ly - y0) * u - 12 * u * (1 - u), SPLITT)
    if glanz is not None and glanz <= EIS_X1:
        for k in range(3):
            bild.setze(max(EIS_X0, glanz - k), 13 + k, GLANZ)


def streumann(bild, f):
    if f < 104 or f >= 246:
        return
    if f < 124:                                                      # eilt herbei
        x = -4 + round((f - 104) * 0.65)
        mensch(bild, x, BODEN, STREUER, (SCHRITT, ENG)[(f // 3) % 2], "v", "h", neig=1, eimer=True)
    elif f < 134:                                                    # zu spät: Hand an die Kappe
        mensch(bild, 9, BODEN, STREUER, STEH, 2 if f >= 126 else "v", "h", eimer=True)
    elif f < 198:                                                    # streut, Wurf um Wurf ein Stück weiter
        n = (f - 134) // 16
        t = (f - 134) % 16
        x = WUERFE[n][1] + (min(3, t - 11) if t > 11 and n < 3 else 0)
        arm = 6 if t < 4 else 2 if t < 6 else 1 if t < 7 else 0 if t < 10 else "v"
        beine = (SCHRITT, ENG)[t % 2] if t > 11 and n < 3 else STEH
        mensch(bild, x, BODEN, STREUER, beine, arm, None if t < 4 else "h", eimer=True)
    elif f < 204:                                                    # dreht um
        mensch(bild, 18, BODEN, STREUER, STEH, "v", "h", rechts=f < 200, eimer=True)
    else:                                                            # geht mit dem Eimer zurück
        x = 18 - round((f - 204) * 0.6)
        mensch(bild, x, BODEN, STREUER, (SCHRITT, ENG)[(f // 4) % 2], "v", "h", rechts=False, eimer=True)


def passant(bild, f):
    if f < 24:                                                       # kommt arglos von links
        x = -3 + round(f * 0.65)
        mensch(bild, x, BODEN, PASSANT, (SCHRITT, ENG)[(f // 4) % 2], "v", "h")
    elif f < 28:                                                     # der erste Schritt aufs Eis
        mensch(bild, 13 + (f - 24) // 2, BODEN, PASSANT, SPAGAT, 1, 3, neig=-1)
    elif f < 34:
        mensch(bild, 15 + (f - 28) * 2 // 3, BODEN, PASSANT, KICK, 2, 4, neig=-2)
    elif f < 80:                                                     # schlittert und rudert mit den Armen
        u = (f - 34) / 46
        x = 19 + round(19 * (1 - (1 - u) ** 2))
        neig = (-1, -1, 0, 1, 1, 0)[(f // 4) % 6]
        beine = (SPAGAT, ENG, KICK, ENG, SCHRITT, KICK_H)[(f // 5) % 6]
        mensch(bild, x, BODEN, PASSANT, beine, (f // 2) % 8, (f // 2 + 3) % 8, neig=neig)
    elif f < 104:                                                    # strampelt auf der Stelle
        x = 38 - (f - 80) // 6
        mensch(bild, x, BODEN, PASSANT, LAUF[(f // 2) % 2], (-f // 2) % 8, (-f // 2 + 4) % 8, neig=2)
    elif f < 108:                                                    # die Füße schießen nach vorn
        mensch(bild, 34 + (f - 104) // 2, BODEN, PASSANT, KICK, 1, 3, neig=-2)
    elif f < 110:
        mensch(bild, 36, BODEN - 1, PASSANT, BEIDE_HOCH, 3, 4, neig=-3)
    elif f < 115:                                                    # liegt einen Augenblick waagerecht in der Luft
        bild.figur(30 + (f - 110) // 2, 3, FLUG[(f // 2) % 2], PASSANT)
    elif f < 118:                                                    # … und plumpst
        bild.figur(33, 6, FLUG[(f // 2) % 2], PASSANT)
    elif f < 186:                                                    # sitzt auf dem Hosenboden
        x = 40 + min(2, (f - 118) // 3)
        if f < 150:                                                  # Sternchen, Hand am Kopf
            mensch(bild, x, BODEN, PASSANT, SITZ, 2, 5, tief=2)
            for k in range(2):
                w = f * math.pi / 6 + k * math.pi
                bild.setze(x + round(3 * math.cos(w)), BODEN - 9 + round(math.sin(w)), GELB)
        else:                                                        # schimpft mit der Faust nach hinten
            mensch(bild, x, BODEN, PASSANT, SITZ, 7, 3 if (f // 3) % 2 else 4, tief=2, blick=-1)
    elif f < 190:                                                    # rappelt sich auf
        mensch(bild, 42, BODEN, PASSANT, HOCKE, 7, "h", neig=1, tief=1)
    elif f < 196:
        mensch(bild, 43, BODEN, PASSANT, STEH, "v", "h", neig=1)
    else:                                                            # humpelt davon, Hand am Hosenboden
        x = 43 + round((f - 196) * 0.5)
        mensch(bild, x, BODEN, PASSANT, (SCHRITT, ENG)[(f // 5) % 2], "v", "h", neig=1)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        kulisse(bild, f)
        splitt(bild, f)
        streumann(bild, f)
        passant(bild, f)
        liste.append(bild)
    return liste
