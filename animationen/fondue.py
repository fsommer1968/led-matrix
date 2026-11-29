"""Käsefondue zwischen den Jahren: Auf dem dunklen Holztisch steht in der Mitte der rote Fonduetopf
auf dem Rechaud, darunter züngelt das blaue Flämmchen, der gelbe Käse blubbert; links steht das
Brotkörbchen. Vier lange Gabeln mit bunten Griffen (rot, blau, grün, pink) reichen von den Seiten
herein, auf jeder steckt ein heller Brotwürfel. Reihum taucht eine Gabel ein, rührt, zieht den gelb
überzogenen Würfel heraus (ein Käsefaden spannt sich und reißt) und gleitet zum Essen aus dem Bild,
dann kommt sie mit frischem Brot wieder. Der blauen Gabel rutscht das Brot ab – Plopp, es spritzt.
Nun stochern alle vier Gabeln im Topf, zweimal taucht der Würfel kurz auf und alle fahren hin, bis
die grüne Gabel ihn triumphierend herauszieht, mit einem riesigen Käsefaden quer übers Bild, den sie
hochreckt, bis er reißt. Alle holen sich frisches Brot, und die Runde geht ohne Sprung in sich über
– 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum Wand, Tischplatte und Topf aus waagerechten, einfarbigen
Zeilen, der Topf links und rechts gleich, das Körbchen ganz einfach, das Flämmchen mit nur zwei
Formen, wenige Blasen. Die Gabeln sind dünne Linien; was unter die Käseoberfläche taucht,
verschwindet im Topf. Das Tischholz ist sehr dunkel (Braun leuchtet auf den LEDs sonst orange),
Brot und Haut sind blass gehalten.
"""
import math

from basis import BRAUN, HAUT, HELLBRAUN, Bild

NAME = "fondue"
TITEL = "Fondue-Abend"
MODELL = "Opus 5.5 hoch"

# ── Farben ─────────────────────────────────────────────────────────
WAND = (4, 6, 26)                              # dunkle Wand (dunkelblau, damit sich das Holz abhebt)
KANTE = HELLBRAUN                              # Tischplatte vorn, sehr dunkles Holz
HOLZ = BRAUN
TOPF = (230, 0, 10)                            # Caquelon, kräftig rot
TOPF_HELL = (255, 60, 50)                      # Glanz am vorderen Rand
TOPF_DUNKEL = (120, 0, 8)                      # Innenwand hinten und Bauch unten
KAESE = (255, 200, 0)
KAESE_HELL = (255, 240, 120)                   # Blasen, Wirbel, Spritzer
METALL = (95, 100, 130)                        # Rechaud
FLAMME = (0, 70, 255)
FLAMME_HELL = (70, 170, 255)
BROT = (235, 222, 170)                         # hell, kaum Kruste
KRUSTE = (190, 165, 110)
STAHL = (120, 130, 160)                        # Gabelschaft
KORB = (150, 160, 200)                         # Körbchen aus hellem Porzellan, gedämpft

Y_RAND, Y_KAESE, Y_FRONT = 5, 6, 8             # Innenwand hinten, Käseoberfläche, vorderer Rand
X0, X1 = 24, 39                                # Käse in den Zeilen 6 und 7


def weich(t):
    return t * t * (3 - 2 * t)


# ── Gabeln ─────────────────────────────────────────────────────────
# Griffpunkt (wo die Hand hält), Spitze in Ruhe, Spalte im Käse; Seite -1 = von links, +1 = von rechts
GABELN = [
    {"farbe": (255, 0, 30), "griff": (2, 2), "ruhe": (23, 3), "tauch": 26, "seite": -1},    # rot
    {"farbe": (0, 80, 255), "griff": (14, 1), "ruhe": (29, 2), "tauch": 30, "seite": -1},   # blau
    {"farbe": (0, 200, 40), "griff": (49, 1), "ruhe": (34, 2), "tauch": 34, "seite": 1},    # grün
    {"farbe": (255, 0, 170), "griff": (61, 2), "ruhe": (40, 3), "tauch": 37, "seite": 1},   # pink
]


def raus(spitze, griff, weit=36):
    """Gabel entlang ihrer Achse aus dem Bild geschoben (zum Essen)."""
    dx, dy = griff[0] - spitze[0], griff[1] - spitze[1]
    n = math.hypot(dx, dy)
    return ((spitze[0] + dx / n * weit, spitze[1] + dy / n * weit),
            (griff[0] + dx / n * weit, griff[1] + dy / n * weit))


# Triumph der grünen Gabel: hoch, zu sich her, Faust reckt sich zweimal, dann aus dem Bild
T_HOCH = ((35, 1), (51, 0))
T_FORT = ((46, 1), (60, 1))
T_RECK = ((47, 0), (61, 0))
T_AUS = raus(*T_RECK)


def bahn(i):
    """Schlüsselbilder (Bild, Spitze, Griff) der Gabel i über die Runde."""
    g = GABELN[i]
    R = (g["ruhe"], g["griff"])
    D = ((g["tauch"], 7), g["griff"])
    Hh = ((g["ruhe"][0], g["ruhe"][1] - 1), g["griff"])
    O = raus(*R)

    def essen(s):                              # eintauchen, rühren, heraus, essen, wiederkommen
        return [(s, *R), (s + 8, *D), (s + 18, *D), (s + 26, *Hh), (s + 31, *Hh), (s + 38, *O), (s + 50, *O),
                (s + 60, *R)]

    if i == 0:
        k = essen(0) + [(102, *R), (110, *D), (200, *D), (208, *Hh), (216, *O), (226, *O), (238, *R)]
    elif i == 1:
        k = [(0, *R), (60, *R), (68, *D), (78, *D), (86, *Hh), (90, *Hh), (96, *R), (100, *R), (106, *D), (192, *D),
             (198, *R), (206, *O), (222, *O), (234, *R)]
    elif i == 2:
        k = [(0, *R)] + essen(36) + [(100, *R), (108, *D), (178, *D), (188, *T_HOCH), (198, *T_FORT),
                                     (202, *T_RECK), (206, *T_FORT), (210, *T_RECK), (220, *T_RECK),
                                     (228, *T_AUS), (232, *O), (246, *R)]
    else:
        k = [(0, *R)] + essen(18) + [(104, *R), (112, *D), (204, *D), (212, *Hh), (220, *O), (232, *O),
                                     (248, *R)]
    return k + [(255, *R)]


BAHNEN = [bahn(i) for i in range(4)]


def lage(i, f):
    k = BAHNEN[i]
    for (f0, s0, g0), (f1, s1, g1) in zip(k, k[1:]):
        if f0 <= f < f1:
            t = weich((f - f0) / (f1 - f0))
            return ([s0[0] + (s1[0] - s0[0]) * t, s0[1] + (s1[1] - s0[1]) * t],
                    [g0[0] + (g1[0] - g0[0]) * t, g0[1] + (g1[1] - g0[1]) * t])
    return list(k[-1][1]), list(k[-1][2])


# Brot auf der Gabel: (ab Bild, Zustand) – "b" frisch, "k" mit Käse, None leer.
# Gewechselt wird, solange die Gabel im Käse steckt oder außerhalb des Bildes ist.
BROT_FOLGE = [
    [(0, "b"), (14, "k"), (44, "b"), (110, "k"), (220, "b")],
    [(0, "b"), (74, "k"), (90, None), (214, "b")],
    [(0, "b"), (50, "k"), (80, "b"), (108, "k"), (232, "b")],
    [(0, "b"), (32, "k"), (60, "b"), (112, "k"), (226, "b")],
]


def brot(i, f):
    z = None
    for ab, s in BROT_FOLGE[i]:
        if f >= ab:
            z = s
    return z


# Käsefäden beim Herausziehen: Gabel, ab Bild, reißt bei Bild, Spalte an der Oberfläche
FAEDEN = [(0, 18, 29, 26), (3, 36, 47, 37), (2, 54, 65, 34), (1, 78, 89, 30),
          (0, 200, 210, 26), (3, 204, 214, 37)]
RIESE = (2, 179, 214, 33)                      # der riesige Faden der grünen Gabel

# Fischen: Bilder, in denen der Würfel auftaucht (von, bis, Spalte); alle Gabeln fahren hin
AUFTAUCHEN = [(126, 134, 35), (150, 158, 27), (170, 178, 33)]
FISCHEN = (106, 192)
FALL = (90, 94)                                # das Brot rutscht von der blauen Gabel
PLOPP = 94


def stochern(i, f, x, y):
    """Beim Fischen: die Gabeln stechen hin und her und auf und ab, bei jedem Auftauchen fahren alle
    zum Würfel."""
    if not FISCHEN[0] <= f < FISCHEN[1]:
        return x, y
    hin, ziel = 0, x
    for von, bis, sp in AUFTAUCHEN:
        if von - 2 <= f < bis + 8:
            hin = math.sin(math.pi * (f - von + 2) / (bis - von + 10))
            ziel = sp + (i - 1.5) * 1.4
    w = min(1.0, (f - FISCHEN[0]) / 10, (FISCHEN[1] - f) / 10)
    stoch = 2.5 * math.sin(f / 2.5 + i * 1.7) * w
    heb = 4 * max(0.0, math.sin(f / 2.5 + i * 2.3)) ** 2 * w * (1 - hin)
    return x + stoch * (1 - hin) + (ziel - x) * hin, y - heb


# ── Szene ──────────────────────────────────────────────────────────
def kulisse(bild, f):
    # Tisch
    bild.rechteck(0, 14, 64, 1, KANTE)
    bild.rechteck(0, 15, 64, 1, HOLZ)
    # Rechaud: Ring, zwei Beine, Brenner mit Flämmchen (zwei Formen, Takt 15 teilt 255)
    bild.rechteck(20, 11, 24, 1, METALL)
    for x in (21, 42):
        bild.rechteck(x, 12, 1, 2, METALL)
    bild.rechteck(29, 13, 6, 1, METALL)
    bild.rechteck(29, 12, 6, 1, FLAMME)
    bild.rechteck(31 if (f // 3) % 5 in (1, 3) else 30, 12, 2, 1, FLAMME_HELL)
    # Topf, links und rechts gleich (gleiche Spalten kosten fast nichts)
    bild.rechteck(24, Y_RAND, 16, 1, TOPF_DUNKEL)
    bild.rechteck(23, 6, 18, 2, TOPF)
    bild.rechteck(X0, 6, X1 - X0 + 1, 2, KAESE)
    bild.rechteck(22, Y_FRONT, 20, 1, TOPF_HELL)
    bild.rechteck(22, 9, 20, 1, TOPF)
    bild.rechteck(23, 10, 18, 1, TOPF_DUNKEL)
    bild.rechteck(42, 8, 5, 1, TOPF)            # Stiel
    # Brotkörbchen links
    bild.rechteck(5, 12, 9, 2, KORB)
    bild.rechteck(6, 11, 7, 1, BROT)


BLASEN = [(27, 0), (35, 31), (31, 58), (37, 22), (25, 44)]          # Spalte, Phase (Takt 85)


def blasen(bild, f):
    for x, phase in BLASEN:
        t = (f + phase) % 85
        if t < 4:
            bild.setze(x, Y_KAESE, KAESE_HELL)
        elif t < 6:
            bild.setze(x, Y_KAESE - 1, KAESE_HELL)


def setze_vorn(bild, x, y, farbe):
    """Gabel, Brot, Faden: unter der Käseoberfläche und hinter der Topfwand unsichtbar."""
    x, y = int(round(x)), int(round(y))
    if y >= Y_KAESE and bild.hole(x, y) != WAND:
        return
    bild.setze(x, y, farbe)


def gabel(bild, i, spitze, griff, zustand):
    g = GABELN[i]
    tx, ty = round(spitze[0]), round(spitze[1])
    gx, gy = round(griff[0]), round(griff[1])
    n = max(abs(gx - tx), abs(gy - ty), 1)
    for k in range(n + 1):
        x = round(tx + (gx - tx) * k / n)
        y = round(ty + (gy - ty) * k / n)
        setze_vorn(bild, x, y, g["farbe"] if k >= n - 3 else STAHL)
    s = g["seite"]                              # Hand hinter dem Griff, zwei mal zwei
    for dx in (1, 2):
        for dy in (0, 1):
            setze_vorn(bild, gx + s * dx, max(gy, 1) + dy - 1, HAUT)
    if zustand:                                 # Brot sitzt vorn an der Spitze
        sx = -s
        if zustand == "b":
            farben = [BROT, BROT, KRUSTE, BROT]
        else:
            farben = [KAESE, BROT, KAESE, KAESE]
        for (dx, dy), farbe in zip(((0, 0), (sx, 0), (0, 1), (sx, 1)), farben):
            setze_vorn(bild, tx + dx, ty + dy, farbe)


def faden(bild, a, b, durchhang=0.0, dick=False):
    """Käsefaden von a nach b, hängt in der Mitte durch; der dicke ist zwei Zeilen hoch."""
    n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1]))) + 1
    for k in range(n + 1):
        t = k / n
        x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t + durchhang * 4 * t * (1 - t)
        setze_vorn(bild, x, y, KAESE)
        if dick:
            setze_vorn(bild, x, y + 1, KAESE)


def faeden(bild, f, lagen):
    for i, ab, reisst, sp in FAEDEN + [RIESE]:
        t = f - ab
        spitze = lagen[i][0]
        unten = (round(spitze[0]) + (1 if GABELN[i]["seite"] < 0 else 0), round(spitze[1]) + 2)
        if 0 <= f - ab < reisst - ab:           # gespannt, hängt immer mehr durch
            if unten[1] < Y_KAESE:
                riese = (i, ab) == RIESE[:2]
                durch = min(1.2, t * 0.05) if riese else min(1.0, t * 0.15)
                faden(bild, (sp, Y_KAESE - 1), unten, durch, dick=riese and t < 30)
        elif 0 <= f - reisst < 4:              # gerissen: Rest tropft von der Gabel, unten sinkt er zurück
            r = f - reisst
            for k in range(3 - r):
                setze_vorn(bild, unten[0], unten[1] + k, KAESE)
            if r < 2:
                setze_vorn(bild, sp, Y_KAESE - 1 - (1 - r), KAESE)
                setze_vorn(bild, sp, Y_KAESE - 1, KAESE)


def plopp(bild, f):
    t = f - PLOPP
    if not 0 <= t < 10:
        return
    x = GABELN[1]["ruhe"][0]
    for d, hoehe in ((1, [1, 2, 3, 3, 2, 1]), (3, [0, 1, 2, 2, 2, 1, 1])):
        if t < len(hoehe) and hoehe[t]:
            for sx in (x - d, x + 1 + d):
                bild.setze(sx, Y_KAESE - hoehe[t], KAESE_HELL)
    if t < 4:                                  # Ring auf dem Käse
        bild.rechteck(x - 1 - t // 2, Y_KAESE, 4 + t // 2 * 2, 1, KAESE_HELL)


def bilder():
    liste = []
    for f in range(255):
        bild = Bild(WAND)
        kulisse(bild, f)
        blasen(bild, f)
        for von, bis, sp in AUFTAUCHEN:         # der verlorene Würfel taucht kurz auf
            if von <= f < bis:
                bild.rechteck(sp, Y_KAESE - 1, 2, 2, BROT if von + 1 < f < bis - 1 else KAESE_HELL)
        plopp(bild, f)
        lagen = []
        for i in range(4):
            spitze, griff = lage(i, f)
            if spitze[1] >= 6.5:                # im Käse: stochern, Wirbel an der Oberfläche
                spitze = list(stochern(i, f, *spitze))
                bild.setze(round(spitze[0]), Y_KAESE, KAESE_HELL)
            lagen.append((spitze, griff))
        faeden(bild, f, lagen)
        for i, (spitze, griff) in enumerate(lagen):
            gabel(bild, i, spitze, griff, brot(i, f))
        if FALL[0] <= f < FALL[1]:              # Würfel rutscht von der blauen Gabel
            sp = lagen[1][0]
            y = sp[1] + 1 + (f - FALL[0]) * 1.3
            for dx in (0, 1):
                for dy in (0, 1):
                    setze_vorn(bild, sp[0] + dx, y + dy, KAESE if dy else BROT)
        liste.append(bild)
    return liste
