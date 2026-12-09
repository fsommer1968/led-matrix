"""Tauwetter: Der Schneemann steht stolz zwischen zwei Tannen, da fängt es an zu regnen. Er wird
traurig, die Arme sinken, Schmelzwasser läuft an ihm herunter, er sackt Stufe um Stufe zusammen, bis
nur noch der Kopf mit dem Hut in einer Pfütze steht. Von links rennt ein Kind im gelben Regenmantel
herbei und winkt, von rechts kommt das zweite mit dem großen roten Schirm und hält ihn schräg über
den Schneemann. Im Trockenen lacht er wieder, das Kind im Regenmantel packt ihm Schnee an, bis er
wieder ganz ist; der Regen hört auf, der Schirm geht zu, die Kinder hüpfen und laufen heim.
Die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet: einfarbiger Himmel, zwei gleiche Tannen, der Schneemann aus Rechtecken, die
Kinder drei Spalten breit; der Regen sind elf senkrechte Striche in festen Spalten (zwei Pixel je
Bild, alle 17 Zeilen von vorn – 255 = 15 × 17, darum schließt die Runde).
"""
from basis import B, HAUT, ORANGE, PINK, ROT, SCHWARZ, Bild

NAME = "tauwetter"
TITEL = "Schirm für den Schneemann"
MODELL = "Fable xhigh"

HIMMEL = (8, 12, 26)                           # trüber Tauwetter-Himmel
KANTE = (215, 225, 250)                        # Oberkante der Schneedecke
BODEN = (78, 90, 140)                          # darunter gedämpft
TANNE = (0, 70, 30)
STAMM = (33, 18, 7)
WEISS_S = (228, 234, 255)                      # Schneemann
HUT = (95, 95, 125)
ARM = (66, 38, 9)                              # Zweige, dunkel (sonst orange)
WASSER = (0, 70, 210)                          # Pfütze
TROPFEN = (0, 120, 255)                        # Schmelzwasser und Tropfen vom Schirmrand
REGEN = (55, 95, 190)
SPRITZER = (150, 190, 255)
STANGE = (160, 160, 180)
GELB_M = (255, 200, 0)                         # Regenmantel
JACKE = (0, 200, 60)
HOSE = (50, 60, 150)
AUGE = (50, 25, 10)

MITTE = 30                                     # Schneemann: Mittelspalte
A_X, B_X = 39, 18                              # Standplätze der Kinder (linke Spalte der Figur)
DACH_X = 31                                    # Schirmmitte über dem Schneemann

# Zeitplan
TRAURIG_AB, FROH_AB = 30, 122
SCHMELZEN = [38, 58, 78, 98]                   # hier sackt er je eine Stufe zusammen
B_KOMMT, B_DA = 82, 104
A_KOMMT, A_DA, SCHIRM_DRUEBER = 78, 112, 118
PACKEN_AB, TAKT = 126, 16                      # vier Runden Schnee anpacken, je 16 Bilder
ANGEPACKT = [PACKEN_AB + TAKT * k + 10 for k in range(4)]
SCHIRM_WEG, SCHIRM_HALB, SCHIRM_ZU = 208, 214, 216
JUBEL_AB, HEIM_AB = 217, 229

# Regen: Spalte, Phase, Rang (beim Einsetzen und Aufhören kommen und gehen die Striche nach Rang)
STRICHE = [(3, 0, 5), (9, 9, 0), (14, 4, 8), (20, 13, 3), (25, 7, 10), (31, 16, 1), (36, 2, 6),
           (42, 11, 9), (47, 5, 2), (53, 14, 7), (59, 8, 4)]

RUMPF = {4: [7, 9, 9, 9], 3: [9, 9, 11], 2: [9, 11], 1: [11], 0: []}      # Breiten je Zeile, von oben

KIND_A = ["mmm", "mmm", "ahh", "jjj", "jjj", "jjj", "bbb"]                 # Blick nach links
KIND_B = ["yyy", "yyy", "yha", "yyy", "yyy", "yyy", "rrr"]                 # Blick nach rechts
FARBEN_A = {"m": PINK, "h": HAUT, "a": AUGE, "j": JACKE, "b": HOSE}
FARBEN_B = {"y": GELB_M, "h": HAUT, "a": AUGE, "r": ROT}


def staerke(f):
    """Regen von 0 bis 1: setzt nach Bild 8 ein, hört vor Bild 204 auf."""
    if f < 8 or f >= 204:
        return 0.0
    return min(1.0, (f - 8) / 32, (204 - f) / 14)


def stufe(f):
    """Wie weit der Schneemann zusammengesackt ist: 0 = ganz, 4 = nur noch der Kopf."""
    return sum(f >= s for s in SCHMELZEN) - sum(f >= s for s in ANGEPACKT)


def tanne(bild, x):
    for k in range(7):
        halb = min(2, (k + 1) // 3)
        bild.rechteck(x - halb, 6 + k, 2 * halb + 1, 1, TANNE)
    bild.setze(x, 13, STAMM)
    bild.setze(x, 5, KANTE)


def schirm_von_a(f):
    """Liefert (x0, dy, links, art, dach_x, c, hand_y) für das Kind mit dem Schirm oder None.
    art: offen, halb, zu; c = oberste Zeile des Schirmdachs."""
    if f < A_KOMMT or f >= HEIM_AB + 22:
        return None
    if f < A_DA:                                                   # rennt herbei, Schirm über sich
        x0 = A_X + (A_DA - f)
        return x0, 0, True, "offen", x0 - 2, 1, 8
    if f < SCHIRM_DRUEBER:                                         # neigt ihn zum Schneemann
        k = f - A_DA + 1
        return A_X, 0, True, "offen", A_X - 2 - k, 1, 8 + k // 3
    if f < SCHIRM_WEG:                                             # hält ihn drüber, hebt ihn mit
        c = min(1, stufe(f) - 1)
        return A_X, 0, True, "offen", DACH_X, c, 9 + c
    if f < SCHIRM_HALB:                                            # nimmt ihn zurück
        k = f - SCHIRM_WEG + 1
        return A_X, 0, True, "offen", DACH_X + k, -1, 8 - k // 3
    if f < SCHIRM_ZU:
        return A_X, 0, True, "halb", A_X - 2, -1, 6
    if f < JUBEL_AB:
        return A_X, 0, True, "zu", A_X - 2, 0, 8
    if f < HEIM_AB:                                                # hüpft
        return A_X, -((f - JUBEL_AB) // 3 % 2), True, "zu", A_X - 2, 0, 8
    return A_X + round((f - HEIM_AB) * 1.2), 0, False, "zu", 0, 0, 8


def dach_grenze(a, x):
    """Bis zu welcher Zeile (ausschließlich) der Regen in Spalte x fällt: bis zum Boden oder bis
    aufs offene Schirmdach."""
    if a and a[3] == "offen":
        d = abs(x - a[4])
        if d <= 7:
            return a[5] + (0 if d <= 3 else 1 if d <= 5 else 2)
    return 14


def regen(bild, f, a):
    for x, phase, rang in STRICHE:
        y = (phase + 2 * f) % 17
        if staerke(f - y // 2) * len(STRICHE) <= rang + 0.5:        # dieser Strich fällt gerade nicht
            continue
        grenze = dach_grenze(a, x)
        for yy in (y - 1, y):
            if 0 <= yy < grenze:
                bild.setze(x, yy, REGEN)
        if grenze < 14 and grenze <= y <= grenze + 1:               # spritzt auf dem Schirmdach
            bild.setze(x, grenze - 1, SPRITZER)
    if a and SCHIRM_DRUEBER <= f < SCHIRM_WEG and staerke(f) > 0.4:  # es tropft vom Schirmrand
        for x, versatz in ((a[4] - 7, 0), (a[4] + 7, 8)):
            y = a[5] + 3 + (f + versatz) % 17
            if y < 14:
                bild.setze(x, y, TROPFEN)


def schneemann(bild, f):
    m = stufe(f)
    froh = not TRAURIG_AB <= f < FROH_AB
    oben = 3 + m
    n = 4 - m                                                      # Zeilen Rumpf
    yb = oben + 7
    bild.rechteck(MITTE - 1, oben, 3, 2, HUT)
    bild.rechteck(MITTE - 2, oben + 2, 5, 1, HUT)
    if n == 0:                                                     # Matsch um den Kopf
        bild.rechteck(MITTE - 5, 13, 11, 1, WEISS_S)
    bild.rechteck(MITTE - 2, oben + 3, 5, 4, WEISS_S)
    for i, w in enumerate(RUMPF[n]):
        bild.rechteck(MITTE - w // 2, yb + i, w, 1, WEISS_S)
    for y in (10, 12):                                             # Kohleknöpfe
        if y >= yb:
            bild.setze(MITTE, y, SCHWARZ)
    if n >= 3:                                                     # Zweigarme: hoch oder hängend
        w = RUMPF[n][0] // 2
        for k in range(3):
            y = yb - k if froh else yb + k
            bild.setze(MITTE - w - 1 - k, y, ARM)
            bild.setze(MITTE + w + 1 + k, y, ARM)
    nass = staerke(f) > 0.3 and not SCHIRM_DRUEBER <= f           # Schmelzwasser läuft herunter
    if nass:
        for x, versatz in ((MITTE - 2, 0), (MITTE + 2, 6)):
            y = oben + 3 + (f + versatz) % 12
            if y <= 13:
                bild.setze(x, y, TROPFEN)
    bild.setze(MITTE - 1, oben + 4, SCHWARZ)                       # Gesicht
    bild.setze(MITTE + 1, oben + 4, SCHWARZ)
    bild.rechteck(MITTE, oben + 5, 3, 1, ORANGE)
    if froh:
        bild.rechteck(MITTE - 1, oben + 6, 3, 1, SCHWARZ)
    else:
        bild.setze(MITTE, oben + 6, SCHWARZ)


def pfuetze(bild, f):
    if f < 34 or f >= 214:
        return
    p = min(9, round((f - 34) / 8), round((214 - f) / 7))
    if p > 0:
        bild.rechteck(MITTE - p, 14, 2 * p + 1, 1, WASSER)


def beine(bild, x0, y, farbe, schritt):
    if schritt:
        bild.setze(x0 + 1, y, farbe)
    else:
        bild.setze(x0, y, farbe)
        bild.setze(x0 + 2, y, farbe)


def kind_b(bild, f):
    """Kind im gelben Regenmantel: rennt von links herbei, winkt, packt Schnee an, jubelt, geht."""
    if f < B_KOMMT or f >= HEIM_AB + 22:
        return
    if f < B_DA:                                                   # rennt herbei
        x0 = B_X - (B_DA - f)
        bild.figur(x0, 6, KIND_B, FARBEN_B)
        beine(bild, x0, 13, ROT, f // 2 % 2)
        return
    if f >= HEIM_AB:                                               # läuft heim
        x0 = B_X - (f - HEIM_AB)
        bild.figur(x0, 6, KIND_B, FARBEN_B, spiegeln=True)
        beine(bild, x0, 13, ROT, f // 2 % 2)
        return
    x0, dy, pose = B_X, 0, "steht"
    if f < SCHIRM_DRUEBER:
        pose = "winkt" if f // 3 % 2 else "steht"
    elif PACKEN_AB <= f < PACKEN_AB + 4 * TAKT:
        t = (f - PACKEN_AB) % TAKT
        pose = "hockt" if t < 5 else "traegt" if t < 9 else "drueckt" if t < 12 else "steht"
    elif JUBEL_AB <= f:
        pose, dy = "jubelt", -((f - JUBEL_AB + 3) // 3 % 2)
    if pose == "hockt":                                            # greift in den Schnee
        bild.figur(x0, 8, KIND_B[:6], FARBEN_B)
        bild.setze(x0 + 3, 12, GELB_M)
        bild.setze(x0 + 4, 13, WEISS_S)
        return
    if pose == "drueckt":
        x0 += 2
    bild.figur(x0, 6 + dy, KIND_B, FARBEN_B)
    beine(bild, x0, 13 + dy, ROT, 0)
    if pose == "traegt":                                           # Schneeklumpen vor der Brust
        bild.setze(x0 + 3, 10, GELB_M)
        bild.rechteck(x0 + 4, 9, 2, 2, WEISS_S)
    elif pose == "drueckt":
        bild.setze(x0 + 3, 10, GELB_M)
        bild.setze(x0 + 4, 10, HAUT)
        if (f - PACKEN_AB) % TAKT == 9:
            bild.rechteck(x0 + 4, 10, 2, 2, WEISS_S)
    elif pose == "winkt":
        bild.setze(x0 + 3, 8 + dy, GELB_M)
        bild.setze(x0 + 4, 7 + dy, HAUT)
    elif pose == "jubelt":
        for x in (x0 - 1, x0 + 3):
            bild.setze(x, 8 + dy, GELB_M)
            bild.setze(x, 7 + dy, HAUT)


def kind_a(bild, f, a):
    """Kind mit dem roten Schirm (Blick nach links, beim Heimgehen nach rechts)."""
    if not a:
        return
    x0, dy, links, art, dach_x, c, hand_y = a
    laeuft = f < A_DA or f >= HEIM_AB
    bild.figur(x0, 6 + dy, KIND_A, FARBEN_A, spiegeln=not links)
    beine(bild, x0, 13 + dy, HOSE, f // 2 % 2 if laeuft else 0)
    arm_x, hand_x = (x0 - 1, x0 - 2) if links else (x0 + 3, x0 + 4)
    for y in range(min(hand_y + 1, 9), max(hand_y, 9) + 1):
        bild.setze(arm_x, y + dy, JACKE)
    bild.setze(hand_x, hand_y + dy, HAUT)
    if art == "zu":                                                # zugeklappt, Spitze nach oben
        bild.rechteck(hand_x, hand_y - 5 + dy, 1, 5, ROT)
        bild.setze(hand_x, hand_y - 6 + dy, STANGE)
        return
    if dach_x < hand_x:                                            # schräg gehalten
        bild.linie(hand_x - 1, hand_y - 1, dach_x, c + 3, STANGE)
    else:
        bild.linie(hand_x, hand_y - 1, dach_x, c + 3, STANGE)
    for k, halb in enumerate((3, 5, 7) if art == "offen" else (1, 2, 3)):
        bild.rechteck(dach_x - halb, c + k, 2 * halb + 1, 1, ROT)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(HIMMEL)
        tanne(bild, 8)
        tanne(bild, 55)
        bild.rechteck(0, 14, B, 1, KANTE)
        bild.rechteck(0, 15, B, 1, BODEN)
        pfuetze(bild, f)
        a = schirm_von_a(f)
        regen(bild, f, a)
        schneemann(bild, f)
        kind_b(bild, f)
        kind_a(bild, f, a)
        liste.append(bild)
    return liste
