"""Herbergssuche: Josef mit dem Wanderstab und Maria auf dem Esel ziehen durch die Winternacht
von Tür zu Tür. Josef klopft am ersten Haus, das Fenster wird hell, der Wirt öffnet und schüttelt
den Kopf, die Tür geht zu. Am zweiten Haus dasselbe – doch dieser Wirt streckt dann den Arm mit der
Laterne aus und zeigt zum Stall mit dem Strohgiebel, neben dem der Stern steht. Die drei ziehen
weiter, am Stall vorbei aus dem Bild; die Runde beginnt wieder links – 255 Bilder.

Sparsam gezeichnet: Jedes Bild wird einzeln und spaltenweise komprimiert, jede eigene Spalte einer
Figur kostet rund 2 KB über die Runde. Darum zwei gleich hohe Häuser mit glatten Wänden (die
Spalten des zweiten sind Kopien des ersten), ein Stall aus zwei gleichen Hälften, nur der Stern beim
Stall und ein kleiner links (der allein kostet 2 KB), kein Schneefall; Josef und Maria haben je zwei
gleiche Spalten, die Beinpaare des Esels sind gleich.
Die Farbe tragen die Figuren (Josef grün, Maria blau mit weißem Schleier, die Wirte rot und lila).
"""
from basis import B, GELB, HAUT, LILA, NACHTBLAU, PINK, ROT, WEISS, Bild, dimmen

NAME = "herbergssuche"
TITEL = "Herbergssuche in Bethlehem"
MODELL = "Fable xhigh"

WAND = (36, 32, 50)                            # Hauswand: große Fläche, gedämpft
DACHSCHNEE = (150, 160, 200)
BODEN = (70, 80, 125)
TUER = (66, 28, 0)
STUBE = (110, 50, 0)                           # offene Tür: warmer Schein aus der Stube
FENSTER_AUS = (10, 10, 24)
FENSTER_AN = (255, 200, 60)
STROH = (120, 85, 0)
STALLWAND = (44, 18, 0)
PFOSTEN = (70, 32, 4)
KRIPPE = (110, 55, 8)
HEU = (200, 160, 0)
ROBE = (0, 150, 60)                            # Josef
HAAR = (80, 40, 10)
BART = (150, 150, 150)
STAB = (140, 100, 40)
MANTEL = (0, 60, 255)                          # Maria
SCHLEIER = (230, 235, 255)
ESEL = (130, 125, 120)
ESEL_BEIN = (95, 90, 90)
AUGE = (50, 25, 10)
FUNKE = (255, 230, 120)

# Häuser gleich hoch: x von, x bis; Tür x
HAUS1, TUER1 = (11, 27), 18
HAUS2, TUER2 = (30, 45), 37
DACH_Y, TUER_Y, TUER_B = 3, 5, 5               # Dachschnee; Türen 5 breit, von Zeile 5 bis zum Boden
FENSTER_X, FENSTER_Y = 6, 6                    # Fenster von Haus 1: rechts neben der Tür
STALL_X, FIRST_X = 51, 57                      # Stall: linker Pfosten, First des Giebels
STERN_STALL = (48, 1)
STERN_KLEIN = (5, 1)                           # ein einzelner kleiner Stern links

# Ablauf: ankommen/abziehen an Haus 1 und Haus 2; Josef steht jeweils links neben der Tür
AN1, AB1, AN2, AB2 = 36, 77, 115, 166
X_START, X1, X2 = -4, TUER1 - 4, TUER2 - 4
ARM_AUS, ARM_AB, ZU2 = 149, 217, 223           # Wirt 2: Laterne ausgestreckt, wieder gesenkt, Tür zu

# Josef (Blick nach rechts), 3 breit, Stab vorn: k Haar, h Haut, b Bart, j Robe, s Stab, f Fuß.
# Beim Schritt hebt er den Stab um eine Zeile; die beiden vorderen Spalten sind immer gleich.
JOSEF = [["kkk.", "khh.", ".bbs", "jjjs", "jjjh", "jjjs", "jjjs", "jjjs", ".ffs"],
         ["kkk.", "khhs", ".bbs", "jjjs", "jjjh", "jjjs", "jjjs", "jjjs", "fff."]]
# Maria auf dem Esel (Blick nach rechts), 12 breit: w Schleier, m Mantel, g Esel, e Ohr, d Bein
REITER = ["...www......", "...whh......", "...mmm...e.e", "...mmm...e.e", "...mmm...ggg",
          "gggmmmggggaw", "gggmmmggg...", "ggggggggg..."]
ESEL_STEHT = ["d.d...d.d...", "d.d...d.d..."]
ESEL_GEHT = [["d.d...d.d...", "d.....d....."], ["d.d...d.d...", "..d.....d..."]]
# Wirte in der Tür: Kopf (zwei Zeilen, wandert beim Kopfschütteln) und Körper
KOPF_LINKS, KOPF_RECHTS = [".ccc.", ".ahh."], [".ccc.", ".hha."]
WIRT1 = [".rrr.", "rrrrr", "rwwwr", "rwwwr", ".www.", ".rrr."]
WIRT2 = [".rrr.", "rrrrr", "rrrrr", ".rrr.", ".rrr.", ".rrr."]
SCHUETTELN = [-1, -1, 0, 0, 1, 1, 0, 0]        # Kopf: links, Mitte, rechts, Mitte

FARBEN = {"k": HAAR, "h": HAUT, "a": AUGE, "b": BART, "j": ROBE, "s": STAB, "f": HAAR,
          "w": SCHLEIER, "m": MANTEL, "g": ESEL, "e": ESEL, "d": ESEL_BEIN}
WIRT1_FARBEN = {"c": ROT, "h": HAUT, "a": AUGE, "r": (200, 30, 30), "w": WEISS}
WIRT2_FARBEN = {"c": PINK, "h": HAUT, "a": AUGE, "r": LILA}


def josef_x(f):
    """Josef geht mit einem halben Pixel je Bild und hält an den beiden Türen."""
    if f < AN1:
        return X_START + f // 2
    if f < AB1:
        return X1
    if f < AN2:
        return X1 + (f - AB1) // 2
    if f < AB2:
        return X2
    return X2 + (f - AB2) // 2


def haus(bild, von, bis, tuer_x, offen, fenster=None):
    bild.rechteck(von, DACH_Y, bis - von + 1, 1, DACHSCHNEE)
    bild.rechteck(von, DACH_Y + 1, bis - von + 1, 13 - DACH_Y, WAND)
    bild.rechteck(tuer_x, TUER_Y, TUER_B, 14 - TUER_Y, STUBE if offen else TUER)
    if fenster:
        bild.rechteck(tuer_x + FENSTER_X, FENSTER_Y, 2, 2, fenster)


def stall(bild):
    """Stall am rechten Rand: verschneiter Strohgiebel auf zwei Pfosten, vorn offen, innen die
    Bretterwand, Heu am Boden und die Futterkrippe. Beide Hälften sind gleich (spart Speicher)."""
    for x in range(STALL_X, B):
        oben = 1 + (abs(x - FIRST_X) + 1) // 2
        bild.setze(x, oben, DACHSCHNEE)
        bild.setze(x, oben + 1, STROH)
        if STALL_X < x < B - 1:
            bild.rechteck(x, oben + 2, 1, 11 - oben, STALLWAND)
            bild.setze(x, 13, HEU)
        else:
            bild.rechteck(x, oben + 2, 1, 12 - oben, PFOSTEN)
    bild.rechteck(FIRST_X - 2, 10, 5, 1, HEU)
    bild.rechteck(FIRST_X - 2, 11, 5, 2, KRIPPE)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(NACHTBLAU)
        sx, sy = STERN_STALL                                         # der Stern beim Stall
        hell = 1.0 if f % 51 < 30 else 0.6                           # 5 Perioden je Runde: ohne Sprung
        bild.setze(sx, sy, WEISS)
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            bild.setze(sx + dx, sy + dy, dimmen(GELB, hell))
        bild.setze(*STERN_KLEIN, dimmen(SCHLEIER, 0.5 if f % 51 < 30 else 1.0))

        u1, u2 = f - AN1, f - AN2
        offen1, offen2 = 15 <= u1 < 36, u2 >= 15 and f < ZU2
        haus(bild, *HAUS1, TUER1, offen1, FENSTER_AN if 9 <= u1 < 39 else FENSTER_AUS)
        haus(bild, *HAUS2, TUER2, offen2)
        stall(bild)
        bild.rechteck(0, 14, B, 1, DACHSCHNEE)
        bild.rechteck(0, 15, B, 1, BODEN)

        if offen1:                                                   # Wirt 1 schüttelt den Kopf
            dx = SCHUETTELN[(u1 - 18) % 8] if 18 <= u1 < 34 else 0
            bild.figur(TUER1, 8, WIRT1, WIRT1_FARBEN)
            bild.figur(TUER1 + dx, 6, KOPF_LINKS, WIRT1_FARBEN)
        if offen2:                                                   # Wirt 2: Kopfschütteln, dann die Laterne
            dx = SCHUETTELN[(u2 - 17) % 8] if 17 <= u2 < 29 else 0
            bild.figur(TUER2, 8, WIRT2, WIRT2_FARBEN)
            bild.figur(TUER2 + dx, 6, KOPF_RECHTS if u2 >= 30 else KOPF_LINKS, WIRT2_FARBEN)
            licht = FUNKE if (f // 3) % 2 else GELB
            if ARM_AUS <= f < ARM_AB:                                # Arm ausgestreckt, Laterne zeigt zum Stall
                bild.rechteck(TUER2 + 5, 9, 2, 1, LILA)
                bild.setze(TUER2 + 7, 9, HAUT)
                bild.setze(TUER2 + 7, 10, BART)
                bild.rechteck(TUER2 + 7, 11, 2, 2, licht)
            elif ARM_AUS - 3 <= f < ARM_AB + 3:                      # Arm halb gehoben
                bild.setze(TUER2 + 5, 10, LILA)
                bild.setze(TUER2 + 6, 11, HAUT)
                bild.rechteck(TUER2 + 6, 12, 2, 2, licht)
            else:                                                    # Laterne in der Hand an der Seite
                bild.rechteck(TUER2 + 4, 11, 1, 2, licht)

        jx = josef_x(f)
        geht = not (AN1 <= f < AB1 or AN2 <= f < AB2)
        schritt = (f // 4) % 2
        bild.figur(jx - 13, 4, REITER + (ESEL_GEHT[schritt] if geht else ESEL_STEHT), FARBEN)
        if not geht and f % 16 >= 12:                                # beim Warten zuckt ein Ohr
            bild.setze(jx - 2, 6, bild.hole(jx - 3, 6))
        bild.figur(jx, 5, JOSEF[schritt if geht else 0], FARBEN)
        for u in (u1, u2):                                           # klopft dreimal an die Tür
            if 2 <= u < 14 and u % 4 >= 2:
                bild.setze(jx + 3, 8, ROBE)
                bild.setze(jx + 4, 8, HAUT)
                bild.setze(jx + 5, 7, FUNKE)
                bild.setze(jx + 5, 9, FUNKE)
        liste.append(bild)
    return liste
