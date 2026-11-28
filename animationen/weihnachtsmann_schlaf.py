"""Weihnachtsmann schläft am Kamin: Heiligabend zu Hause, die Arbeit ist getan. Links prasselt das
Feuer, der Weihnachtsmann liegt im Sessel, die Stiefel auf dem Hocker, die Hände auf dem Bauch,
die Katze auf dem Schoß. Er schnarcht: Mit jedem Atemzug hebt sich der Bauch, vor der Nase wächst
ein Bläschen, löst sich, schwebt davon und platzt (die Katze zuckt mit dem Ohr). Dabei rutscht ihm
die Mütze Stufe für Stufe ins Gesicht. Das dritte Bläschen treibt über die Katze – sie wacht auf,
hebt die Pfote und patscht es weg. Als die Mütze über der Nase hängt und bei jedem Schnarcher
hüpft, schiebt er sie im Halbschlaf mit der Hand zurück, schmatzt und schnarcht weiter.
Die Runde geht ohne Sprung in sich über – 255 Bilder (fünf Atemzüge zu 51 Bildern; das letzte
Bläschen schwebt über das Rundenende hinweg).

Sparsam gezeichnet (27.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbige Wand, die Girlande als durchgehende Zeile
(kostet fast nichts) mit nur zwei Kugeln, das Feuer aus sechs Zungen von zwei Spalten mit vier
Höhen, Sessel und Hocker aus Rechtecken, die Katze ohne Streifen (gleiche Spalten), der Schwanz
an ihrer letzten Spalte, kein Baum (hätte rund ein Viertel des Speichers gekostet).
"""
import math
import random

from basis import GELB, GRUEN, HAUT, HELLBLAU, HELLBRAUN, ROT, WEISS, B, Bild

NAME = "weihnachtsmann_schlaf"
TITEL = "Der Weihnachtsmann schläft am Kamin"

WAND = (10, 6, 26)
BODEN = (33, 17, 5)
GIRLANDE = (0, 120, 35)                        # Tannengirlande unter der Decke
ZIEGEL = (150, 45, 25)
FUGE = (90, 30, 20)
HOLZ = (33, 15, 4)
RUSS = (8, 2, 0)                               # Rückwand der Feueröffnung
GLUT_ROT = (150, 15, 0)
FLAMME_ROT = (235, 60, 0)
FLAMME_ORANGE = (255, 150, 0)
FLAMME_GELB = (255, 225, 90)
SESSEL = (25, 45, 140)
STIEFEL = (75, 75, 95)
AUGE = (50, 25, 10)
NASE = (255, 70, 70)
MUND = (120, 0, 20)
FELL = (165, 165, 180)
AUGE_ZU = (85, 85, 105)
SCHNAUZE = (255, 80, 130)

ATEM = 51                                      # Bilder je Atemzug (teilt 255): fünf Atemzüge je Runde
OX, OB = 2, 12                                 # Feueröffnung: links, Breite
ZUNGEN = OB // 2                               # Flammenzungen, je 2 Spalten
ZUNGEN_HOEHEN = (1, 3, 5, 7)                   # nur diese Höhen: gleiche Zungen wiederholen sich öfter
KUGELN = (22, 61)                              # rote Kugeln an der Girlande (2 breit); jede kostet rund 1 KB
X0 = 27                                        # linke Kante der Stiefel; alle Spalten am Sessel zählen von hier

# Weihnachtsmann von der Seite (Blick nach links), ab Zeile 3: Haar, Stirn, Auge (zu), Nase,
# Schnurrbart, Bart über dem Bauch, darunter die langen Beine bis zu den Stiefeln auf dem Hocker
MANN = ["......................hhhww",
        ".....................hhhhww",
        ".....................haahww",
        "....................nhhhhww",
        "....................wwwwwrr",
        "................rrrrrwwwwrr",
        "...............rrrrrrrrrrrr",
        "bb.............rrrrrrrrrrrr",
        "bbwrrrrrrrrrrrrrrrrrrrrrrrr",
        "bbwrrrrrrrrrrrrrrrrrrrrrrrr"]
MANN_FARBEN = {"h": HAUT, "w": WEISS, "a": AUGE, "n": NASE, "r": ROT, "b": STIEFEL}
# Mütze ab Spalte 21, Zeile 1: Zipfel mit Bommel hängt hinten herunter
MUETZE = ["..rrrr.", ".rrrrrr", "wwwwwwr", "......r", "......w"]
MUETZE_LAGE = [(0, 0), (0, 1), (-1, 2), (-2, 3)]                    # rutscht: Versatz je Stufe (3 = über der Nase)

# Katze ab Spalte 6, Zeile 7 (Kopf links, Gesicht zum Betrachter); der Schwanz hängt über das Bein
KATZE_SCHLAEFT = ["..........", "k...k.....", "kkkkkkkkkk", "kdkdkkkkkk"]
KATZE_WACH = ["k...k.....", "kkkkk.....", "kakakkkkkk", "kknkkkkkkk"]
KATZE_FARBEN = {"k": FELL, "d": AUGE_ZU, "a": GELB, "n": SCHNAUZE}

BLASE = [".oo.", "o..o", "o..o", ".oo."]
LOEST_SICH = 38                                # im Atemzug: das Bläschen löst sich von der Nase
SCHWEBT = 24                                   # so viele Bilder schwebt es, dann platzt es (3 Bilder)
T_WACH, T_PFOTE, T_PATSCH, T_SCHLAF = 147, 155, 161, 174             # Katze und das dritte Bläschen
T_NASE = 3 * ATEM + 15                         # 168: die Mütze hängt über der Nase
T_HAND = 190                                   # die Hand schiebt die Mütze zurück
#          Spalte der Hand (rechte der beiden), Zeile, Stufe der Mütze – je Eintrag zwei Bilder
SCHIEBEN = [(18, 7, 3), (19, 7, 3), (19, 6, 2), (19, 5, 1), (19, 4, 0), (19, 4, 0), (19, 6, 0), (18, 7, 0)]
T_FERTIG = T_HAND + 2 * len(SCHIEBEN)          # 206: die Hände liegen wieder auf dem Bauch


def feuer_folge(n):
    """Höhe jeder Flammenzunge je Bild (Zeilen über dem Holz), in der Mitte am höchsten."""
    z = random.Random(1224)
    folge = []
    for f in range(n):
        hoehen = []
        for j in range(ZUNGEN):
            rand = abs(j - (ZUNGEN - 1) / 2) / (ZUNGEN / 2)
            grund = (1 - 0.6 * rand * rand) * (5.0 + 1.5 * math.sin(f * 2 * math.pi / 17 + j * 1.3))
            soll = grund + z.choice((-1, 0, 0, 1))
            hoehen.append(min(ZUNGEN_HOEHEN, key=lambda h: abs(h - soll)))
        folge.append(hoehen)
    return folge


FEUER_FOLGE = feuer_folge(255)


def zunge(bild, x, h):
    """Eine Flammenzunge, 2 Spalten breit, h Zeilen hoch über dem Holz (Zeile 15):
    unten gelb, darüber orange und rot, die Spitze dunkelrot."""
    gelb, orange = h // 3, (h + 1) // 3
    for k in range(h):                                               # k = 0 unten
        farbe = (FLAMME_GELB if k < gelb else FLAMME_ORANGE if k < gelb + orange
                 else FLAMME_ROT if k < h - 1 or h < 3 else GLUT_ROT)
        bild.rechteck(x, 14 - k, 2, 1, farbe)


def kamin(bild, f):
    bild.rechteck(0, 5, OX + OB + 2, 11, ZIEGEL)                     # Ziegel mit zwei Lagerfugen
    for y in (8, 12):
        bild.rechteck(0, y, OX + OB + 2, 1, FUGE)
    bild.rechteck(OX, 6, OB, 10, RUSS)
    bild.rechteck(OX, 15, OB, 1, HOLZ)
    for j, h in enumerate(FEUER_FOLGE[f - f % 2]):                   # jedes zweite Bild neu: ruhiger
        zunge(bild, OX + 2 * j, h)
    k, t = divmod(f, 17)                                             # ab und zu steigt ein Funke auf
    if t < 5:
        x, y = OX + 1 + (k * 5) % 10, 9 - t
        if bild.hole(x, y) == RUSS:
            bild.setze(x, y, FLAMME_GELB if t < 2 else FLAMME_ORANGE if t < 4 else FLAMME_ROT)
    bild.rechteck(0, 3, OX + OB + 3, 2, HELLBRAUN)                   # Sims


def sessel(bild):
    bild.rechteck(X0 + 28, 2, 4, 13, SESSEL)                         # Lehne
    bild.rechteck(X0 + 11, 13, 21, 2, SESSEL)                        # Sitz
    bild.rechteck(X0 - 1, 13, 7, 2, SESSEL)                          # Hocker


def muetze_stufe(f):
    """Die Mütze rutscht bei jedem Einatmen eine Stufe tiefer; am Ende schiebt die Hand sie zurück."""
    if f < T_HAND:
        return 0 if f < ATEM + 12 else 1 if f < 2 * ATEM + 12 else 2 if f < T_NASE else 3
    return SCHIEBEN[(f - T_HAND) // 2][2] if f < T_FERTIG else 0


def mann(bild, f):
    n, u = divmod(f, ATEM)
    bild.figur(X0, 3, MANN, MANN_FARBEN)
    schmatzt = T_FERTIG + 2 <= f < T_FERTIG + 12 and (f - T_FERTIG) % 4 >= 2
    if (20 <= u < LOEST_SICH and n != 3) or schmatzt:                # schnarcht: der Mund steht offen
        bild.setze(X0 + 21, 8, MUND)
    dx, dy = MUETZE_LAGE[muetze_stufe(f)]
    if T_NASE + 6 <= f < T_HAND and (f - T_NASE) % 6 < 3:            # darunter schnarcht es weiter: sie hüpft
        dy -= 1
    bild.figur(X0 + 21 + dx, 1 + dy, MUETZE, MANN_FARBEN)
    # Hände (grüne Fäustlinge): liegen auf dem Bauch und heben sich mit dem Atem
    if T_HAND <= f < T_FERTIG:                                       # … oder schieben die Mütze hoch
        hx, hy, _ = SCHIEBEN[(f - T_HAND) // 2]
        bild.rechteck(X0 + hx - 1, hy + 2, 2, 6 - hy, ROT)           # Ärmel
        bild.rechteck(X0 + hx - 1, hy + 1, 2, 1, WEISS)
        bild.rechteck(X0 + hx - 1, hy, 2, 1, GRUEN)
    else:
        y = 7 if 10 <= u < 30 else 8
        bild.rechteck(X0 + 16, y, 2, 1, GRUEN)
        bild.setze(X0 + 18, y, WEISS)


def katze(bild, f):
    wach = T_WACH <= f < T_SCHLAF
    bild.figur(X0 + 6, 7, KATZE_WACH if wach else KATZE_SCHLAEFT, KATZE_FARBEN)
    if not wach and f % ATEM in (12, 13, 16, 17) and f // ATEM in (0, 1, 2):
        bild.setze(X0 + 10, 8, WAND)                                 # zuckt mit dem Ohr, wenn ein Bläschen platzt
    bild.setze(X0 + 15, 11, FELL)                                    # Schwanz hängt über das Bein, die Spitze pendelt
    pendelt = (f // 3) % 2 if wach else f % 85 in (40, 41, 42, 43, 48, 49, 50, 51)
    bild.setze(X0 + 15 - pendelt, 12, FELL)
    if T_PFOTE <= f < T_PATSCH + 4:                                  # Pfote hoch – und patsch
        hoch = 3 if T_PATSCH - 2 <= f < T_PATSCH + 2 else 2
        bild.rechteck(X0 + 5, 9 - hoch, 1, hoch, FELL)


def platzt(bild, x, y):
    for dx, dy in ((-1, -1), (4, -1), (-1, 4), (4, 4)):
        bild.setze(x + dx, y + dy, HELLBLAU)


def blasen(bild, f):
    n, u = divmod(f, ATEM)
    if n != 3 and 20 <= u < LOEST_SICH:                              # wächst vor der Nase (nicht unter der Mütze)
        stufe = (u - 20) // 5
        x, y = X0 + 19, 5
        if stufe == 0:
            bild.setze(x, y, HELLBLAU)
        elif stufe == 1:
            bild.rechteck(x - 1, y - 1, 2, 2, HELLBLAU)
        elif stufe == 2:
            for dx, dy in ((-1, -2), (-2, -1), (0, -1), (-1, 0)):
                bild.setze(x + dx, y + dy, HELLBLAU)
        else:
            bild.figur(x - 3, y - 3, BLASE, {"o": HELLBLAU})
    for m in (0, 1, 2, 4):                                           # schwebt davon (das letzte über das Rundenende)
        k = (f - (m * ATEM + LOEST_SICH)) % 255
        if m == 2:                                                   # treibt über die Katze, bis die Pfote es trifft
            ende = T_PATSCH - (m * ATEM + LOEST_SICH)
            if k < ende:
                bild.figur(X0 + 16 - min(12, k * 2 // 3), 2 - (1 if 5 <= k < 12 else 0), BLASE, {"o": HELLBLAU})
            elif k < ende + 3:
                platzt(bild, X0 + 4, 2)
        elif k < SCHWEBT:
            bild.figur(X0 + 16 - k // 2, 2 - k // 12, BLASE, {"o": HELLBLAU})
        elif k < SCHWEBT + 3:
            platzt(bild, X0 + 16 - SCHWEBT // 2, 1)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        bild.rechteck(0, 0, B, 1, GIRLANDE)
        for x in KUGELN:
            bild.rechteck(x, 1, 2, 1, ROT)
        bild.rechteck(0, 15, B, 1, BODEN)
        kamin(bild, f)
        sessel(bild)
        mann(bild, f)
        katze(bild, f)
        blasen(bild, f)
        liste.append(bild)
    return liste
