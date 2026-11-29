"""Kaminholz: Abend in der Weihnachtsstube. Im Kamin glimmt nur noch ein schwaches Feuer, die
Stube liegt im kühlen Blau, vor dem Kamin schläft die Katze eingerollt. Rechts geht die Tür auf,
Opa kommt mit einem Armvoll Scheiten aus der Winternacht herein, kniet sich vor den Kamin und legt
drei Scheite nach. Das Feuer lodert auf, das Licht in der Stube wird Stufe für Stufe wärmer; die
Katze wacht auf, streckt sich ausgiebig, macht einen Buckel und rollt sich wieder ein. Opa setzt
sich in den Sessel, hält die Hände ans Feuer und nickt ein. Als das Holz zu Glut heruntergebrannt
ist und es kühler wird, steht er auf und geht wieder hinaus, neues Holz holen.
Die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbige Wand (das wärmere Licht ist nur ein
anderer Wandton und kostet nichts), Tannengirlande als durchgehende Zeile
(ohne Kugeln: zwei Kugeln kosteten 5 KB), Natursteinkamin mit
breiten gleichen Pfeilern und nur einer Lagerfuge, das Feuer aus sieben Zungen von zwei Spalten mit
fünf Höhen, die Scheite im Feuer im selben Zweierraster und ohne helle Stirnseiten, Sessel und Tür
aus Rechtecken, die Katze ohne Streifen, kein Christbaum (hätte ein Viertel des Speichers gekostet).
"""
import math
import random

from basis import GELB, HAUT, NACHTBLAU, WEISS, Bild, mischen

NAME = "kaminholz"
TITEL = "Opa legt Holz nach"
MODELL = "Opus 5.5 hoch"

# ── Farben ─────────────────────────────────────────────────────────
# Licht in vier Stufen: kühles Blau bei schwacher Glut, warmes Rot, wenn das Feuer lodert
WAND_KALT, WAND_WARM = (16, 22, 62), (92, 30, 22)
BODEN_KALT, BODEN_WARM = (40, 40, 70), (150, 60, 20)
STEIN = (95, 95, 108)
FUGE = (58, 58, 70)
RUSS = (6, 2, 0)                               # Rückwand der Feueröffnung
SIMS = (49, 19, 0)                             # HELLBRAUN: Holz leuchtet orange, darum sehr dunkel
RINDE = (49, 19, 0)
SCHNITT = (82, 36, 6)                          # helle Stirnseite der Scheite (Helligkeitsstufe 10)
GLUT_ROT = (150, 15, 0)
GLUT_DUNKEL = (90, 8, 0)
FLAMME_ROT = (235, 60, 0)
FLAMME_ORANGE = (255, 150, 0)
FLAMME_GELB = (255, 225, 90)
GIRLANDE = (0, 110, 35)
SESSEL = (0, 85, 40)                           # dunkelgrüner Samt
SESSEL_DUNKEL = (0, 42, 20)
TUER = (45, 17, 0)                             # bei 67 % Helligkeit noch nicht schwarz
RAHMEN = (80, 34, 5)
KLINKE = (255, 190, 0)
STROHSTERN = (255, 200, 60)
SCHNEE_DRAUSSEN = (190, 200, 235)
HAAR = (200, 200, 215)
AUGE = (40, 20, 10)
JACKE = (175, 20, 25)                          # rote Strickjacke
HOSE = (55, 60, 100)
SCHUH = (20, 20, 32)
FELL = (55, 22, 2)                             # Katze: sehr dunkles Braun, liegt vor grauem Stein
FELL_DUNKEL = (16, 5, 0)
KATZENAUGE = (120, 220, 0)
KATZENNASE = (255, 80, 130)

# ── Lage ───────────────────────────────────────────────────────────
KX0, KX1 = 3, 38                               # Kamin (Stein) von Spalte bis Spalte, Zeilen 5–14
OX, OB, OY = 14, 14, 7                         # Feueröffnung: links, Breite, oberste Zeile (bis 14)
ZUNGEN = OB // 2                               # Flammenzungen, je 2 Spalten
ZUNGEN_HOEHEN = (0, 1, 2, 4, 6)                # nur diese Höhen: gleiche Zungen wiederholen sich öfter
SCHEITE = [(14, 13, 6), (22, 13, 6), (18, 12, 6)]   # im Feuer: x, Zeile, Länge (im Zweierraster)
KERZE_X = 34                                   # Kerze auf dem Sims (2 Spalten)
TX = 57                                        # Tür: Rahmen 57 und 63, Blatt 58–62, Zeilen 3–14
SX = 43                                        # Sessel ab Spalte 43 (Lehne rechts, Blick zum Feuer)
KATZE_X = 4                                    # Katze vor dem linken Kaminpfeiler

# ── Ablauf ─────────────────────────────────────────────────────────
T_TUER_AUF, T_HEREIN, T_TUER_ZU = 10, 15, 32
X_TUER, X_KNIE, X_SITZ = 57, 29, 43            # Opa: in der Tür, vor dem Kamin, im Sessel (linke Spalte)
T_KNIE = T_HEREIN + 2 * (X_TUER - X_KNIE)      # 71: kniet nieder
LEGEN = 12                                     # Bilder je Scheit
T_LEGEN = T_KNIE + 3                           # 74
T_AUF = T_LEGEN + 3 * LEGEN + 2                # 112: steht wieder auf
T_SESSEL = T_AUF + 3                           # dreht sich um und geht zum Sessel
T_SITZT = T_SESSEL + 2 * (X_SITZ - X_KNIE)     # 143
T_HAENDE = T_SITZT + 6                         # hält die Hände ans Feuer
T_NICKT = T_SITZT + 32                         # nickt ein
T_STEHT = 200                                  # steht auf …
T_GEHT = T_STEHT + 3                           # … und geht hinaus
T_TUER2 = T_GEHT + 2 * (X_TUER - 5 - X_SITZ)   # 221: Tür geht auf
T_WEG = T_GEHT + 2 * (64 - X_SITZ)             # 245: draußen, die Tür fällt zu

# Feuer: Glut – lodert nach dem Nachlegen auf – brennt herunter – Glut
F_AUF, F_VOLL, F_AB, F_GLUT = T_LEGEN + 6, T_AUF + 20, 185, 246

# Katze
T_WACH, T_STEH, T_STRECK, T_BUCKEL, T_LEGT, T_ROLLT, T_SCHLAEFT = 135, 143, 149, 163, 175, 183, 191

# ── Figuren ────────────────────────────────────────────────────────
# Opa (Blick nach links), 10 Zeilen ab Zeile 5: g Haar, h Haut, a Auge, w Schnurrbart, j Jacke,
# p Hose, s Schuh, L Rinde, e Stirnseite der Scheite
OPA_KOPF = ["...ggg.", "..hhhg.", "..ahhg.", "..wwhj."]
OPA_HOLZ = ["eLLLejj", ".eLLLej", ".hh.jjj", "...jjjj"]          # Armvoll Scheite vor der Brust
OPA_LEER = ["...jjjj", "...jjjj", "...hjjj", "...jjjj"]
OPA_BEINE = [["...p..p", "..ss.ss"], ["....pp.", "...sss."]]     # Schritt: auseinander, zusammen
# kniend, 8 Zeilen ab Zeile 7; der Arm wird eigens gezeichnet
OPA_KNIET = ["...ggg.", "..hhhg.", "..ahhg.", "..wwjjj", "...jjjj", "...jjjj", "..ppppp", "..pp.ss"]
# sitzend im Sessel (Blick nach links): Kopf und Rumpf 5 Zeilen ab Zeile 6, Beine 4 Zeilen ab Zeile 11
OPA_OBEN = ["....ggg.", "...hhhg.", "...ahhg.", "...wwjj.", "....jjjj"]
OPA_UNTEN = ["pppppjjj", "pp......", "pp......", "ss......"]
OPA_FARBEN = {"g": HAAR, "h": HAUT, "a": AUGE, "w": HAAR, "j": JACKE, "p": HOSE, "s": SCHUH,
              "L": RINDE, "e": SCHNITT}

# Katze (Kopf links, zum Feuer hin): k Fell, d geschlossenes Auge, a Auge, n Nase
KATZE_RUND = ["k.k.....", "kdkkkkkk", "kkkkkkkk"]                 # eingerollt, 3 Zeilen
KATZE_LIEGT = ["k.k.....", "kak.....", "kkkkkkkk", "kkkkkkkk"]   # liegt, Kopf hoch
KATZE_STEHT = ["k.k......", "kak.....k", "nkkkkkkkk", ".kkkkkkk.", ".k.k..k.k"]
KATZE_STRECKT = ["........k", "......kkk", ".k.k.kkkk", ".kakkk.k.", "kkkk...k."]   # vorn tief, Po hoch
KATZE_BUCKEL = ["...kkk...", "k.kkkkkk.", "kakk...kk", "nk.....kk", ".k.....k."]
KATZE_FARBEN = {"k": FELL, "d": FELL_DUNKEL, "a": KATZENAUGE, "n": KATZENNASE}


def staerke(f):
    """Stärke des Feuers: 0.25 (Glut) bis 1."""
    if f < F_AUF or f >= F_GLUT:
        return 0.25
    if f < F_VOLL:
        return 0.25 + 0.75 * (f - F_AUF) / (F_VOLL - F_AUF)
    if f < F_AB:
        return 1.0
    return 1.0 - 0.75 * (f - F_AB) / (F_GLUT - F_AB)


def licht(f):
    """Wärme des Lichts in vier deutlichen Stufen (0 kühl … 3 warm), folgt dem Feuer."""
    return min(3, max(0, round((staerke(f) - 0.25) / 0.75 * 3.4)))


def feuer_folge(n):
    """Höhe jeder Flammenzunge je Bild, in der Mitte am höchsten, mit der Stärke des Feuers."""
    z = random.Random(87)
    folge = []
    for f in range(n):
        s = staerke(f)
        hoehen = []
        for j in range(ZUNGEN):
            rand = abs(j - (ZUNGEN - 1) / 2) / (ZUNGEN / 2)
            grund = (1 - 0.7 * rand * rand) * (5.0 + 1.5 * math.sin(f * 0.6 + j * 1.7))
            soll = s * (grund + z.choice((-1, 0, 0, 1)))
            hoehen.append(min(ZUNGEN_HOEHEN, key=lambda h: abs(h - soll)))
        folge.append(hoehen)
    return folge


FEUER_FOLGE = feuer_folge(255)


def zunge(bild, x, h):
    """Eine Flammenzunge, 2 Spalten breit, h Zeilen hoch ab Zeile 14: unten gelb, darüber orange
    und rot, die Spitze dunkelrot."""
    gelb, orange = h // 3, (h + 1) // 3
    for k in range(h):
        farbe = (FLAMME_GELB if k < gelb else FLAMME_ORANGE if k < gelb + orange
                 else FLAMME_ROT if k < h - 1 or h < 3 else GLUT_ROT)
        bild.rechteck(x, 14 - k, 2, 1, farbe)


def scheit(bild, x, y, laenge, glut=0.0, enden=True):
    """Ein Scheit, eine Zeile hoch; in der Hand mit hellen Stirnseiten, im Feuer ohne (sonst passt
    es nicht ins Zweierraster der Zungen), dort glüht es zuletzt rot."""
    bild.rechteck(x, y, laenge, 1, mischen(RINDE, GLUT_ROT, glut))
    if enden:
        bild.setze(x, y, SCHNITT)
        bild.setze(x + laenge - 1, y, SCHNITT)


def gelegt(f):
    """Wie viele Scheite schon im Feuer liegen."""
    if f < T_LEGEN:
        return 0
    return min(3, (f - T_LEGEN + LEGEN // 2) // LEGEN)


def raum(bild, f):
    w = licht(f) / 3
    bild.rechteck(0, 0, 64, 15, mischen(WAND_KALT, WAND_WARM, w))
    bild.rechteck(0, 15, 64, 1, mischen(BODEN_KALT, BODEN_WARM, w))
    bild.rechteck(0, 0, 64, 1, GIRLANDE)                      # Tannengirlande unter der Decke


def kamin(bild, f):
    bild.rechteck(KX0, 5, KX1 - KX0 + 1, 10, STEIN)
    bild.rechteck(KX0, 9, KX1 - KX0 + 1, 1, FUGE)
    bild.rechteck(OX, OY, OB, 15 - OY, RUSS)
    bild.rechteck(OX, 14, OB, 1, GLUT_ROT if (f // 7) % 3 else GLUT_DUNKEL)   # die alte Glut
    for j, h in enumerate(FEUER_FOLGE[f]):
        zunge(bild, OX + 2 * j, h)
    for i, (x, y, laenge) in enumerate(SCHEITE[:gelegt(f)]):
        glut = 0.0
        if f >= F_AB:                                         # das Holz brennt zu Glut herunter
            glut = min(1.0, max(0.0, (f - F_AB - i * 8) / 30))
            if f >= 222 + (2 - i) * 7:                        # das oberste Scheit zuerst
                continue
        scheit(bild, x, y, laenge, round(glut * 2) / 2, enden=False)
    bild.rechteck(KX0 - 1, 4, KX1 - KX0 + 3, 1, SIMS)          # Sims
    bild.rechteck(KERZE_X, 2, 2, 2, WEISS)                    # dicke Kerze auf dem Sims
    bild.setze(KERZE_X + (f // 4) % 3 // 2, 1, GELB if (f // 3) % 5 else (255, 120, 0))


def tuer(bild, f):
    """Tür rechts: Blatt mit Klinke; offen sieht man hinaus in die Winternacht."""
    if T_TUER_AUF <= f < T_TUER_ZU + 6:
        offen = min(3, (f - T_TUER_AUF) // 2 + 1, (T_TUER_ZU + 6 - f) // 2 + 1)
    elif T_TUER2 <= f < T_WEG + 6:
        offen = min(3, (f - T_TUER2) // 2 + 1, (T_WEG + 6 - f) // 2 + 1)
    else:
        offen = 0
    bild.rechteck(TX, 3, 7, 12, RAHMEN)
    if offen:
        bild.rechteck(TX + 1, 4, 5, 11, NACHTBLAU)
        bild.rechteck(TX + 1, 13, 5, 2, SCHNEE_DRAUSSEN)
        for x, y in ((TX + 2, 0), (TX + 4, 5)):               # zwei Flocken draußen
            bild.setze(x, (y + f // 3) % 9 + 4, SCHNEE_DRAUSSEN)
        breite = (5, 3, 2, 1)[offen]
        bild.rechteck(TX + 6 - breite, 4, breite, 11, TUER)
    else:
        bild.rechteck(TX + 1, 4, 5, 11, TUER)
        bild.setze(TX + 1, 9, KLINKE)
        bild.figur(TX + 2, 5, [".s.", "sss", ".s."], {"s": STROHSTERN})     # Strohstern an der Tür


def sessel(bild):
    """Ohrensessel mit Volant bis zum Boden: hohe Lehne rechts, Armlehne und Sitz als ein Block
    (lauter gleiche Spalten), eine dunkle Naht unter dem Sitzkissen."""
    bild.rechteck(SX + 9, 5, 3, 10, SESSEL)                   # Lehne
    bild.rechteck(SX, 9, 9, 6, SESSEL)                        # Armlehne, Sitz, Volant
    bild.rechteck(SX, 12, 12, 1, SESSEL_DUNKEL)


def opa_steht(bild, x, holz, schritt, spiegeln=False):
    zeilen = OPA_KOPF + (OPA_HOLZ if holz else OPA_LEER) + OPA_BEINE[schritt]
    bild.figur(x, 5, zeilen, OPA_FARBEN, spiegeln)


def opa(bild, f):
    if T_HEREIN <= f < T_KNIE:                                # herein mit dem Holz
        t = f - T_HEREIN
        opa_steht(bild, X_TUER - t // 2, True, (t // 3) % 2)
    elif T_KNIE <= f < T_AUF:                                 # kniet und legt nach
        bild.figur(X_KNIE, 7, OPA_KNIET, OPA_FARBEN)
        rest = 3 - gelegt(f)
        t = f - T_LEGEN
        if 0 <= t < 3 * LEGEN:
            i, u = divmod(t, LEGEN)
            x, y, laenge = SCHEITE[i]
            weit = min(1.0, min(u, LEGEN - u) / (LEGEN / 2) * 1.3)     # Hand fährt hin und zurück
            hx = round(X_KNIE + 2 - (X_KNIE + 2 - (x + laenge)) * weit)
            bild.rechteck(hx, 11, X_KNIE + 3 - hx, 1, JACKE)
            bild.setze(hx, 11, HAUT)
            if u < LEGEN // 2:                                # mit dem Scheit in der Hand
                scheit(bild, hx - laenge + 1, 12, laenge)
                rest -= 1
        for k in range(rest):                                 # die übrigen im anderen Arm
            scheit(bild, X_KNIE + 3, 11 - k, 3)
    elif T_AUF <= f < T_SITZT:                                # dreht sich um, zum Sessel
        t = max(0, f - T_SESSEL)
        opa_steht(bild, X_KNIE + t // 2, False, (t // 3) % 2, spiegeln=True)
    elif T_SITZT <= f < T_STEHT:
        nickt = T_NICKT <= f < T_STEHT - 6 and (f - T_NICKT) % 24 < 14
        bild.figur(X_SITZ, 6 + nickt, OPA_OBEN, OPA_FARBEN)
        bild.figur(X_SITZ, 11, OPA_UNTEN, OPA_FARBEN)
        if T_HAENDE <= f < T_HAENDE + 18:                     # Hände ans Feuer, reibt sie
            bild.rechteck(X_SITZ + 1, 10, 3, 1, JACKE)
            bild.setze(X_SITZ + (f // 2) % 2, 10, HAUT)
        else:                                                 # Hand auf dem Knie
            bild.setze(X_SITZ + 3, 10, HAUT)
    elif T_STEHT <= f < T_WEG:                                # hinaus, neues Holz holen
        t = max(0, f - T_GEHT)
        opa_steht(bild, X_SITZ + t // 2, False, (t // 3) % 2, spiegeln=True)


def katze(bild, f):
    if T_WACH <= f < T_STEH or T_LEGT <= f < T_ROLLT:
        zeilen, y = KATZE_LIEGT, 11
    elif T_STRECK <= f < T_BUCKEL:
        zeilen, y = KATZE_STRECKT, 10
    elif T_BUCKEL <= f < T_BUCKEL + 8:
        zeilen, y = KATZE_BUCKEL, 10
    elif T_STEH <= f < T_LEGT:
        zeilen, y = KATZE_STEHT, 10
    else:
        zeilen, y = KATZE_RUND, 12
    bild.figur(KATZE_X, y, zeilen, KATZE_FARBEN)
    if T_ROLLT <= f < T_SCHLAEFT:                             # eingerollt, die Augen noch offen
        bild.setze(KATZE_X + 1, 13, KATZENAUGE)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild()
        raum(bild, f)
        kamin(bild, f)
        tuer(bild, f)
        sessel(bild)
        opa(bild, f)
        katze(bild, f)
        liste.append(bild)
    return liste
