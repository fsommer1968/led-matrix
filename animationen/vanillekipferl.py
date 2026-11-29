"""Vanillekipferl: Am Küchentisch wartet ein Kind (rote Haare, grüner Pulli) vor einer roten Schüssel
voll Vanillezucker, links steht die offene Keksdose. Die Oma kommt von rechts mit dem Blech, drei
hell goldgelbe Kipferl darauf, setzt es ab und kippt es an: Die Kipferl hüpfen über den Rand in den
Zucker. Das Kind wälzt sie mit beiden Händen, sie werden heller und heller, bis eine Zuckerwolke
hochpufft und auf der Nase landet – die Nase ist weiß. Ha… ha… hatschi! Der Zucker stiebt erst
recht, die Kipferl sind schneeweiß, das Kind hat Zucker im Gesicht und in den Haaren, die Oma lacht
sich schief. Dann dreht sich das Kind dreimal zur Dose und legt ein Kipferl nach dem anderen hinein,
wischt sich mit dem Ärmel die Nase sauber, und die Oma trägt das leere Blech wieder hinaus, das Kind
winkt ihr nach – die Runde geht ohne Sprung in sich über, 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert. Darum eine einfarbige dunkle Wand, Tisch, Dose und Schüssel
aus waagerechten Streifen, Figuren vier Spalten breit, die Zuckerwolke aus wenigen Körnern; ein
Küchenfenster mit drei Flocken hätte 12 KB gekostet und fehlt darum. Holz
sehr dunkel (Braun leuchtet auf den LEDs sonst orange), die Kipferl hell goldgelb statt braun.
"""
import math
import random

from basis import B, HAUT, WEISS, Bild

NAME = "vanillekipferl"
TITEL = "Vanillekipferl wälzen"
MODELL = "Opus 5.5 hoch"

RUNDE = 255

# ── Farben ─────────────────────────────────────────────────────────
WAND = (6, 8, 30)                              # Küchenwand: dunkel, kühl
TISCHKANTE = (49, 19, 0)                       # HELLBRAUN
TISCH = (33, 11, 0)                            # BRAUN
DOSE = (150, 0, 25)
DOSE_GOLD = (200, 140, 0)
SCHUESSEL = (130, 8, 20)
SCHUESSEL_RAND = (225, 60, 70)
SCHUESSEL_FUSS = (80, 4, 12)
ZUCKER = (140, 140, 165)                       # Zucker in der Schüssel, gedämpft
BLECH = (95, 95, 115)
BLECH_RAND = (150, 150, 170)
# Kipferl: hell goldgelb → bezuckert
KIPFERL = [(255, 200, 50), (255, 222, 130), (245, 238, 200), (240, 240, 252)]
DAMPF = [(110, 110, 130), (70, 70, 90), (40, 40, 56)]
STAUB = [(240, 240, 252), (150, 150, 175), (80, 80, 100)]           # Zuckerkörner: frisch → verweht

HAAR = (210, 50, 0)
PULLI = (0, 150, 50)
AUGE = (50, 25, 10)
ZU = (150, 100, 80)                            # Auge zugekniffen
OMA_HAAR = (170, 170, 190)
BRILLE = (40, 40, 60)
STRICKJACKE = (120, 0, 170)
SCHUERZE = (255, 70, 140)

# ── Figuren ────────────────────────────────────────────────────────
# Kind (Blick nach rechts), Spalten 13–17, Kopf ab Zeile 2: r Haar, h Haut, a Auge, w Backe vor der Nase
# (wird mit der Nase weiß), n Nase, j Pulli
KIND = ["rrrr.", "rhhh.", "rhawn", "rhhh.", ".jjj.", "jjjj.", "jjjj.", "jjjj.", "jjjj.", "jjjj."]
K_X, K_Y = 13, 2
NASE = (17, 4)
# Oma (Blick nach links), 5 breit: g Haar mit Dutt, b Brille, h Haut, n Nase, k Strickjacke, s Schürze
OMA = ["...gg", ".gggg", ".bhhg", "nhhhg", ".hhh.", ".kkkk", ".sskk", ".sskk", ".sskk", ".sskk",
       ".sskk", ".sskk"]
O_Y = 0
O_DA = 56                                      # hier steht die Oma (Spalte der Nase)

# Kipferl als kleiner Bogen, 5 breit
BOGEN = [".xxx.", "x...x"]
AUF_BLECH = [1, 7, 13]                         # Abstand zur linken Blechkante
BLECH_B = 19
IN_SCHUESSEL = [29, 25, 21]                    # linke Kante in der Schüssel (Zeilen 4–5)

# ── Ablauf ─────────────────────────────────────────────────────────
T_DA, T_AB, T_KIPP, T_KIPP_ENDE = 32, 36, 38, 66   # Oma kommt, setzt ab, kippt, stellt hin
T_WAELZEN, T_WOLKE, T_NASE = 68, 100, 114
T_HATSCHI, T_FERTIG_NIESEN = 132, 140
T_DOSE, JE_KIPFERL = 158, 18                   # drei Kipferl in die Dose
T_WISCHEN, T_SAUBER = 214, 226
T_GEHT = 228                                   # Oma geht mit dem leeren Blech
X_WEG = 83                                     # so weit rechts ist die Oma ganz draußen


def oma_x(f):
    if f < T_DA:
        return round(X_WEG + (O_DA - X_WEG) * f / T_DA)
    if f < T_GEHT:
        return O_DA
    return round(O_DA + (X_WEG - O_DA) * (f - T_GEHT) / (RUNDE - 1 - T_GEHT))


def kippung(f):
    """Wie weit das rechte Blechende angehoben ist (Zeilen)."""
    if T_KIPP <= f < T_KIPP_ENDE:
        return min(2, (f - T_KIPP) // 3, (T_KIPP_ENDE - f) // 3)
    return 0


def kipferl_stufe(f):
    if f < T_WAELZEN + 8:
        return 0
    if f < T_WAELZEN + 18:
        return 1
    if f < T_HATSCHI:
        return 2
    return 3


def kipferl(bild, x, y, farbe):
    bild.figur(x, y, BOGEN, {"x": farbe})


def tisch(bild):
    bild.rechteck(0, 12, B, 1, TISCHKANTE)
    bild.rechteck(0, 13, B, 3, TISCH)


def dose(bild):
    """Offene Keksdose links, der Deckel lehnt daneben."""
    bild.rechteck(2, 7, 10, 1, DOSE_GOLD)
    bild.rechteck(2, 8, 10, 4, DOSE)
    bild.rechteck(2, 10, 10, 1, DOSE_GOLD)
    bild.rechteck(0, 6, 1, 6, DOSE_GOLD)


def schuessel(bild):
    bild.rechteck(23, 5, 9, 1, ZUCKER)                               # Zuckerberg
    bild.rechteck(21, 6, 13, 1, ZUCKER)
    bild.rechteck(20, 7, 15, 1, SCHUESSEL_RAND)
    bild.rechteck(21, 8, 13, 2, SCHUESSEL)
    bild.rechteck(22, 10, 11, 1, SCHUESSEL)
    bild.rechteck(24, 11, 7, 1, SCHUESSEL_FUSS)


def blech(bild, x0, y0, kipp):
    """Blech mit linker Kante x0, Unterkante y0; rechts um kipp Zeilen angehoben."""
    for dx in range(BLECH_B):
        y = y0 - round(kipp * dx / (BLECH_B - 1))
        bild.setze(x0 + dx, y, BLECH)
    bild.setze(x0, y0 - 1, BLECH_RAND)
    bild.setze(x0 + BLECH_B - 1, y0 - 1 - kipp, BLECH_RAND)


def blech_y(x0, kipp, dx):
    return -round(kipp * dx / (BLECH_B - 1))


def flug(t, von, nach, hoehe):
    """Punkt auf einem Bogen von → nach, t von 0 bis 1."""
    x = von[0] + (nach[0] - von[0]) * t
    y = von[1] + (nach[1] - von[1]) * t - hoehe * 4 * t * (1 - t)
    return round(x), round(y)


# Niesen: Körner fliegen von der Nase und aus der Schüssel nach rechts oben
_z = random.Random(95)
KOERNER = [((17, 4) if k % 2 else (22 + k % 10, 5), _z.uniform(0.6, 1.6), _z.uniform(-0.9, -0.1),
            _z.randrange(14, 26)) for k in range(24)]


def niesen(bild, t):
    for (x0, y0), vx, vy, leben in KOERNER:
        if t < leben:
            x = x0 + vx * t
            y = y0 + vy * t + 0.035 * t * t
            farbe = STAUB[0] if t < leben * 0.5 else (STAUB[1] if t < leben * 0.8 else STAUB[2])
            bild.setze(x, y, farbe)


WOLKE = [[(0, 0), (1, 0)],
         [(0, -1), (1, -1), (-1, 0), (2, 0)],
         [(-1, -1), (2, -1), (0, -2), (1, -2), (0, 1), (1, 1)]]


def wolke(bild, t):
    """Zuckerwolke pufft aus der Schüssel hoch und zieht zur Nase (t von 0 bis 14)."""
    cx, cy = flug(t / 14, (25, 4), (18, 4), 5)
    groesse = 1 + (t > 2) + (t > 6) - (t > 12)
    for ring, punkte in enumerate(WOLKE[:groesse]):
        for dx, dy in punkte:
            bild.setze(cx + dx, cy + dy, STAUB[0] if ring < groesse - 1 or ring == 0 else STAUB[1])


def kind(bild, f):
    """Kind mit Armen; liefert nichts, zeichnet alles selbst."""
    gedreht = False
    kopf_dy = kopf_dx = 0
    hand = None                                                      # Ruhe: Hände unter dem Tisch
    traegt = None
    zu = False
    hopst = 1 if 16 <= f < 36 and (f // 3) % 2 else 0               # freut sich aufs Blech
    if T_WAELZEN <= f < T_WOLKE + 10:                                # wälzen: Hände kreisen im Zucker
        w = (f - T_WAELZEN) / 6 * math.pi
        hand = (26 + round(3 * math.sin(w)), 5 + round(0.6 + 0.6 * math.cos(w)))
    elif T_WOLKE + 10 <= f < T_HATSCHI:                              # erstarrt, Nase kitzelt
        hand = (22, 6)
        zu = f >= T_NASE + 4
        u = f - (T_NASE + 4)
        if zu and (u % 6 < 3 or u > 12):
            kopf_dy = -1                                             # Ha… ha…
    elif T_HATSCHI <= f < T_FERTIG_NIESEN:                           # hatschi!
        kopf_dy, kopf_dx = 1, 1
        zu = True
        hand = (22, 7)
    elif T_DOSE <= f < T_DOSE + 3 * JE_KIPFERL:                      # Kipferl in die Dose
        k, u = divmod(f - T_DOSE, JE_KIPFERL)
        slot = IN_SCHUESSEL[2 - k]
        if u < 5:
            hand = flug(u / 5, (19, 9), (slot + 2, 4), 2)
        elif u < 7:
            hand = (slot + 2, 4)
            traegt = hand
        elif u < 15:
            gedreht = True
            hand = flug((u - 7) / 8, (11, 4), (7, 6), 2)
            traegt = hand if u < 13 else None
        else:
            hand = (19, 9)
    elif T_WISCHEN <= f < T_SAUBER:                                  # Nase am Ärmel abwischen
        u = f - T_WISCHEN
        hand = (18, 4 + (u // 2) % 2)
    elif T_GEHT + 4 <= f < T_GEHT + 22:                              # winkt der Oma nach
        hand = (19, 2 + (f // 3) % 2)

    farben = {"r": HAAR, "h": HAUT, "a": ZU if zu else AUGE, "w": HAUT, "n": HAUT, "j": PULLI}
    if T_NASE <= f < T_SAUBER:
        farben["n"] = farben["w"] = WEISS
    x0 = K_X + kopf_dx
    kopf = KIND[:4]
    koerper = KIND[4:]
    kopf_dy -= hopst
    bild.figur(K_X, K_Y + 4, koerper, farben, spiegeln=gedreht)
    bild.figur(K_X, K_Y + 4 - hopst, koerper, farben, spiegeln=gedreht)
    bild.figur(x0, K_Y + kopf_dy, kopf, farben, spiegeln=gedreht)
    if T_HATSCHI <= f < T_SAUBER:                                    # Zucker im Gesicht und im Haar
        for dx, dy in ((1, 0), (3, 0), (2, 3)) if not gedreht else ((3, 0), (1, 0), (2, 3)):
            bild.setze(x0 + dx, K_Y + kopf_dy + dy, STAUB[0])
    if hand:
        schulter = (14, 7) if gedreht else (16, 7)
        bild.linie(schulter[0], schulter[1], hand[0], hand[1], PULLI)
        bild.setze(hand[0], hand[1], HAUT)
    if traegt:
        kipferl(bild, traegt[0] - 2, traegt[1] - 1, KIPFERL[3])


def oma(bild, f):
    x = oma_x(f)
    if x > B + 1:
        return
    geht = f < T_DA or f >= T_GEHT
    dy = (f // 4) % 2 if geht else 0
    if T_HATSCHI + 4 <= f < T_HATSCHI + 34:                          # lacht sich schief
        dy = (f // 3) % 2
    farben = {"g": OMA_HAAR, "b": BRILLE, "h": HAUT, "n": HAUT, "k": STRICKJACKE, "s": SCHUERZE}
    bild.figur(x, O_Y + dy, OMA, farben, spiegeln=f >= T_GEHT)
    # Blech: links neben der Oma, beim Tragen eine Zeile höher
    kipp = kippung(f)
    getragen = geht
    bx = x - BLECH_B
    by = 10 if getragen else 11
    bild.linie(x + 1, 6 + dy, x - 1, by - 1 - kipp, STRICKJACKE)
    bild.setze(x - 1, by - 1 - kipp, HAUT)
    blech(bild, bx, by, kipp)
    if f < T_KIPP:                                                   # frisch aus dem Ofen: es dampft
        for i, ab in enumerate(AUF_BLECH):
            h = (f // 3 + i * 2) % 4
            if h < 3:
                bild.setze(bx + ab + 2 + (h == 1), by - 4 - h, DAMPF[h])
    # Kipferl auf dem Blech, solange sie noch nicht hinübergehüpft sind
    for i, ab in enumerate(AUF_BLECH):
        if f < T_KIPP + 6 + i * 6:
            kipferl(bild, bx + ab, by - 2 + blech_y(bx, kipp, ab + 2), KIPFERL[0])


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(WAND)
        dose(bild)
        schuessel(bild)
        stufe = kipferl_stufe(f)
        # Kipferl in der Schüssel (hüpfen nacheinander hinein, werden gewälzt, dann in die Dose)
        for i in range(3):
            start = T_KIPP + 6 + i * 6
            raus = T_DOSE + (2 - i) * JE_KIPFERL + 5                  # wird gegriffen
            if start <= f < start + 8:                               # hüpft vom Blech herüber
                von = (O_DA - BLECH_B + AUF_BLECH[i], 7)
                x, y = flug((f - start) / 8, von, (IN_SCHUESSEL[i], 4), 4)
                kipferl(bild, x, y, KIPFERL[0])
                if f >= start + 7:
                    for dx in (0, 4):
                        bild.setze(IN_SCHUESSEL[i] + dx, 3, STAUB[1])
            elif start + 8 <= f < raus:
                x = IN_SCHUESSEL[i]
                y = 4
                if T_WAELZEN <= f < T_WOLKE + 10:                    # werden gewälzt
                    x += round(math.sin((f - T_WAELZEN) / 6 * math.pi + i * 2))
                kipferl(bild, x, y, KIPFERL[stufe])
        # kleine Zuckerstäubchen beim Wälzen
        if T_WAELZEN <= f < T_WOLKE and (f - T_WAELZEN) % 6 < 3:
            k = (f - T_WAELZEN) // 6
            bild.setze(22 + (k * 5) % 11, 3 - (f % 6), STAUB[1])
        kind(bild, f)
        oma(bild, f)
        if T_WOLKE <= f < T_NASE + 1:
            wolke(bild, f - T_WOLKE)
        if T_NASE <= f < T_NASE + 4:                                 # Wolke zerstäubt an der Nase
            for dx, dy in ((1, -1), (0, -2), (2, 0)):
                bild.setze(NASE[0] + dx, NASE[1] + dy, STAUB[f - T_NASE > 1])
        if T_HATSCHI <= f < T_HATSCHI + 26:
            niesen(bild, f - T_HATSCHI)
        tisch(bild)                                                  # zuletzt: verdeckt Beine und Körner
        liste.append(bild)
    return liste
