"""Nachtfrost: Abend nach dem Tauwetter – ein schiefer, halb zerlaufener Schneemann steht in
Pfützen, von der Nase tropft es. Die Nacht kommt, der Mond geht auf, Frost glitzert, die Pfützen
frieren vom Rand her zu hellblauen Eisflächen, und der Schneemann richtet sich knirschend in zwei
Rucken wieder auf. Am Morgen kommen drei Kinder gerannt und schlittern jubelnd über das Eis: eines
dreht mitten auf der Bahn eine Pirouette, eines plumpst auf den Hosenboden – der Schneemann grinst
breit. Dann rennen alle davon, die Sonne wärmt, das Eis taut wieder zu Pfützen, der Schneemann
sackt zusammen, und es wird Abend wie am Anfang. Kein Text – 255 Bilder.

0–36     Abend, der Schneemann hängt schief, Tropfen fallen in die Pfütze
36–118   Nacht: Mond, drei Sterne; 64–96 frieren die Pfützen, Frost glitzert
90/100   der Schneemann richtet sich in zwei Rucken auf, Eiskrümel springen ab
118–134  Morgendämmerung, die Sonne geht auf
132–212  die Kinder schlittern (160–180 Pirouette, 196 plumpst eines), der Schneemann grinst
208–250  die Kinder rennen nach rechts davon; 222–248 taut das Eis, der Schneemann sackt zusammen

Die Runde schließt ohne Sprung: Bild 254 ist wieder Abend mit Pfützen und schiefem Schneemann,
die Tropfen fallen im Takt von 17 Bildern (Teiler von 255).

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum einfarbiger Himmel in wenigen deutlichen Stufen,
Boden und Eis als waagerechte Bänder, Kinder drei Spalten breit, drei Sterne, sparsames Glitzern;
Hut und Äste sehr dunkel (Braun leuchtet auf den LEDs sonst orange).
"""
from basis import B, GELB, HAUT, NACHTBLAU, ORANGE, PINK, ROT, WEISS, Bild, dimmen

NAME = "schneemann_frost"
TITEL = "Nachtfrost am Schneemann"
MODELL = "Opus 5.5 hoch"

RUNDE = 255
BODEN = 13                                     # Oberkante des Bodens
FUSS = 12                                      # unterste Zeile der Figuren

# ── Farben ─────────────────────────────────────────────────────────
ABEND = (30, 12, 50)
DAEMMER = (14, 5, 36)
FRUEH = (75, 30, 55)                           # Morgenrot
MORGEN = (25, 45, 105)
TAG = (20, 55, 120)
SPAET = (40, 30, 85)
# Himmel je Abschnitt: (bis Bild, Farbe, Helligkeit des Bodens)
HIMMEL = [(24, ABEND, 0.7), (36, DAEMMER, 0.6), (118, NACHTBLAU, 0.5), (126, FRUEH, 0.7),
          (134, MORGEN, 0.85), (228, TAG, 1.0), (240, SPAET, 0.8), (RUNDE, ABEND, 0.7)]
KANTE = (190, 200, 235)                        # Schneeoberfläche
SCHNEE_UNTEN = (78, 90, 140)
WASSER = (15, 45, 120)                         # Pfütze
WASSER_UNTEN = (5, 25, 80)
EIS = (120, 210, 255)                          # gefrorene Pfütze
EIS_UNTEN = (40, 130, 220)
TROPFEN = (120, 220, 255)
SCHNEEBALL = (235, 240, 255)
SCHATTEN = (150, 165, 215)
KOHLE = (0, 0, 0)
HUT = (40, 15, 0)                              # sehr dunkles Braun …
HUTBAND = ROT                                  # … mit rotem Band, damit er sich vom Nachthimmel abhebt
ZWEIG = (55, 22, 0)
MOND = (240, 230, 170)
SONNE = (255, 200, 40)
STERN = (255, 240, 200)
MONDSICHEL = [".mm", "mm.", "mm.", ".mm"]
SONNENBALL = [".ss.", "ssss", "ssss", ".ss."]
STERNE = [(25, 1, 0, 17), (38, 4, 6, 17), (47, 0, 11, 17)]          # x, y, Phase, Periode
GLITZER = [(5, 13, 0), (22, 13, 3), (29, 14, 6), (41, 13, 2), (52, 13, 5), (11, 9, 4), (36, 14, 8)]

# Pfützen (Spalten von–bis, je zwei Zeilen tief); die erste liegt um den Fuß des Schneemanns
PFUETZEN = [(2, 16), (19, 30), (34, 47)]
FRIERT, GEFROREN = 64, 96                      # Eis wächst vom Rand zur Mitte
TAUT, GETAUT = 222, 248                        # Wasser breitet sich von der Mitte aus

CX = 9                                         # Mitte des Schneemanns


def zustand(f):
    for bis, farbe, hell in HIMMEL:
        if f < bis:
            return farbe, hell
    return HIMMEL[-1][1:]


# ── Hintergrund ────────────────────────────────────────────────────
def himmel(bild, f):
    if 40 <= f < 116:                                                # Mond geht auf und unter
        y = 3 + max(0, 46 - f) // 2 + max(0, f - 110) // 2
        bild.figur(54, y - 1, MONDSICHEL, {"m": MOND})
        for x, y0, phase, periode in STERNE:
            if (f + phase) % periode < 12:
                bild.setze(x, y0, STERN if (f + phase) % periode < 8 else dimmen(STERN, 0.5))
    if 120 <= f < 244:                                               # Sonne steigt und sinkt
        y = 2 + max(0, 128 - f) // 2 + max(0, f - 232) // 2
        bild.figur(55, y - 1, SONNENBALL, {"s": SONNE})


def eis_anteil(f):
    """0 = Wasser, 1 = ganz gefroren."""
    if f < FRIERT or f >= GETAUT:
        return 0.0
    if f < GEFROREN:
        return (f - FRIERT) / (GEFROREN - FRIERT)
    if f < TAUT:
        return 1.0
    return 1 - (f - TAUT) / (GETAUT - TAUT)


def boden(bild, f, hell):
    bild.rechteck(0, BODEN, B, 1, dimmen(KANTE, hell))
    bild.rechteck(0, BODEN + 1, B, 3, dimmen(SCHNEE_UNTEN, hell))
    anteil = eis_anteil(f)
    for von, bis in PFUETZEN:
        halb = (bis - von + 1) / 2
        mitte = (von + bis) / 2
        for x in range(von, bis + 1):
            vom_rand = halb - abs(x - mitte)                         # 0.5 am Rand … halb in der Mitte
            if f < TAUT:
                eis = vom_rand <= anteil * halb + 0.5 and anteil > 0
            else:
                eis = abs(x - mitte) >= (1 - anteil) * halb - 0.5 and anteil > 0
            if eis:                                                  # Eis leuchtet auch nachts hell
                bild.setze(x, BODEN, dimmen(EIS, max(hell, 0.85)))
                bild.setze(x, BODEN + 1, dimmen(EIS_UNTEN, max(hell, 0.85)))
            else:
                bild.setze(x, BODEN, dimmen(WASSER, max(hell, 0.7)))
                bild.setze(x, BODEN + 1, dimmen(WASSER_UNTEN, max(hell, 0.7)))
        if anteil == 0 and hell < 0.8:                               # Himmel spiegelt sich
            bild.setze(round(mitte), BODEN, dimmen(SCHATTEN, 0.8))
    if 70 <= f < 124:                                                # Frost glitzert
        for x, y, phase in GLITZER:
            if (f + phase * 3) % 11 < 2:
                bild.setze(x, y, WEISS)
    if 134 <= f < TAUT and (f // 3) % 9 < 2:                         # Sonne blitzt auf dem Eis
        bild.setze(24 + (f // 27) % 3 * 7, BODEN, WEISS)


def tropfen(bild, f, neigung):
    """Von der Nase tropft es, solange der Schneemann taut (Takt 17 teilt 255)."""
    if neigung < 2 or FRIERT - 4 <= f < TAUT:                       # bei Frost tropft nichts
        return
    t = f % 17
    nase_x, nase_y = CX + neigung + 3, 6
    if t < 7:
        bild.setze(nase_x, nase_y + 1 + t, TROPFEN)
    elif t < 10:                                                     # Ring in der Pfütze
        bild.setze(nase_x - 1, BODEN, TROPFEN)
        bild.setze(nase_x + 1, BODEN, TROPFEN)


# ── Schneemann ─────────────────────────────────────────────────────
def neigung_bei(f):
    """2 = schief und eingesackt, 1 = halb, 0 = aufrecht."""
    if f < 90 or f >= 246:
        return 2
    if f < 100 or f >= 236:
        return 1
    return 0


def kugel(bild, x0, y0, zeilen):
    bild.figur(x0, y0, zeilen, {"w": SCHNEEBALL, "s": SCHATTEN})


def schneemann(bild, f):
    n = neigung_bei(f)
    m = 1 if n else 0                                                # Versatz der mittleren Kugel
    sack = 1 if n == 2 else 0                                        # eingesackt: alles oben tiefer
    kugel(bild, CX - 4, 9, [".wwwwwww.", "wwwwwwwws", "wwwwwwwws", ".wwwwwss."])
    if sack:
        kugel(bild, CX - 3 + m, 7, ["wwwwwws", ".wwwss."])
    else:
        kugel(bild, CX - 3 + m, 6, [".wwwww.", "wwwwwws", ".wwwws."])
    for y in (7 + sack, 10):                                         # Knöpfe
        bild.setze(CX + (m if y < 9 else 0), y, KOHLE)
    hx, ky = CX + n, 3 + sack                                        # Kopf
    kugel(bild, hx - 2, ky, [".www.", "wwwws", ".wws."])
    zu = f % 50 < 2 and n == 0                                       # blinzelt
    for dx in (-1, 1):
        bild.setze(hx + dx, ky, SCHATTEN if zu else KOHLE)
    if n == 2:                                                       # Nase hängt
        bild.linie(hx + 1, ky + 1, hx + 2, ky + 1, ORANGE)
        bild.setze(hx + 3, ky + 2, ORANGE)
    else:
        bild.linie(hx + 1, ky + 1, hx + 3, ky + 1, ORANGE)
    grinst = 150 <= f < 216
    if grinst:                                                       # breites Grinsen
        bild.linie(hx - 1, ky + 2, hx + 1, ky + 2, KOHLE)
        bild.setze(hx - 2, ky + 1, KOHLE)
    elif n == 2:
        bild.setze(hx - 1, ky + 2, KOHLE)
    else:
        bild.setze(hx, ky + 2, KOHLE)
    # Hut: aufrecht gerade, eingesackt verrutscht und schief
    hut_x = hx + (1 if n else 0)
    bild.rechteck(hut_x - 1, ky - 3, 3, 1, HUT)
    bild.rechteck(hut_x - 1, ky - 2, 3, 1, HUTBAND)
    if n:
        bild.rechteck(hut_x - 2, ky - 1, 3, 1, HUT)
        bild.setze(hut_x + 1, ky - 1, HUT)
        bild.setze(hut_x + 2, ky, HUT)
    else:
        bild.rechteck(hut_x - 2, ky - 1, 5, 1, HUT)
    # Äste: aufrecht schräg nach oben, halb waagerecht, eingesackt hängend
    if n == 0:
        winkt = 1 if grinst and (f // 6) % 2 else 0
        bild.linie(CX - 4, 8, CX - 6, 6, ZWEIG)
        bild.setze(CX - 7, 5 - winkt, ZWEIG)
        bild.setze(CX - 7, 6, ZWEIG)
        bild.linie(CX + 4, 8, CX + 6, 6, ZWEIG)
        bild.setze(CX + 7, 5, ZWEIG)
    elif n == 1:
        bild.linie(CX - 4, 8, CX - 7, 8, ZWEIG)
        bild.linie(CX + 4 + m, 8, CX + 7 + m, 8, ZWEIG)
    else:
        bild.linie(CX - 4, 8, CX - 6, 10, ZWEIG)
        bild.setze(CX - 7, 10, ZWEIG)
        bild.linie(CX + 4 + m, 8, CX + 6 + m, 10, ZWEIG)
    # Eiskrümel springen beim Aufrichten ab
    for ruck in (90, 100):
        t = f - ruck
        if 0 <= t < 5:
            for sx, sy in ((-1, -1), (1, -1), (-1, 0), (1, 1)):
                bild.setze(CX + sx * (5 + t), 8 + sy * t // 2 + t // 3, EIS if t % 2 else WEISS)


# ── Kinder (Punktlisten, Spalte 0–2 = Körper, Blick nach links) ────
KOEPFE = {"links": "ahh", "rechts": "hha", "vorn": "aha", "hinten": "mmm"}
BEINE = {
    "steh": [(0, 5), (2, 5), (0, 6), (2, 6)],
    "lauf_a": [(0, 5), (1, 5), (2, 5), (-1, 6), (2, 6)],
    "lauf_b": [(0, 5), (1, 5), (2, 5), (0, 6), (3, 6)],
    "gleit": [(0, 5), (1, 5), (2, 5), (-1, 6), (0, 6), (2, 6), (3, 6)],
    "eins": [(0, 5), (1, 5), (2, 5), (1, 6), (3, 4)],               # Pirouette: ein Bein angewinkelt
    "sprung": [(0, 4), (2, 4), (0, 5), (2, 5)],
}
ARME = {"waag": [(0, 0), (1, 0)], "hoch": [(0, -1), (1, -2)], "schraeg": [(0, 0), (1, -1)],
        "tief": [(0, 1)], "keine": []}


def kind_punkte(kopf, beine, arm_v="keine", arm_h="keine"):
    p = []
    for dy, zeile in enumerate(["mmm", KOEPFE[kopf], "sss", "jjj", "jjj"]):
        p += [(dx, dy, c) for dx, c in enumerate(zeile)]
    p += [(dx, dy, "b") for dx, dy in BEINE[beine]]
    for arm, schulter, seite in ((arm_v, -1, -1), (arm_h, 3, 1)):    # vorn = links
        for k, (ox, oy) in enumerate(ARME[arm]):
            p.append((schulter + seite * ox, 3 + oy, "g" if k == len(ARME[arm]) - 1 else "j"))
    return p


def zeichne(bild, x, punkte, farben, links=True, hoch=0):
    for dx, dy, c in punkte:
        bild.setze(x + (dx if links else 2 - dx), FUSS - 6 + dy - hoch, farben[c])


SITZT = ["...mmm", "...ahh", "...sss", "g..jjj", "bbbjjj"]          # auf dem Hosenboden, Zeilen 8–12


def zwischen(tabelle, f):
    for (f0, x0), (f1, x1) in zip(tabelle, tabelle[1:]):
        if f0 <= f <= f1:
            return x0 + (x1 - x0) * (f - f0) / max(1, f1 - f0)
    return tabelle[-1][1]


def gleiten(f0, f1, x0, x1, f):
    """Bremsende Rutschpartie von x0 nach x1."""
    t = min(1, max(0, (f - f0) / (f1 - f0)))
    return x0 + (x1 - x0) * (1 - (1 - t) ** 2)


#      Mütze, Gesicht, Schal/Handschuh, Jacke
KINDER = [{"m": ROT, "s": GELB, "j": (0, 90, 255)},
          {"m": PINK, "s": (255, 120, 0), "j": (0, 170, 60)},
          {"m": GELB, "s": (0, 220, 220), "j": (170, 30, 255)}]
for k in KINDER:
    k.update({"h": HAUT, "a": (50, 25, 10), "g": k["s"], "b": (40, 45, 80)})

RENNT_AB = [214, 210, 206]                     # wann jedes Kind nach rechts davonrennt


def lauf(f):
    return "lauf_a" if (f // 3) % 2 else "lauf_b"


def wegrennen(bild, f, k, x_start):
    t = f - RENNT_AB[k]
    x = round(x_start + 1.6 * t)
    if x < B + 2:
        zeichne(bild, x, kind_punkte("rechts", lauf(f)), KINDER[k], links=False)


def kind_1(bild, f):
    """Rennt als erstes herein, schlittert bis vor den Schneemann und jubelt."""
    if f < 132:
        return
    if f >= RENNT_AB[0]:
        return wegrennen(bild, f, 0, 20)
    if f < 142:
        zeichne(bild, round(zwischen([(132, 64), (142, 47)], f)), kind_punkte("links", lauf(f)), KINDER[0])
    elif f < 164:
        zeichne(bild, round(gleiten(142, 164, 47, 20, f)), kind_punkte("links", "gleit", "waag", "waag"), KINDER[0])
    else:
        jubel = 164 <= f < 176 or 196 <= f < 206
        if jubel:
            hoch = (f // 3) % 2
            zeichne(bild, 20, kind_punkte("rechts", "sprung" if hoch else "steh", "hoch", "hoch"),
                    KINDER[0], hoch=hoch)
        else:
            zeichne(bild, 20, kind_punkte("rechts", "steh"), KINDER[0])


PIROUETTE = ["links", "vorn", "rechts", "hinten"]


def kind_2(bild, f):
    """Schlittert auf die Bahn, dreht eine Pirouette und gleitet weiter."""
    if f < 146:
        return
    if f >= RENNT_AB[1]:
        return wegrennen(bild, f, 1, 30)
    if f < 156:
        zeichne(bild, round(zwischen([(146, 64), (156, 47)], f)), kind_punkte("links", lauf(f)), KINDER[1])
    elif f < 162:
        zeichne(bild, round(zwischen([(156, 47), (162, 41)], f)), kind_punkte("links", "gleit", "waag", "waag"), KINDER[1])
    elif f < 182:                                                    # Pirouette
        blick = PIROUETTE[((f - 162) // 2) % 4]
        arme = ("hoch", "hoch") if f >= 176 else ("waag", "waag")
        zeichne(bild, round(zwischen([(162, 41), (182, 38)], f)), kind_punkte(blick, "eins", *arme), KINDER[1])
    elif f < 194:
        zeichne(bild, round(gleiten(182, 194, 38, 30, f)), kind_punkte("links", "gleit", "waag", "schraeg"), KINDER[1])
    else:
        lacht = 196 <= f < 206 and (f // 3) % 2
        zeichne(bild, 30, kind_punkte("links", "sprung" if lacht else "steh", "hoch" if lacht else "keine",
                                      "hoch" if lacht else "keine"), KINDER[1], hoch=1 if lacht else 0)


def kind_3(bild, f):
    """Kommt zuletzt, rudert mit den Armen und plumpst auf den Hosenboden."""
    if f < 172:
        return
    if f >= RENNT_AB[2]:
        return wegrennen(bild, f, 2, 41)
    if f < 182:
        zeichne(bild, round(zwischen([(172, 64), (182, 52)], f)), kind_punkte("links", lauf(f)), KINDER[2])
    elif f < 194:                                                    # rudert wild
        arme = [("hoch", "tief"), ("waag", "waag"), ("tief", "hoch"), ("waag", "schraeg")][(f // 2) % 4]
        zeichne(bild, round(zwischen([(182, 52), (194, 42)], f)), kind_punkte("links", "gleit", *arme), KINDER[2])
    elif f < 196:                                                    # Beine fliegen nach vorn
        zeichne(bild, 41, kind_punkte("links", "lauf_a", "hoch", "hoch"), KINDER[2], hoch=1)
    elif f < 203:
        bild.figur(38, 8, SITZT, KINDER[2])
        if f < 200:                                                  # Schnee stäubt
            for sx, sy in ((37, 11), (45, 11), (36, 10), (46, 10))[:2 + (f > 197) * 2]:
                bild.setze(sx, sy, WEISS)
    else:                                                            # steht auf, klopft sich ab
        zeichne(bild, 41, kind_punkte("links", "steh", "tief", "keine"), KINDER[2])


def bilder():
    liste = []
    for f in range(RUNDE):
        farbe, hell = zustand(f)
        bild = Bild(farbe)
        himmel(bild, f)
        boden(bild, f, hell)
        schneemann(bild, f)
        tropfen(bild, f, neigung_bei(f))
        kind_1(bild, f)
        kind_2(bild, f)
        kind_3(bild, f)
        liste.append(bild)
    return liste
