"""Papierberg: Heiligabend zu Hause, nach der Bescherung. Links steht der Christbaum, davor kniet
ein Kind, reißt Päckchen um Päckchen auf und wirft das zerknüllte Geschenkpapier in hohem Bogen
zu Papa, der im Sessel sitzt. Knäuel um Knäuel wächst der bunte Berg: erst um den Sessel, dann
auf dem Schoß (Papa reißt die Arme hoch), dann bis zum Kinn, über die Nase, über die Haare – Papa
ist weg. Zwei Hände tauchen oben aus dem Berg auf und winken. Dann wackelt der Berg und platzt,
das Papier fliegt nach allen Seiten davon, Papa jubelt mit hochgereckten Armen, das Kind hüpft.
Zum Schluss sitzt er wieder ruhig da, und das Kind hat das nächste Päckchen vor sich. Die Runde
geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (09.12.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbige Wand und einfarbiger Boden, nur ein Kind
(ein zweites kostete 13 KB), Papa, Sessel und Baum spiegelgleich (die rechte Hälfte wiederholt
die Spalten der linken, auch die Lichter am Baum sitzen paarweise), der Berg aus Papierstücken,
deren Kanten alle auf einem Dreierraster liegen (so gleichen sich im Berg je drei Nachbarspalten),
runde Ecken nur in den oberen beiden Lagen und nur dort, wo ein Stück frei liegt.
"""
import math

from basis import BLAU, GELB, HAUT, HELLBLAU, HELLBRAUN, LILA, ORANGE, PINK, ROT, TUERKIS, WEISS, Bild, dimmen

NAME = "papierberg"
TITEL = "Papa im Papierberg"
MODELL = "Fable xhigh"

WAND = (14, 6, 34)
BODEN = HELLBRAUN                              # Dielen, Zeilen 14 und 15
TANNE = (0, 105, 35)
SESSEL = (0, 62, 48)                           # gedämpft, große Fläche
HAAR = (125, 125, 140)
PULLI = (215, 0, 25)
HOSE = (40, 50, 120)
AUGE = (40, 20, 10)
MUND = (150, 0, 20)
GRUEN = (0, 190, 0)
STRUMPF = (140, 150, 190)

# ── Ablauf ─────────────────────────────────────────────────────────
FLUG = 12                                      # Bilder, die ein Knäuel fliegt
ERSTES, ABSTAND = 20, 11                       # Landung des ersten Knäuels, danach alle elf Bilder eins
HEBEN = 4                                      # so lange hält das Kind das Knäuel hoch, bevor es wirft
HAENDE_AUF, HAENDE_ZU = 172, 198               # Papas Hände schauen oben aus dem Berg und winken
WACKELN, PLATZT = 198, 206                     # der Berg wackelt, dann fliegt alles davon
JUBEL_ENDE, RUHE = 238, 242                    # bis hier jubeln beide, ab RUHE sitzt Papa wieder still

# ── Christbaum (Mitte Spalte 4): halbe Breite je Zeile 2 bis 12, darüber der Stern ──
BAUM_X = 4
BAUM_HALB = {2: 1, 3: 2, 4: 1, 5: 2, 6: 3, 7: 2, 8: 3, 9: 4, 10: 3, 11: 4, 12: 4}
LICHTER = [(2, 6, GELB, 1), (1, 9, HELLBLAU, 0), (3, 11, ROT, 1)]
#          Abstand von der Mitte (links wie rechts), Zeile, Farbe, Gruppe

# ── Papa (frontal, spiegelgleich), 11 Spalten ab PX - 3; g Haar, s Haut, a Auge, m Mund, p Pulli, b Hose ──
PX = 44                                        # linke Spalte des Kopfs (fünf breit)
SITZT = (3, ["....ggg....", "...ggggg...", "...sasas...", "...sssss...", "...ssmss...", "..ppppppp..",
             "..ppppppp..", "..ppppppp..", "..sppppps..", "...bb.bb...", "...bb.bb..."])
HOCH = (3, ["ss..ggg..ss", "ss.ggggg.ss", ".p.sasas.p.", ".p.sssss.p.", ".p.ssmss.p.", ".ppppppppp.",
            "...ppppp...", "...ppppp...", "...ppppp...", "...bb.bb...", "...bb.bb..."])
JUBEL = (1, ["ss.......ss", "ss.......ss", ".p..ggg..p.", ".p.ggggg.p.", ".p.sasas.p.", ".p.sssss.p.",
             ".p.smmms.p.", ".ppppppppp.", "...ppppp...", "...ppppp...", "...ppppp...", "...bb.bb...",
             "...bb.bb..."])
PAPA_FARBEN = {"g": HAAR, "s": HAUT, "a": AUGE, "m": MUND, "p": PULLI, "b": HOSE}

# ── Kind (Blick nach rechts), Zeilen 6 bis 13, Körper in den Spalten 1 bis 3 ──
KX = 13
K_REISST = [["......", ".hhh..", ".hsa..", ".hss..", ".jjj..", ".jjjs.", ".jjj..", ".bbb.."],
            ["......", ".hhh..", ".hsa..", ".hss..", ".jjjs.", ".jjj..", ".jjj..", ".bbb.."]]
K_WIRFT = ["....s.", ".hhhj.", ".hsa..", ".hss..", ".jjj..", ".jjj..", ".jjj..", ".bbb.."]
K_JUBEL = ["s...s.", "jhhhj.", ".hsa..", ".hss..", ".jjj..", ".jjj..", ".jjj..", ".bbb.."]
KIND_FARBEN = {"h": GELB, "s": HAUT, "a": AUGE, "j": PINK, "b": STRUMPF}

# ── Berg: Papierstücke in der Reihenfolge, in der sie landen (Spalte, oberste Zeile, Breite, Höhe, Farbe);
#    vier Lagen, jede sechs Spalten schmaler, die Stücke drei, sechs oder neun breit ──
BERG = [(32, 11, 6, 3, LILA), (50, 11, 6, 3, BLAU), (38, 11, 3, 3, ROT), (56, 11, 6, 3, ORANGE),
        (41, 11, 9, 3, GELB),
        (35, 8, 3, 3, GRUEN), (53, 8, 6, 3, TUERKIS), (38, 8, 9, 3, BLAU), (47, 8, 6, 3, PINK),
        (38, 5, 3, 3, ORANGE), (50, 5, 6, 3, ROT), (41, 5, 9, 3, GRUEN),
        (41, 3, 9, 2, LILA), (50, 3, 3, 2, GELB)]
RUND_BIS = 8                                   # runde Ecken nur in den oberen beiden Lagen (jede kostet ~6 Bytes je Bild)
LANDUNG = [ERSTES + k * ABSTAND for k in range(len(BERG))]
SCHOSS = LANDUNG[7]                            # das erste Stück auf dem Schoß: Papa reißt die Arme hoch


def baum(bild, f):
    bild.setze(BAUM_X, 0, GELB)
    bild.rechteck(BAUM_X - 1, 1, 3, 1, GELB)
    for y, halb in BAUM_HALB.items():
        bild.rechteck(BAUM_X - halb, y, 2 * halb + 1, 1, TANNE)
    bild.setze(BAUM_X, 13, HELLBRAUN)
    for dx, y, farbe, gruppe in LICHTER:       # zwei Gruppen wechseln sich ab, 17 Bilder je Runde (255 = 15 × 17)
        farbe = farbe if (f + gruppe * 8) % 17 < 9 else dimmen(farbe, 0.4)
        bild.setze(BAUM_X - dx, y, farbe)
        bild.setze(BAUM_X + dx, y, farbe)


def sessel(bild):
    bild.rechteck(PX - 1, 5, 7, 9, SESSEL)     # Lehne, oben mit runden Ecken
    bild.rechteck(PX - 2, 6, 9, 8, SESSEL)
    bild.rechteck(PX - 4, 8, 13, 6, SESSEL)    # Armlehnen


def papa(bild, f):
    if f < SCHOSS or f >= RUHE:
        y0, zeilen = SITZT
    elif PLATZT <= f < JUBEL_ENDE and (f - PLATZT) // 4 % 2 == 0:
        y0, zeilen = JUBEL
    else:
        y0, zeilen = HOCH
    bild.figur(PX - 3, y0, zeilen, PAPA_FARBEN)


def haende(bild, f):
    """Papas Hände über dem Berg: tauchen auf, winken, tauchen wieder ab (nur Zeilen 0 bis 2)."""
    tief = max(0, 3 - (f - HAENDE_AUF) // 2, 3 - (HAENDE_ZU - 1 - f) // 2)
    w = (0, -1, 0, 1)[(f - HAENDE_AUF) // 3 % 4] if tief == 0 else 0
    for hand, arm in ((PX - 3, PX - 2), (PX + 6, PX + 6)):
        bild.rechteck(hand + w, tief, 2, min(2, 3 - tief), HAUT)
        if tief == 0:
            bild.setze(arm + w, 2, PULLI)


def knaeuel(bild, x, y, farbe):
    """Fliegendes Knäuel, drei breit und zwei hoch; (x, y) ist die Mitte."""
    bild.rechteck(round(x) - 1, round(y), 3, 2, farbe)


def berg(bild, anzahl, dx=0):
    """Die ersten `anzahl` Stücke des Bergs; obere Ecken rund, wo ein Stück frei liegt."""
    belegt = {(x + i, y + j) for x, y, b, h, _ in BERG[:anzahl] for i in range(b) for j in range(h)}
    for x, y, b, h, farbe in BERG[:anzahl]:
        for i in range(b):
            for j in range(h):
                seite = -1 if i == 0 else 1 if i == b - 1 else 0
                if (j == 0 and seite and y < RUND_BIS and (x + i + seite, y) not in belegt
                        and (x + i, y - 1) not in belegt):
                    continue
                bild.setze(x + i + dx, y + j, farbe)


def naechster_wurf(f):
    """Nummer und Abwurf-Bild des nächsten Wurfs (über das Ende der Runde hinaus)."""
    for runde in (0, 255):
        for k in range(len(BERG)):
            ab = LANDUNG[k] - FLUG + runde
            if ab + 3 > f:
                return k, ab


def kind(bild, f):
    k, ab = naechster_wurf(f)
    farbe = BERG[k][4]
    if PLATZT <= f < JUBEL_ENDE:               # jubeln und hüpfen
        bild.figur(KX - 1, 6 - (f - PLATZT) // 3 % 2, K_JUBEL, KIND_FARBEN)
    elif f >= ab - HEBEN:                      # Knäuel hochhalten und werfen
        bild.figur(KX - 1, 6, K_WIRFT, KIND_FARBEN)
        if f < ab:
            knaeuel(bild, KX + 3, 4, farbe)
        return
    else:                                      # Päckchen aufreißen (kurz vor dem Wurf), sonst zusehen
        bild.figur(KX - 1, 6, K_REISST[f // 2 % 2 if ab - HEBEN - f <= 8 else 0], KIND_FARBEN)
    bild.rechteck(KX + 4, 11, 3, 3, farbe)     # Päckchen mit Schleife
    bild.rechteck(KX + 5, 11, 1, 3, WEISS)
    bild.rechteck(KX + 4, 12, 3, 1, WEISS)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        bild.rechteck(0, 14, 64, 2, BODEN)
        baum(bild, f)
        if not LANDUNG[-1] <= f < PLATZT:      # unter dem fertigen Berg ist nichts zu sehen
            sessel(bild)
            papa(bild, f)
        if f < PLATZT:                         # der Berg wächst mit jeder Landung
            wackel = (-1, 0, 1, 0)[(f - WACKELN) // 2 % 4] if f >= WACKELN else 0
            berg(bild, sum(1 for landung in LANDUNG if landung <= f), wackel)
            if HAENDE_AUF <= f < HAENDE_ZU:
                haende(bild, f)
        kind(bild, f)
        for k, (x, y, b, h, farbe) in enumerate(BERG):
            t = (f - (LANDUNG[k] - FLUG)) / FLUG
            mitte = x + b / 2 - 0.5
            if 0 <= t < 1:                     # im Bogen vom Kind zum Berg
                knaeuel(bild, KX + 3 + (mitte - KX - 3) * t, max(0, 4 + (y - 6) * t - 14 * t * (1 - t)), farbe)
            elif f >= PLATZT:                  # nach dem Platzen strahlenförmig davon
                dx, dy = mitte - 46.5, y + h / 2 - 15.0
                weg = 3.0 * (f - PLATZT + 0.5) / math.hypot(dx, dy)
                if -2 < mitte + dx * weg < 66 and y + dy * weg > -2:
                    knaeuel(bild, mitte + dx * weg, y + dy * weg, farbe)
        liste.append(bild)
    return liste
