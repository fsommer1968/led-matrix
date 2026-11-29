"""Glatteis: Abends auf dem Gehweg im verschneiten Dorf. Ein Passant (rote Mütze, gelber Schal)
kommt von links und tritt auf eine blanke Eisfläche unter der Dachrinne: Er rudert mit den Armen,
fängt sich kurz, rutscht rückwärts, schießt vorwärts, die Beine fliegen hoch, die Mütze segelt
davon – und er liegt platt auf dem Rücken, Sternchen kreisen über seinem Kopf. Inzwischen geht im
Haus rechts die Tür auf, der Streumann (orange Jacke, Eimer) schlurft gemächlich heran und streut
mit vier großen Würfen Splitt über das Eis – und über den Liegenden. Der setzt sich auf, steht auf,
holt seine Mütze und humpelt davon; der Streumann wischt sich zufrieden die Stirn und geht heim.
Dann tropft es dreimal vom Eiszapfen, das Wasser läuft über den Splitt und gefriert: Das Eis
liegt wieder blank da wie am Anfang. Kein Text – 255 Bilder.

0–34     der Passant kommt von links
34–96    er schlittert über das Eis (56–64 fängt er sich kurz, 64–76 rutscht er zurück)
96–108   er kippt hintenüber, die Beine fliegen hoch, die Mütze segelt davon
80–124   die Tür geht auf, der Streumann schlurft mit dem Eimer heran
132–168  vier Würfe Splitt; 104–150 Sternchen über dem Liegenden
166–238  der Passant sitzt auf, steht auf, holt die Mütze und humpelt nach links davon
168–212  der Streumann wischt sich die Stirn und geht zurück ins Haus
212–254  drei Tropfen vom Eiszapfen, das Wasser überzieht den Splitt mit neuem Eis

Die Runde schließt ohne Sprung: Am Ende ist der Gehweg leer, die Tür zu, das Eis blank, und
der Passant kommt in Bild 0 wieder von links herein; Sterne und Glitzern im Takt von 17, 51 und
85 Bildern (Teiler von 255).

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Himmel, Dächer, Hauswände und Gehweg als waagerechte
Bänder, zwei Häuser mit je zwei gleichen Fenstern, das Eis als zweizeiliges Band, Figuren drei
Spalten breit, drei Sterne, kein Schneefall; Holz sehr dunkel (Braun leuchtet sonst orange).
"""
import math
import random

from basis import B, BLAU, GELB, HAUT, NACHTBLAU, ROT, WEISS, Bild, dimmen

NAME = "glatteis"
TITEL = "Glatteis im Dorf"
MODELL = "Opus 5.5 hoch"

RUNDE = 255
FUSS = 13                                      # unterste Zeile der stehenden Figuren

# ── Farben ─────────────────────────────────────────────────────────
KANTE = (215, 225, 250)                        # Schnee auf den Dächern
DACH_SCHNEE = (120, 130, 175)
HOLZ = (49, 19, 0)                             # linkes Haus: dunkles Holz (wie HELLBRAUN)
PUTZ = (45, 48, 75)                            # rechtes Haus: gedämpfter Putz
RINNE = (90, 90, 105)
ZAPFEN = (150, 210, 255)
FENSTER = (230, 165, 30)
TUER = (0, 70, 25)
TUER_AUF = (200, 120, 30)
WEG = (150, 155, 190)                          # festgetretener Schnee
WEG_UNTEN = (75, 85, 130)
EIS = (40, 160, 255)                           # blanke Oberfläche
EIS_UNTEN = (0, 70, 170)
GLANZ = WEISS
SPLITT = (165, 150, 135)
TROPFEN = (120, 220, 255)
STERN = (255, 240, 200)
STERNE = [(5, 1, 0, 51), (16, 0, 20, 85), (47, 0, 37, 51)]          # x, y, Phase, Periode (teilen 255)
EIS_VON, EIS_BIS = 20, 42                      # Eisfläche (Spalten)
ZAPFEN_X = 31                                  # der tropfende Eiszapfen
LINKS_BIS = 23                                 # linkes Haus bis hier, danach das rechte
TUER_X = 54

# Passant: Mütze, Haar, Haut, Auge, Schal, Mantel, Hose
PASSANT = {"m": ROT, "w": (170, 170, 185), "h": HAUT, "a": (50, 25, 10), "s": GELB, "j": BLAU,
           "b": (80, 80, 95), "g": HAUT}
# Streumann: Kappe, Haut, Auge, Jacke, Streifen, Hose, Eimer
STREUER = {"k": (0, 120, 45), "h": HAUT, "a": (50, 25, 10), "o": (255, 90, 0), "r": (255, 230, 120),
           "d": (40, 45, 80), "e": (130, 130, 150), "g": HAUT, "s": SPLITT}


# ── Figuren als Punktlisten (Spalte 0–2 = Körper, Blick nach rechts) ──
def oberkoerper(mit_muetze=True, schicht=0):
    """Kopf und Mantel (Zeilen 0–5); schicht verschiebt den Oberkörper (Lehnen)."""
    p = []
    kopf = "mmm" if mit_muetze else "www"
    for dy, zeile in enumerate([kopf, "hha", "sss", "jjj", "jjj", "jjj"]):
        s = schicht if dy < 4 else (schicht + 1) // 2 * (dy < 5)
        for dx, c in enumerate(zeile):
            p.append((dx + s, dy, c))
    return p


BEINE = {
    "steh": [(0, 6), (2, 6), (0, 7), (2, 7)],
    "schritt_a": [(0, 6), (1, 6), (2, 6), (0, 7), (2, 7)],
    "schritt_b": [(0, 6), (1, 6), (2, 6), (1, 7), (2, 7)],
    "gratsche": [(0, 6), (2, 6), (-1, 7), (3, 7)],
    "vorkick": [(0, 6), (1, 6), (2, 6), (0, 7), (3, 5), (3, 6)],       # vorderes Bein schnellt vor
    "rueckkick": [(0, 6), (1, 6), (2, 6), (2, 7), (-1, 5), (-1, 6)],    # hinteres Bein rutscht weg
}

# Arme: Schulter neben der Mantelzeile 3; (innen, Hand) relativ zur Schulterspalte, nach außen positiv
ARME = {
    "senk": ((0, -1), (0, -2)), "hoch": ((0, -1), (1, -2)), "waag": ((0, 0), (1, 0)),
    "tief": ((0, 1), (1, 2)), "keine": (),
}


def passant_punkte(beine, arm_l="keine", arm_r="keine", schicht=0, mit_muetze=True):
    p = oberkoerper(mit_muetze, schicht)
    p += [(dx, dy, "b") for dx, dy in BEINE[beine]]
    for arm, seite in ((arm_l, -1), (arm_r, 1)):
        if arm == "keine":
            continue
        schulter = (-1 if seite < 0 else 3) + schicht
        for k, (ox, oy) in enumerate(ARME[arm]):
            p.append((schulter + seite * ox, 3 + oy, "g" if k else "j"))
    return p


def zeichne(bild, x, oben, punkte, farben, rechts=True):
    """Punktliste zeichnen; nach links gespiegelt um die mittlere Körperspalte."""
    for dx, dy, c in punkte:
        bild.setze(x + (dx if rechts else 2 - dx), oben + dy, farben[c])


def gekippt(bild, x, winkel, farben):
    """Der stehende Passant kippt um den Fußpunkt nach hinten (Kopf nach links)."""
    a = math.radians(winkel)
    gesetzt = set()
    for dx, dy, c in passant_punkte("steh", "senk", "senk", mit_muetze=False):
        for su in (-0.25, 0.25):
            for sv in (-0.25, 0.25):
                u, v = dx - 1 + su, 7 - dy + sv
                px = x + 1 + u * math.cos(a) - v * math.sin(a)
                py = FUSS - (u * math.sin(a) + v * math.cos(a))
                pos = (round(px), round(min(py, FUSS)))
                if pos not in gesetzt:
                    gesetzt.add(pos)
                    bild.setze(*pos, farben[c])


LIEGT_X = 27                                   # Kopf des Liegenden (Haar), Füße bei 34
LIEGT = ["whsjjjbb", "ahsjjjbb", "whsjjjbb"]   # Zeilen 11–13, Haar links, Gesicht blickt nach oben
LIEGT_HOCH = ["whsjjjb.....", "ahsjjjbb.b..", "whsjjjbb.b.."]                      # Beine in der Luft …
BEINE_HOCH = [(34, 10), (35, 9), (36, 8), (35, 10), (36, 9)]
SITZT = ["www...", "hha...", "sss...", "jjj...", "jjjbbb"]                         # Zeilen 9–13


def raster(bild, x0, y0, zeilen, farben):
    for dy, zeile in enumerate(zeilen):
        for dx, c in enumerate(zeile):
            if c != ".":
                bild.setze(x0 + dx, y0 + dy, farben[c])


# ── Ablauf des Passanten ───────────────────────────────────────────
RUTSCH_X = [(34, 18), (44, 22), (56, 25), (64, 25), (70, 24), (76, 22), (88, 31), (96, 33)]
MUETZE_FLUG = [(33, 5), (32, 3), (31, 2), (29, 2), (28, 3), (27, 5), (26, 8), (25, 11), (24, 13)]
MUETZE_AB, MUETZE_X = 96, 24                   # ab da fliegt sie, dann liegt sie auf dem Eis
AUFSTEHEN, MUETZE_HOLT, MUETZE_AUF, GEHT, WEG_BIS = 182, 186, 196, 198, 240


def zwischen(tabelle, f):
    for (f0, x0), (f1, x1) in zip(tabelle, tabelle[1:]):
        if f0 <= f <= f1:
            return x0 + (x1 - x0) * (f - f0) / (f1 - f0)
    return tabelle[-1][1]


WILD = [("hoch", "tief", -1), ("waag", "waag", 0), ("tief", "hoch", 1), ("waag", "senk", 0)]


def passant(bild, f):
    oben = FUSS - 7
    if f < 34:                                                       # kommt von links
        x = round(-4 + 22 * f / 34)
        zeichne(bild, x, oben, passant_punkte("schritt_a" if (f // 4) % 2 else "schritt_b"), PASSANT)
    elif f < 96:                                                     # schlittert
        x = round(zwischen(RUTSCH_X, f))
        if f < 44:
            p = passant_punkte("gratsche", "waag", "waag")
        elif f < 56:
            al, ar, s = WILD[(f // 3) % 4]
            p = passant_punkte("gratsche" if (f // 6) % 2 else "vorkick", al, ar, s)
        elif f < 64:                                                 # fängt sich kurz
            p = passant_punkte("steh", "waag", "waag")
        elif f < 68:                                                 # ein vorsichtiger Schritt …
            p = passant_punkte("schritt_a", "tief", "tief")
        elif f < 76:                                                 # … und rutscht zurück
            p = passant_punkte("rueckkick", "senk", "senk", 1)
        elif f < 88:                                                 # schießt vorwärts, rudert wild
            al, ar, s = WILD[(f // 2) % 4]
            p = passant_punkte("vorkick" if (f // 4) % 2 else "rueckkick", al, ar, s)
        else:
            p = passant_punkte("vorkick", "senk", "senk", -1)
        zeichne(bild, x, oben, p, PASSANT)
    elif f < 100:                                                    # kippt hintenüber
        gekippt(bild, 33, (25, 45, 65, 80)[f - 96], PASSANT)
    elif f < 108:                                                    # liegt, Beine in der Luft
        raster(bild, LIEGT_X, 11, LIEGT_HOCH if f < 104 else LIEGT, PASSANT)
        if f < 104:
            for px, py in BEINE_HOCH:
                bild.setze(px, py, PASSANT["b"])
        if f < 103:                                                  # Eis stäubt
            for k, (sx, sy) in enumerate([(26, 12), (37, 12), (24, 11), (39, 11)]):
                if k < 2 or f > 100:
                    bild.setze(sx, sy, WEISS)
    elif f < 166:                                                    # liegt platt
        raster(bild, LIEGT_X, 11, LIEGT, PASSANT)
    elif f < AUFSTEHEN:                                              # sitzt auf, schüttelt den Kopf
        raster(bild, 29, 9, SITZT, PASSANT)
        if 172 <= f < 178:
            bild.setze(29 + (f // 2) % 2 * 2, 10, PASSANT["a"])
    elif f < MUETZE_HOLT:                                            # steht auf
        zeichne(bild, 30, oben, passant_punkte("steh", "tief", "tief", mit_muetze=False), PASSANT)
    elif f < MUETZE_HOLT + 6:                                        # geht zur Mütze (nach links)
        x = round(30 - (f - MUETZE_HOLT) * 4 / 6)
        beine = "schritt_a" if (f // 3) % 2 else "schritt_b"
        zeichne(bild, x, oben, passant_punkte(beine, mit_muetze=False), PASSANT, rechts=False)
    elif f < MUETZE_AUF:                                             # bückt sich
        gebueckt = [q for q in oberkoerper(False) if q[1] < 5] + [(3, 4, "j"), (4, 5, "g"),
                                                               (0, 5, "b"), (2, 5, "b")]
        zeichne(bild, 26, oben + 2, gebueckt, PASSANT, rechts=False)
    elif f < GEHT:                                                   # setzt die Mütze auf
        zeichne(bild, 26, oben, passant_punkte("steh", "keine", "senk"), PASSANT, rechts=False)
    elif f < WEG_BIS:                                                # humpelt davon
        t = f - GEHT
        x = round(26 - 31 * t / (WEG_BIS - GEHT))
        humpel = (t // 5) % 2
        zeichne(bild, x, oben + humpel, passant_punkte("schritt_a" if humpel else "schritt_b"),
                PASSANT, rechts=False)
    # Mütze im Flug und auf dem Eis
    if MUETZE_AB <= f < MUETZE_HOLT + 8:
        i = f - MUETZE_AB
        mx, my = MUETZE_FLUG[i] if i < len(MUETZE_FLUG) else (MUETZE_X, FUSS)
        if f < MUETZE_HOLT + 6:
            bild.rechteck(mx - 1, my, 3, 1, PASSANT["m"])


def sternchen(bild, f):
    if 104 <= f < 150:
        for k in range(3):
            w = (f - 104) * 0.5 + k * 2.094
            bild.setze(28 + round(2.4 * math.cos(w)), 9 + round(1.2 * math.sin(w)), GELB)


# ── Streumann ──────────────────────────────────────────────────────
TUER_AUF_VON, TUER_AUF_BIS = 80, 212
RAUS, ANGEKOMMEN, WURF_AB, WURF_LANG, WUERFE = 92, 124, 132, 9, 4
STIRN, ZURUECK, DRIN = 168, 180, 206
STEH_X = 43


def streuer_punkte(arm, schritt):
    p = []
    for dy, zeile in enumerate(["kkk", "ahh", "ooo", "ooo", "rrr", "ooo"]):
        for dx, c in enumerate(zeile):
            p.append((dx, dy, c))
    p += [(0, 6, "d"), (2, 6, "d"), (0, 7, "d"), (2, 7, "d")] if not schritt else \
        [(0, 6, "d"), (1, 6, "d"), (2, 6, "d"), (1 if schritt == 1 else 0, 7, "d"), (2, 7, "d")]
    # Eimer am hinteren Arm (Spalte 3–4), Zeilen 4–5
    p += [(3, 3, "o"), (3, 4, "g"), (3, 5, "e"), (4, 5, "e"), (3, 6, "e"), (4, 6, "e"), (4, 4, "e")]
    if arm == "greift":                                              # Hand im Eimer
        p += [(-1, 3, "o"), (4, 4, "g")]
    elif arm == "holt":                                              # holt nach hinten unten aus
        p += [(-1, 4, "o"), (-1, 5, "g")]
    elif arm == "wirft":                                             # Arm schnellt vor und hoch
        p += [(-1, 2, "o"), (-2, 1, "g")]
    elif arm == "stirn":                                             # wischt sich die Stirn
        p += [(-1, 2, "o"), (0, 1, "g")]
    return p


def streuer_x(f):
    if f < RAUS:
        return TUER_X
    if f < ANGEKOMMEN:
        return round(TUER_X - (TUER_X - STEH_X) * (f - RAUS) / (ANGEKOMMEN - RAUS))
    if f < ZURUECK:
        return STEH_X
    return round(STEH_X + (TUER_X - STEH_X) * min(1, (f - ZURUECK) / (DRIN - ZURUECK)))


def streuer(bild, f):
    if not (TUER_AUF_VON + 4 <= f < DRIN + 4):
        return
    x = streuer_x(f)
    rechts = False
    arm, schritt = "keine", 0
    if RAUS <= f < ANGEKOMMEN:
        schritt = 1 + (f // 4) % 2
    elif ZURUECK <= f < DRIN:
        schritt, rechts = 1 + (f // 4) % 2, True
    elif WURF_AB <= f < WURF_AB + WUERFE * WURF_LANG:
        u = (f - WURF_AB) % WURF_LANG
        arm = "greift" if u < 2 else "holt" if u < 4 else "wirft" if u < 7 else "keine"
    elif STIRN <= f < ZURUECK:
        arm = "stirn" if (f - STIRN) % 6 < 4 else "keine"
    zeichne(bild, x, FUSS - 7, streuer_punkte(arm, schritt), STREUER, rechts)


# ── Splitt ─────────────────────────────────────────────────────────
_z = random.Random(81)
SPLITT_PUNKTE = sorted({(_z.randrange(EIS_VON + 1, EIS_BIS), _z.choice((13, 13, 14))) for _ in range(30)},
                       reverse=True)
TROPF_AB = [212, 226, 240]                     # der Tropfen löst sich, 7 Bilder später landet er
TROPF_RADIUS = [5, 9, 13]


def wurf_von(x):
    """Welcher Wurf diesen Splittpunkt trifft: der erste trifft vorn (rechts), der letzte links."""
    return min(WUERFE - 1, (EIS_BIS - x) * WUERFE // (EIS_BIS - EIS_VON))


def splitt_weg(x):
    """Ab hier hat das Tauwasser den Punkt überfroren."""
    d = abs(x - ZAPFEN_X)
    for ab, r in zip(TROPF_AB, TROPF_RADIUS):
        if d <= r:
            return ab + 7 + d // 2
    return RUNDE


def splitt(bild, f):
    for x, y in SPLITT_PUNKTE:
        w = wurf_von(x)
        landet = WURF_AB + w * WURF_LANG + 5 + 4
        if landet <= f < splitt_weg(x):
            bild.setze(x, y, SPLITT)


def splitt_flug(bild, f):
    for w in range(WUERFE):
        t = f - (WURF_AB + w * WURF_LANG + 5)
        if 0 <= t < 4:
            hx, hy = STEH_X - 2, FUSS - 6
            for k, (zx, zy) in enumerate([p for p in SPLITT_PUNKTE if wurf_von(p[0]) == w][::2]):
                a = (t + 1) / 4
                bild.setze(hx + (zx - hx) * a + k % 2, hy + (zy - hy) * a - 4 * a * (1 - a) * 4, SPLITT)


def tropfen(bild, f):
    for ab, r in zip(TROPF_AB, TROPF_RADIUS):
        t = f - ab
        if -3 <= t < 0:                                              # am Zapfen bildet sich ein Tropfen
            bild.setze(ZAPFEN_X, 6, TROPFEN)
        elif 0 <= t < 7:
            bild.setze(ZAPFEN_X, 6 + t, TROPFEN)
        elif 7 <= t < 7 + r // 2 + 2:                                # Wasser läuft auseinander
            d = (t - 7) * 2
            for x in (ZAPFEN_X - d, ZAPFEN_X + d):
                if EIS_VON <= x <= EIS_BIS:
                    bild.setze(x, FUSS, WEISS)


# ── Kulisse ────────────────────────────────────────────────────────
def kulisse(bild, f):
    for x, y, phase, periode in STERNE:
        bild.setze(x, y, dimmen(STERN, 1.0 if (f + phase) % periode < periode * 0.6 else 0.45))
    bild.rechteck(0, 3, LINKS_BIS + 1, 1, KANTE)                     # linkes Haus, niedriger
    bild.rechteck(0, 4, LINKS_BIS + 1, 9, HOLZ)
    bild.rechteck(LINKS_BIS + 1, 1, B, 1, KANTE)                     # rechtes Haus
    bild.rechteck(LINKS_BIS + 1, 2, B, 1, DACH_SCHNEE)
    bild.rechteck(LINKS_BIS + 1, 3, B, 1, RINNE)
    bild.rechteck(LINKS_BIS + 1, 4, B, 9, PUTZ)
    for fx in (4, 15, 35, 45):
        bild.rechteck(fx, 6, 3, 3, FENSTER)
    for zx, lang in ((27, 1), (ZAPFEN_X, 2), (39, 1), (61, 1)):     # Eiszapfen an der Rinne
        bild.rechteck(zx, 4, 1, lang, ZAPFEN)
    offen = TUER_AUF_VON <= f < TUER_AUF_BIS
    bild.rechteck(TUER_X, 7, 3, 6, TUER_AUF if offen else TUER)
    bild.rechteck(0, FUSS, B, 1, WEG)                                # Gehweg
    bild.rechteck(0, FUSS + 1, B, 2, WEG_UNTEN)
    bild.rechteck(EIS_VON, FUSS, EIS_BIS - EIS_VON + 1, 1, EIS)
    bild.rechteck(EIS_VON, FUSS + 1, EIS_BIS - EIS_VON + 1, 1, EIS_UNTEN)
    if f % 17 < 3:                                                   # das Eis glitzert
        bild.setze((24, 37, 30)[(f // 17) % 3], FUSS, GLANZ)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(NACHTBLAU)
        kulisse(bild, f)
        splitt(bild, f)
        tropfen(bild, f)
        streuer(bild, f)
        passant(bild, f)
        sternchen(bild, f)
        splitt_flug(bild, f)
        liste.append(bild)
    return liste
