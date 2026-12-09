"""Reste essen: Nachts schleicht Papa im gestreiften Schlafanzug mit Zipfelmütze in die dunkle
Küche (im Fenster Mond und Schnee) und zieht den großen Kühlschrank auf – innen leuchten die
gestapelten bunten Restedosen, unten der Braten auf der Platte. Er staunt, hebt fünf Dosen heraus
und über den Kopf auf den Turm auf seinem Arm, stößt die Tür mit der Hüfte zu und balanciert den
schwankenden Turm hinaus (vor und zurück, immer unter den Turm). Dann kommt er wieder: Es ist
noch mehr da. 255 Bilder, die Runde schließt mit der leeren, dunklen Küche.

Sparsam gezeichnet: Die Matrix speichert jedes Bild spaltenweise komprimiert. Darum sind die Dosen
drei gleiche Spalten breit, Kühlschrankfront, Wand und Arbeitsplatte bestehen aus gleichen
Spalten, und im Hintergrund bewegt sich nichts.
"""
import math

from basis import (B, GELB, HAUT, HELLBLAU, LILA, NACHTBLAU, ORANGE, PINK, ROT, TUERKIS,
                   WEISS, Bild, mischen)

NAME = "reste_essen"
TITEL = "Reste essen"
MODELL = "Fable xhigh"

GRUEN = (0, 220, 60)
WAND = NACHTBLAU
PLATTE = (46, 50, 70)                          # Arbeitsplatte hinten (gedämpft)
SCHRANK = (12, 12, 30)
BODEN = (30, 32, 48)
BODEN_HELL = (110, 120, 150)                   # Lichtschein aus dem Kühlschrank
FRONT = (62, 70, 92)                           # Kühlschranktür außen
GRIFF = (180, 190, 215)
RAHMEN = (96, 104, 130)
LICHT = (105, 120, 160)                        # Rückwand innen, beleuchtet
BRETT = (215, 228, 255)
TUER_INNEN = (70, 78, 102)
FLASCHE = (0, 170, 60)
SAFT = (255, 120, 0)
MILCH = (235, 240, 255)
BRATEN = (120, 44, 0)                          # dunkler als die orange Dose, vor der hellen Rückwand
PLATTE_W = (225, 232, 255)
PETERSILIE = (0, 200, 40)
FENSTER = (70, 76, 100)                        # Rahmen
NACHT = (0, 0, 70)                             # Himmel hinter der Scheibe
MOND = (240, 230, 170)
SCHNEE_W = (190, 200, 235)
SCHEIN = [(16, 4, (16, 20, 62)), (20, 6, (6, 8, 40))]   # Lichtschein an der Wand: x, Breite, Farbe
MUETZE = ROT
BOMMEL = WEISS
AUGE = (50, 25, 10)
STREIF = (0, 70, 255)                          # Schlafanzug blau-weiß
HELL = (170, 200, 255)
SCHLAPPEN = (255, 40, 40)

# Dosen im Kühlschrank: drei Stapel (x), Dosen von oben (y); Zwischenboden in Zeile 7, darunter
# links der Braten auf der Platte, rechts noch ein Stapel
STAPEL_X = (4, 8, 12)
DOSEN_Y = (1, 3, 5, 8, 10, 12)
DOSEN = [[LILA, GELB, HELLBLAU],
         [GRUEN, PINK, ORANGE],
         [ROT, GELB, TUERKIS, PINK, HELLBLAU, GRUEN]]
BRATEN_BILD = ["....k..", "..rrrr.", ".rrrrr.", "grrrrrg", "ppppppp"]     # ab Zeile 9, Spalte 4
BRATEN_FARBEN = {"k": MILCH, "r": BRATEN, "g": PETERSILIE, "p": PLATTE_W}
HOLEN = [(2, 0), (2, 1), (2, 2), (1, 0), (1, 1)]     # in dieser Folge nimmt Papa sie heraus

# Ablauf
KOMMT = 40                                     # herein bis vor den Kühlschrank
AUF = 56                                       # greifen, Tür auf, staunen
JE_DOSE = 16
ZU = AUF + JE_DOSE * len(HOLEN)                # 136: Tür mit der Hüfte zu
LOS = ZU + 12                                  # 148: mit dem Turm hinaus
WEG = 100                                      # so viele Bilder bis hinter den rechten Rand
PX_STEHT = 17                                  # linke Spalte der Figur vor dem Kühlschrank

# Papa, Blick nach links (5 breit, Körper in Spalte 1–3, vorn Nase, Bauch und Schlappen);
# Zeile 4 bis 14
PAPA = ["..mm.", ".mmmm", ".ahhw", "hhhh.", ".BBB.", "WWWW.", "BBBB.", ".WWW.", ".BBB."]
BEINE = [[".W.W.", "pp.p."], ["..W..", ".pp.."]]
FARBEN = {"m": MUETZE, "w": BOMMEL, "a": AUGE, "h": HAUT, "B": STREIF, "W": HELL, "p": SCHLAPPEN}


def dose(bild, x, y, farbe):
    """Restedose: drei breit, heller Deckel, darunter die Farbe."""
    bild.rechteck(x, y, 3, 1, mischen(farbe, WEISS, 0.55))
    bild.rechteck(x, y + 1, 3, 1, farbe)


def fenster(bild):
    """Fenster zur Winternacht: zwei Scheiben, Mond, Schnee auf dem Sims und in der Ecke."""
    bild.rechteck(40, 1, 11, 7, FENSTER)
    bild.rechteck(39, 7, 13, 1, FENSTER)
    for x0 in (41, 46):
        bild.rechteck(x0, 2, 4, 5, NACHT)
        bild.rechteck(x0, 6, 4, 1, SCHNEE_W)
    bild.rechteck(41, 5, 2, 1, SCHNEE_W)
    bild.rechteck(47, 2, 2, 2, MOND)


def kueche(bild, stufe, fehlen):
    """Wand, Arbeitsplatte, Boden und der Kühlschrank; stufe 0 zu, 1 und 2 halb, 3 ganz offen."""
    fenster(bild)
    bild.rechteck(16, 10, B - 16, 1, PLATTE)
    bild.rechteck(16, 11, B - 16, 4, SCHRANK)
    bild.rechteck(0, 15, B, 1, BODEN)
    if stufe:                                                        # Lichtschein auf Boden und Wand
        bild.rechteck(3, 15, 10 + 6 * stufe, 1, BODEN_HELL)
        for x, breit, farbe in SCHEIN[:stufe - 1]:
            bild.rechteck(x, 0, breit, 10, farbe)
    if stufe == 0:
        bild.rechteck(3, 0, 13, 15, FRONT)
        bild.rechteck(14, 4, 1, 6, GRIFF)
        return
    bild.rechteck(3, 0, 13, 15, RAHMEN)
    bild.rechteck(4, 1, 11, 13, LICHT)
    bild.rechteck(4, 7, 11, 1, BRETT)
    for s, x in enumerate(STAPEL_X):
        for j, farbe in enumerate(DOSEN[s]):
            if (s, j) not in fehlen:
                dose(bild, x, DOSEN_Y[j], farbe)
    bild.figur(4, 9, BRATEN_BILD, BRATEN_FARBEN)
    if stufe < 3:                                                    # Tür schwenkt: wird schmaler
        breit = 9 if stufe == 1 else 5
        bild.rechteck(3, 0, breit, 15, FRONT)
        bild.rechteck(3 + breit - 2, 4, 1, 6, GRIFF)
    else:                                                            # offen: Innenseite links daneben
        bild.rechteck(0, 0, 3, 15, TUER_INNEN)
        bild.rechteck(0, 3, 2, 3, MILCH)                             # Milch mit blauem Deckel
        bild.rechteck(0, 2, 2, 1, STREIF)
        bild.rechteck(0, 6, 3, 1, BRETT)
        bild.rechteck(1, 9, 2, 3, SAFT)                              # Saft, darüber eine grüne Flasche
        bild.rechteck(1, 8, 2, 1, FLASCHE)
        bild.rechteck(0, 12, 3, 1, BRETT)


def papa(bild, px, rechts, schritt=0, dy=0):
    bild.figur(px, 4 + dy, PAPA + BEINE[schritt], FARBEN, spiegeln=rechts)


def arm(bild, x0, y0, x1, y1, laenge=4):
    """Ärmel von der Schulter Richtung (x1, y1), höchstens `laenge` weit, vorn die Hand."""
    d = max(abs(x1 - x0), abs(y1 - y0), 1)
    n = min(d, laenge)
    for i in range(n + 1):
        x, y = x0 + (x1 - x0) * i / d, y0 + (y1 - y0) * i / d
        bild.setze(x, y, HAUT if i == n else STREIF)


def auf_weg(punkte, t):
    """Punkt bei Anteil t (0–1) auf dem Streckenzug, gleichmäßig schnell."""
    laengen = [max(abs(b[0] - a[0]), abs(b[1] - a[1])) for a, b in zip(punkte, punkte[1:])]
    rest = t * sum(laengen)
    for (ax, ay), (bx, by), n in zip(punkte, punkte[1:], laengen):
        if rest <= n and n:
            return ax + (bx - ax) * rest / n, ay + (by - ay) * rest / n
        rest -= n
    return punkte[-1]


def turm(bild, x, anzahl, neigung=0.0):
    """Dosenturm auf dem Arm (Zeile 11); jede Dose ein Stück weiter geneigt."""
    for k in range(anzahl):
        s, j = HOLEN[k]
        dose(bild, x + round(neigung * k), 9 - 2 * k, DOSEN[s][j])


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        if f < KOMMT:                                                # schleicht von rechts herein
            px = 64 - round((64 - PX_STEHT) * f / (KOMMT - 1))
            kueche(bild, 0, ())
            papa(bild, px, False, (px // 2) % 2)
        elif f < AUF:                                                # greift, zieht auf, staunt
            u = f - KOMMT
            stufe = 0 if u < 4 else min(3, 1 + (u - 4) // 2)
            kueche(bild, stufe, ())
            hopp = -1 if u in (10, 11, 14) else 0
            papa(bild, PX_STEHT, False, 0, hopp)
            if u < 8:                                                # Hand am Griff
                arm(bild, PX_STEHT, 8, PX_STEHT - (2 if u < 6 else 1), 8, min(u + 1, 3))
            else:                                                    # beide Arme hoch
                arm(bild, PX_STEHT, 8 + hopp, PX_STEHT - 1, 6 + hopp, 2)
                arm(bild, PX_STEHT + 4, 8 + hopp, PX_STEHT + 5, 6 + hopp, 2)
        elif f < ZU:                                                 # Dose um Dose auf den Turm
            i, u = divmod(f - AUF, JE_DOSE)
            s, j = HOLEN[i]
            x0, y0 = STAPEL_X[s], DOSEN_Y[j]
            x1, y1 = PX_STEHT + 6, 9 - 2 * i
            # heraus und über den Kopf (Zeile 0), hinüber, dann von oben auf den Turm
            weg = [(x0, y0), (PX_STEHT + 1, 0), (x1, 0), (x1, y1)]
            ueber_kopf = max(PX_STEHT + 1 - x0, y0) / (max(PX_STEHT + 1 - x0, y0) + 5 + y1)
            t = min(1.0, max(0.0, (u - 2) / 12))
            kueche(bild, 3, HOLEN[:i + (1 if t > 0 else 0)])
            papa(bild, PX_STEHT, False)
            arm(bild, PX_STEHT + 4, 11, PX_STEHT + 9, 11, 4)         # hält den Turm
            turm(bild, PX_STEHT + 6, i + (0 if t < 1 else 1))
            x, y = auf_weg(weg, t)
            if t == 0:                                               # greift hinein
                arm(bild, PX_STEHT, 8, x0 + 3, y0 + 1, 2 + u)
            elif t <= ueber_kopf:                                    # hebt die Dose heraus und hoch
                arm(bild, PX_STEHT, 8, min(round(x) + 2, PX_STEHT - 2), round(y) + 1, 4)
            elif t <= ueber_kopf + 0.2:                              # Schwung: Arm bleibt oben
                arm(bild, PX_STEHT, 8, PX_STEHT - 2, 5, 3)
            if 0 < t < 1:
                dose(bild, round(x), round(y), DOSEN[s][j])
        elif f < LOS:                                                # Hüftschwung: Tür zu
            u = f - ZU
            stufe = 3 if u < 3 else (2 if u < 5 else (1 if u < 7 else 0))
            kueche(bild, stufe, HOLEN)
            px = PX_STEHT - (1 if 1 <= u < 4 else 0)
            papa(bild, px, u >= 8)
            arm(bild, px + 4, 11, px + 9, 11, 4)
            turm(bild, px + 6, len(HOLEN))
        else:                                                        # balanciert den Turm hinaus
            u = f - LOS
            kueche(bild, 0, ())
            ruhe = max(0.0, min(1.0, u / 10, (WEG - u) / 14))
            w = 2 * math.pi * u / 34
            px = PX_STEHT + round((64 - PX_STEHT) * u / WEG + 4 * ruhe * math.sin(w))
            papa(bild, px, True, (px // 2) % 2)
            arm(bild, px + 4, 11, px + 9, 11, 4)
            turm(bild, px + 6, len(HOLEN), (0.5 + 0.3 * math.sin(math.pi * u / WEG)) * ruhe * math.cos(w + 0.4))
        liste.append(bild)
    return liste
