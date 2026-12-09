"""Nachtfrost: Am Abend nach dem Tauwetter hängt der große Schneemann schief und zusammengesackt
in seiner Pfütze, der Hut rutscht, von der Möhrennase tropft es, daneben steht ein Teich aus
Schmelzwasser. Die Nacht kommt, der Mond zieht über den Himmel, und der Frost kriecht glitzernd von
beiden Ufern über das Wasser, bis alles Eis ist. Die Pfütze unter dem Schneemann friert fest, er
richtet sich in drei Rucken wieder auf, an der Nase hängt ein Eiszapfen. Am Morgen geht die Sonne
auf, und drei Kinder kommen angeschlittert: das erste bis vor den Schneemann, das zweite dreht eine
Pirouette, das dritte rudert mit den Armen und landet auf dem Hosenboden. Der Schneemann winkt.
Dann schlittern alle drei hintereinander davon, die Sonne sinkt, das Eis taut von der Mitte her
wieder auf, und der Schneemann sackt zusammen wie am Anfang. Kein Text – 255 Bilder.

0–40     Abend: schiefer Schneemann wackelt, drei Tropfen fallen, Wellen auf dem Wasser
12–34    es wird Nacht, 22–106 zieht der Mond von links nach rechts
40–88    der Teich friert von den Ufern zur Mitte; 56/68/80 richtet sich der Schneemann auf
94–112   Morgen, 104–250 zieht die Sonne
108–198  die Kinder schlittern (158–176 Pirouette, 176 Sturz), der Schneemann winkt
198–224  alle drei schlittern nach rechts davon
220–252  das Eis taut, 234/242/250 sackt der Schneemann zusammen

Die Runde schließt ohne Sprung: Bild 254 ist wieder Abend mit Wasser und schiefem Schneemann;
Tropfen (17 Bilder), Wellen (15) und Wackeln sind auf die Runde abgestimmt.

Sparsam gezeichnet: Die Matrix speichert nur 80 KB je Animation, jedes Bild wird einzeln und
spaltenweise komprimiert. Darum einfarbiger Himmel, Schnee und Teich als waagerechte Bänder, drei
Sterne, wenige Glanzlichter; die Bytes gehen an den Schneemann und die Kinder.
"""
from basis import B, GELB, HAUT, NACHTBLAU, ORANGE, PINK, ROT, WEISS, Bild, mischen

NAME = "schneemann_frost"
TITEL = "Nachtfrost am Schneemann"
MODELL = "Fable xhigh"

# ── Farben ─────────────────────────────────────────────────────────
ABEND = (38, 10, 45)                           # Himmel nach dem Tauwetter
ROSA = (60, 18, 50)                            # Morgenrot
TAG = (6, 28, 85)
GLUT = (62, 16, 30)                            # Sonnenuntergang
KANTE_NACHT, KANTE_TAG = (95, 105, 160), (185, 195, 235)      # Oberkante des Schnees
SCHNEE_NACHT, SCHNEE_TAG = (38, 46, 86), (70, 82, 130)        # Schneefläche, gedämpft
WASSER = (0, 22, 78)
WELLE = (25, 70, 150)
EIS = (45, 115, 180)
EIS_HELL = (150, 205, 250)
KOERPER = (225, 232, 255)                      # Schneemann
SCHATTEN = (120, 135, 195)
HUT = (170, 0, 30)
SCHAL = (0, 190, 60)
AST = (70, 36, 8)                              # dunkel, sonst leuchtet es orange
MOND = (240, 230, 170)
STERN = (255, 240, 200)
HOSE = (36, 28, 36)
AUGE = (50, 25, 10)

STERNE = [(20, 1, 0, 34), (39, 7, 9, 51), (60, 4, 20, 34)]         # x, y, Phase, Periode

# ── Teich ──────────────────────────────────────────────────────────
TEICH = {12: (22, 59), 13: (20, 61), 14: (21, 60)}            # Zeile → erste, letzte Spalte
MITTE = 40.5
ZACKEN = {12: 0.0, 13: -3.0, 14: -1.0}                         # die mittlere Zeile friert voraus
GLANZ = [(28, 12), (27, 13), (50, 13), (49, 14)]
FUNKEN = [(24, 13), (36, 12), (49, 14), (58, 13), (31, 14), (46, 12)]
PFUETZE = (1, 18)                              # unter dem Schneemann, Zeile 14

# ── Kinder: Mütze, Jacke, Schal ────────────────────────────────────
KINDER = [(ROT, (0, 100, 255), GELB), (PINK, (0, 190, 70), ORANGE), (GELB, (190, 40, 255), (0, 220, 220))]

# alle Figuren 7 breit, 8 hoch, Blick nach links; g Handschuh, s Schal, b Bein
GLEIT_A = ["..mmm..", "..mmm..", "..ahh..", "..sssss", "gjjjjjg", "..jjj..", ".bb.b..", "bb...b."]
GLEIT_B = ["..mmm..", "..mmm..", "..ahh.g", "..sssj.", ".jjjj..", "g.jjj..", ".bb.b..", "bb...b."]
GLEIT_C = ["..mmm..", "..mmm..", "g.ahh..", ".jsssss", "..jjjj.", "..jjj.g", ".bb.b..", "bb...b."]
GLEITEN = [GLEIT_A, GLEIT_B, GLEIT_A, GLEIT_C]
STEHT = ["..mmm..", "..mmm..", "..aha..", "..sss..", ".jjjjj.", ".gjjjg.", "..b.b..", "..b.b.."]
JUBEL = ["g.mmm.g", ".jmmmj.", "..aha..", "..sss..", "..jjj..", "..jjj..", "..b.b..", "..b.b.."]
DREH_SEITE = ["..mmm..", "..mmm..", "..ahh..", "..ssss.", "gjjjjjg", "..jjj..", "..bb...", "...b..."]
DREH_VORN = ["..mmm..", "..mmm..", "..aha..", "..sss..", "gjjjjjg", "..jjj..", "...b...", "...b..."]
DREH_RUECK = ["..mmm..", "..mmm..", "..mmm..", "..sss..", "gjjjjjg", "..jjj..", "...b...", "...b..."]
STURZ = ["...mmm.", "g..mmmg", ".j.ahhj", "..jsss.", "...jjj.", "..bjjj.", ".bb....", "bb....."]
SITZT_A = [".......", ".......", ".......", "..mmm..", "..mmm..", "g.ahh.g", ".jsssj.", "bbbjjj."]
SITZT_B = [".......", ".......", ".......", "..mmm..", "..mmm..", "..ahh..", "..sssj.", "bbbjjjg"]

KIND_Y = 6                                     # Oberkante der Kinder, Füße auf Zeile 13
START1, START2, START3, ABFAHRT = 108, 130, 160, 198
HALT1, HALT2, HALT3 = 21, 31, 45               # hier bleiben die drei stehen


def stufe(a, b, t, n=4):
    """Mischt in deutlichen Stufen (feine Verläufe sieht man auf der Matrix nicht)."""
    return mischen(a, b, round(max(0.0, min(1.0, t)) * n) / n)


def himmel(f):
    if f < 12:
        return ABEND
    if f < 34:
        return stufe(ABEND, NACHTBLAU, (f - 12) / 22)
    if f < 92:
        return NACHTBLAU
    if f < 101:
        return stufe(NACHTBLAU, ROSA, (f - 92) / 9, 3)
    if f < 112:
        return stufe(ROSA, TAG, (f - 101) / 11, 3)
    if f < 212:
        return TAG
    if f < 236:
        return stufe(TAG, GLUT, (f - 212) / 24)
    return stufe(GLUT, ABEND, (f - 236) / 18)


def licht(f):
    """Helligkeit des Schnees: 0 Nacht, 1 Tag, am Abend dazwischen."""
    if f < 12:
        return 0.5
    if f < 34:
        return 0.5 - 0.5 * (f - 12) / 22
    if f < 94:
        return 0.0
    if f < 112:
        return (f - 94) / 18
    if f < 220:
        return 1.0
    return 1.0 - 0.5 * (f - 220) / 34


def eis_anteil(f):
    if f < 40:
        return 0.0
    if f < 88:
        return (f - 40) / 48
    if f < 220:
        return 1.0
    if f < 252:
        return 1.0 - (f - 220) / 32
    return 0.0


def ist_eis(x, y, anteil):
    if anteil <= 0:
        return False
    return abs(x - MITTE) >= 23 * (1 - anteil) + ZACKEN[y]


def gestirn(bild, f):
    if 22 <= f < 106:                                                # Mondsichel
        t = (f - 22) / 84
        x, y = round(28 + 28 * t), round(2 + 9 * (2 * t - 1) ** 2)
        bild.figur(x - 1, y - 2, [".mm.", "mm..", "mm..", "mm..", ".mm."], {"m": MOND})
    if 104 <= f < 250:                                               # Sonne, abends rot
        t = (f - 104) / 146
        x, y = round(22 + 36 * t), round(1 + 10 * (2 * t - 1) ** 4)       # flacher Bogen über den Köpfen
        farbe = (255, 190, 40) if f < 208 else stufe((255, 190, 40), (230, 50, 0), (f - 208) / 30, 3)
        bild.figur(x - 2, y - 1, [".ss.", "ssss", "ssss", ".ss."], {"s": farbe})


def boden(bild, f):
    hell = round(licht(f) * 4) / 4
    kante, schnee = mischen(KANTE_NACHT, KANTE_TAG, hell), mischen(SCHNEE_NACHT, SCHNEE_TAG, hell)
    bild.rechteck(0, 11, B, 1, kante)
    bild.rechteck(0, 12, B, 4, schnee)
    anteil = eis_anteil(f)
    friert = 40 <= f < 88
    for y, (x0, x1) in TEICH.items():
        for x in range(x0, x1 + 1):
            if not ist_eis(x, y, anteil):
                bild.setze(x, y, WASSER)
            elif not ist_eis(x + (1 if x < MITTE else -1), y, anteil):   # Rand des Eises
                bild.setze(x, y, WEISS if friert and (f + y) % 2 == 0 else EIS_HELL)
            else:
                bild.setze(x, y, EIS)
    for k, (x, y) in enumerate([(28, 12), (47, 14)]):    # Wellen auf dem Wasser
        x += (f // 5 + k) % 3 * (1 if k % 2 else -1)
        for dx in range(3):
            if bild.hole(x + dx, y) == WASSER:
                bild.setze(x + dx, y, WELLE)
    for x, y in GLANZ:                                               # fester Glanz auf dem Eis
        if bild.hole(x, y) == EIS:
            bild.setze(x, y, EIS_HELL)
    if 56 <= f < 108:                                                # Frost funkelt in der Nacht
        for k, (x, y) in enumerate(FUNKEN):
            if (f + k * 5) % 30 < 2 and bild.hole(x, y) == EIS:
                bild.setze(x, y, WEISS)
    pfuetze_eis = 50 <= f < 234                                      # Pfütze unter dem Schneemann
    bild.rechteck(PFUETZE[0], 14, PFUETZE[1] - PFUETZE[0] + 1, 1, EIS if pfuetze_eis else WASSER)
    if 50 <= f < 54:
        bild.setze(PFUETZE[0] + (f - 50) * 5, 14, WEISS)


# ── Schneemann ─────────────────────────────────────────────────────
def schieflage(f):
    """0 aufrecht … 3 zusammengesackt."""
    if f < 56 or f >= 250:
        return 3
    if f < 68 or f >= 242:
        return 2
    if f < 80 or f >= 234:
        return 1
    return 0


def kopf_dx(f):
    lage = schieflage(f)
    if lage == 3 and f < 56 and f % 16 >= 8:                         # wackelt, solange es taut
        return 2
    return lage


def nasenspitze(f):
    lage, kdx = schieflage(f), kopf_dx(f)
    sink = (0, 1, 1, 2)[lage]
    return 13 + kdx, 6 + sink + (1 if lage == 3 else 0)


def ball(bild, zeilen):
    for y, x0, x1 in zeilen:
        for x in range(x0, x1 + 1):
            bild.setze(x, y, KOERPER)


def schneemann(bild, f):
    lage, kdx = schieflage(f), kopf_dx(f)
    sink = (0, 1, 1, 2)[lage]
    bdx = (0, 0, 1, 1)[lage]
    sdx = (kdx + bdx + 1) // 2
    # untere Kugel: beim Tauen flacher und breiter
    if lage == 0:
        unten = [(10, 5, 13), (11, 4, 14), (12, 4, 14), (13, 5, 13)]
    elif lage < 3:
        unten = [(11, 5, 13), (12, 4, 14), (13, 3, 15)]
    else:
        unten = [(12, 4, 14), (13, 3, 15)]
    ball(bild, unten)
    bild.rechteck(unten[-1][1], 13, unten[-1][2] - unten[-1][1] + 1, 1, SCHATTEN)   # Schatten unten
    ball(bild, [(8 + sink, 6 + bdx, 12 + bdx), (9 + sink, 6 + bdx, 12 + bdx)])
    ball(bild, [(y + sink, 7 + kdx, 11 + kdx) for y in (4, 5, 6)])
    bild.setze(10 + bdx, 9 + sink, (0, 0, 0))                        # Knöpfe
    bild.setze(10, unten[1][0], (0, 0, 0))
    bild.setze(9 + kdx, 5 + sink, (0, 0, 0))                         # Augen
    bild.setze(11 + kdx, 5 + sink, (0, 0, 0))
    bild.rechteck(7 + sdx, 7 + sink, 5, 1, SCHAL)                    # Schal mit Zipfel hinten
    bild.setze(7 + sdx, 8 + sink, SCHAL)
    bild.setze(7 + sdx, 9 + sink, SCHAL)
    # Hut: rutscht beim Tauen nach vorn
    hdx = kdx + (1 if lage == 3 else 0)
    cdx = kdx + (0, 0, 1, 2)[lage]
    bild.rechteck(7 + hdx, 3 + sink, 5, 1, HUT)
    bild.rechteck(8 + cdx, 1 + sink, 3, 1, HUT)
    bild.rechteck(8 + cdx, 2 + sink, 3, 1, GELB)
    # Möhre, hängt beim Tauen; nachts Eiszapfen daran
    nx, ny = nasenspitze(f)
    bild.setze(nx - 1, 6 + sink, ORANGE)
    bild.setze(nx, ny, ORANGE)
    if 50 <= f < 236:
        bild.setze(nx, ny + 1, EIS_HELL)
    # Äste
    y = 8 + sink
    if lage >= 2:                                                    # hängen herunter
        arme = [(5 + bdx, y + 1), (4 + bdx, y + 2), (13 + bdx, y + 1), (14 + bdx, y + 2)]
    else:
        links = [(5, y), (4, y - 1), (3, y - 2)]
        rechts = [(13, y), (14, y - 1), (15, y - 2)]
        if 116 <= f < 218:                                           # winkt den Kindern, Arme im Wechsel
            if (f // 8) % 2:
                links = [(5, y), (4, y), (3, y)]
            else:
                rechts = [(13, y), (14, y), (15, y)]
        arme = links + rechts
    for x, y in arme:
        bild.setze(x, y, AST)
    for start in (56, 68, 80):                                       # Eis knirscht beim Aufrichten
        if start <= f < start + 4:
            k = (f - start) % 2
            for x, y in [(2 + k, 9 - k), (16 - k, 3 + k * 2), (17, 10 + k)]:
                bild.setze(x, y, WEISS)


def tropfen(bild, f):
    """Alle 17 Bilder fällt ein Tropfen von der Nase in die Pfütze (nur solange es taut)."""
    p = f % 17
    if f >= 51 or p >= 7:
        return
    x, y0 = nasenspitze(f - p)
    if p < 2:                                                        # hängt an der Nase
        nx, ny = nasenspitze(f)
        bild.setze(nx, ny + 1, EIS_HELL)
    elif p < 5:                                                      # fällt
        bild.setze(x, y0 + p, EIS_HELL)
    else:                                                            # platscht in die Pfütze
        bild.setze(x - 1, 14, WELLE)
        bild.setze(x + 1, 14, WELLE)


# ── Kinder ─────────────────────────────────────────────────────────
def abfahrt(f, x0):
    t = f - ABFAHRT
    return x0 + round(t * t / 8 if t < 8 else 8 + (t - 8) * 2)


def kind1(f):
    if f < START1:
        return None
    if f < 138:
        t = (f - START1) / 30
        return round(HALT1 + 43 * (1 - t) ** 2), 0, GLEITEN[(f // 3) % 4], False
    if f < 152:                                                      # angekommen: hüpft
        return (HALT1, -1, JUBEL, False) if (f - 138) // 4 % 2 == 0 else (HALT1, 0, STEHT, False)
    if 158 <= f < 176:                                               # klatscht zur Pirouette
        return HALT1, 0, JUBEL if (f // 6) % 2 else STEHT, False
    if 180 <= f < 194:                                               # lacht über den Sturz
        return (HALT1, -1, JUBEL, False) if f // 4 % 2 else (HALT1, 0, STEHT, False)
    if f < ABFAHRT:
        return HALT1, 0, STEHT, False
    return abfahrt(f, HALT1), 0, GLEITEN[(f // 3) % 4], True


def kind2(f):
    if f < START2:
        return None
    if f < 158:
        t = (f - START2) / 28
        return round(HALT2 + 33 * (1 - t) ** 2), 0, GLEITEN[(f // 3 + 1) % 4], False
    if f < 176:                                                      # Pirouette, anderthalb Drehungen
        k = (f - 158) // 3 % 4
        return HALT2, 0, (DREH_SEITE, DREH_VORN, DREH_SEITE, DREH_RUECK)[k], k == 2
    if 182 <= f < 194:
        return (HALT2, -1, JUBEL, False) if f // 4 % 2 == 0 else (HALT2, 0, STEHT, False)
    if f < ABFAHRT:
        return HALT2, 0, STEHT, False
    return abfahrt(f, HALT2), 0, GLEITEN[(f // 3 + 1) % 4], True


def kind3(f):
    if f < START3:
        return None
    t = f - START3
    if t < 8:
        return round(64 - 1.25 * t), 0, GLEITEN[(f // 3 + 2) % 4], False
    if t < 16:                                                       # rudert mit den Armen
        return round(54 - 0.75 * (t - 8)), 0, (GLEIT_B, GLEIT_C)[(f // 2) % 2], False
    if t < 19:
        return 48 - (t - 16), 0, STURZ, False
    if t < 29:                                                       # sitzt und rutscht aus
        return (46, 45, 45, 44, 44, 44, 44, 44, 44, 44)[t - 19], 0, SITZT_A, False
    if t < 34:
        return 44, 0, SITZT_B, False
    if f < ABFAHRT:
        return HALT3, 0, STEHT, False
    return abfahrt(f, HALT3), 0, GLEITEN[(f // 3 + 2) % 4], True


def kinder(bild, f):
    for (muetze, jacke, schal), kind in zip(KINDER, (kind1, kind2, kind3)):
        pose = kind(f)
        if pose is None or pose[0] >= B:
            continue
        x, dy, zeilen, spiegeln = pose
        farben = {"m": muetze, "h": HAUT, "a": AUGE, "j": jacke, "s": schal, "g": schal, "b": HOSE}
        bild.figur(x, KIND_Y + dy, zeilen, farben, spiegeln)
        if zeilen is SITZT_A and (f - START3) < 22:                  # Eis stäubt beim Aufprall
            bild.setze(x - 1, 12, WEISS)
            bild.setze(x + 7, 12, WEISS)


def bilder():
    liste = []
    for f in range(255):
        grund = himmel(f)
        bild = Bild(grund)
        if 34 <= f < 98:                                             # drei Sterne, funkeln langsam
            for x, y, phase, periode in STERNE:
                hell = (f + phase) % periode < periode * 0.6
                bild.setze(x, y, STERN if hell else mischen(NACHTBLAU, STERN, 0.5))
        gestirn(bild, f)
        boden(bild, f)
        schneemann(bild, f)
        tropfen(bild, f)
        kinder(bild, f)
        liste.append(bild)
    return liste
