"""Zaubervorstellung auf dem Weihnachtsmarkt: Auf einer kleinen Holzbühne mit lila Sternenvorhang,
Tannengirlande und Lämpchen steht ein Zauberer im schwarzen Umhang mit rotem Futter. Er hält einen
Zylinder, tippt dreimal mit dem Zauberstab auf die Krempe (jedes Mal stieben Funken), greift hinein
und zieht ein rotes Tuch heraus, daran hängt noch ein goldenes – die Tücherkette verpufft in
Sternchen. Er greift noch einmal hinein und zieht an den Ohren ein weißes Kaninchen mit roter
Weihnachtsmütze heraus; es zappelt, wackelt mit der Nase und setzt sich in den Zylinder. Die
Zuschauer (Hinterköpfe vor der Bühne) klatschen, der Zauberer verbeugt sich, das Kaninchen taucht
wieder ab. Die Runde geht ohne Sprung in sich über – 255 Bilder.

Sparsam gezeichnet (29.11.2026): Die Matrix speichert nur 80 KB je Animation, jedes Bild wird
einzeln und spaltenweise komprimiert; teuer ist jede Spalte, die anders ist als ihre Nachbarin,
und jede neue Farbfolge. Darum ein einfarbiger Vorhang ohne Falten, Girlande als gerade Zeile,
Sterne und Lämpchen in denselben Spalten wie die Zuschauerköpfe, Köpfe in nur zwei Farben, der
Arm am Hut waagerecht, Holz in sehr dunklem Braun (leuchtet auf den LEDs sonst orange). Gemessen:
ein Christbaum am Rand kostete 12 KB, sechs bunte statt zweifarbiger Köpfe 8 KB.
"""
import math

from basis import GOLD, GRAU, HAUT, WEISS, Bild, dimmen

NAME = "zauberer"
TITEL = "Der Zauberer und das Kaninchen"
MODELL = "Opus 5.5 hoch"

RUNDE = 255

# ── Farben ─────────────────────────────────────────────────────────
VORHANG = (40, 0, 70)                          # Sternenvorhang, gedämpft (große Fläche)
STERN = (200, 160, 40)
BALKEN = (49, 19, 0)                           # Bühnenholz (wie HELLBRAUN)
BRETT = (58, 26, 4)                            # Bühnenkante
GIRLANDE = (0, 80, 25)
LAMPEN = [(255, 40, 0), (255, 190, 0), (0, 160, 255), (255, 40, 0)]
DUNKEL = (0, 0, 0)                             # Zuschauerraum
UMHANG = (0, 0, 0)
FUTTER = (220, 0, 20)
HEMD = WEISS
FLIEGE = (220, 0, 20)
HAAR = (130, 130, 150)                         # graues Haar
AUGE = (40, 20, 10)
HUT = (0, 0, 0)
KREMPE = (75, 75, 90)                          # damit der schwarze Zylinder Kontur hat
HUTBAND = (200, 0, 20)
STAB = GRAU
SPITZE = WEISS
FELL = (235, 235, 245)                         # Kaninchen, weiß vor dunklem Grund
MUETZE = (230, 0, 15)
BOMMEL = WEISS
NASE = (255, 80, 150)
KAN_AUGE = (0, 0, 0)
TUCH_1, TUCH_2 = (255, 0, 30), (255, 190, 0)

# ── Bühne ──────────────────────────────────────────────────────────
BODEN = 12                                     # Bühnenkante, darunter der Zuschauerraum
# Sterne, Lämpchen und Köpfe stehen in denselben Spalten (jede Spalte, die anders ist als ihre
# Nachbarin, kostet Speicher)
STERNE = [(6, 4), (14, 8), (46, 3), (48, 8), (56, 5)]
STERNE_FUNKELN = [(14, 8, 0), (46, 3, 25)]      # diese zwei funkeln langsam (x, y, Phase)
LAMPEN_X = [4, 16, 46, 58]

# ── Zauberer ───────────────────────────────────────────────────────
ZX = 23                                         # linke Spalte des Zauberers
# Blick nach rechts: g Haar, h Haut, a Auge, R Futter, k Umhang, f Fliege, w Hemd
ZAUBERER = [
    "..ggg..",
    ".ghhah.",
    "..hhhh.",
    ".RkfkR.",
    ".kkwkk.",
    "Rkkwkk.",
    "Rkkkkk.",
    "RRkkkkk",
    "RRkkkkk",
    "..k.k..",
    "..k.k..",
]
VERBEUGT = [
    ".......",
    "...ggg.",
    "..ghhah",
    "...hhhh",
    ".RkfkR.",
    ".kkwkk.",
    "Rkkwkk.",
    "RRkkkkk",
    "RRkkkkk",
    "..k.k..",
    "..k.k..",
]
Z_FARBEN = {"g": HAAR, "h": HAUT, "a": AUGE, "R": FUTTER, "k": UMHANG, "f": FLIEGE, "w": HEMD}
SCHULTER = (ZX + 5, 5)

# Zylinder (Öffnung nach oben), in der linken Hand gehalten
KREMPE_Y = 8
HUT_X = ZX + 10                                 # linke Spalte der Krempe (6 breit), Körper 4 breit
HM = HUT_X + 3                                  # Mitte der Öffnung
HUT_HAND = (HUT_X - 1, 10)

# Zauberstab-Hand: (Bild, Hand x, Hand y, Spitze dx, dy); Spitze None = am Unterarm entlang
REST = (ZX + 7, 6, 0, -3)
OBEN = (ZX + 7, 3, 2, -3)
TIPP = (ZX + 9, 4, 3, 3)                        # Spitze genau über der Krempe


def _k(f, pose):
    return (f, *pose)


def _a(f, x, y):
    return (f, x, y, None, None)


TIPPS = [32, 42, 52]                            # hier berührt die Spitze die Krempe
HAND_WEG = [
    _k(0, REST), _k(20, REST), _k(27, OBEN),
    _k(32, TIPP), _k(36, OBEN), _k(42, TIPP), _k(46, OBEN), _k(52, TIPP), _k(56, OBEN),
    _a(66, HM, 10), _a(72, HM, 10),                                  # greift in den Hut
    _a(82, HM, 5), _a(88, HM, 5),                                    # erstes Tuch: kurz staunen
    _a(100, HM - 1, 1), _a(116, HM - 1, 1),                          # zweites Tuch, schütteln, puff
    _a(126, HM, 10), _a(136, HM, 10),
    _a(156, HM, 0), _a(170, HM, 0),                                  # Kaninchen an den Ohren
    _a(178, HM, 2), _a(182, HM, 2),                                  # setzt es in den Zylinder
    _k(192, REST), _k(RUNDE, REST),
]
WUEHLEN = [(72, 80), (136, 140)]                # Hand wühlt im Hut
SCHUETTELN = (100, 112)
TUECHER = (66, 112)
PUFF = 112                                      # die Tücherkette verpufft
KANINCHEN_HOCH = (136, 182)                     # hängt an der Hand
ZAPPELN = (156, 172)
KANINCHEN_SITZT = (182, 214)
KANINCHEN_AB = (214, 228)
NASE_WACKELT = (158, 214)
VERBEUGEN = (194, 206)
KLATSCHEN = [(104, 120), (160, 212)]

# Kaninchen (vorn): w Fell, r Mütze, o Bommel, a Auge, n Nase; die Hand hält zwischen den Ohren
KANINCHEN = [
    ".w.w...",
    ".w.w...",
    "rrrrrr.",
    "wawaw.r",
    "wwnww.o",
    ".www...",
    ".www...",
    ".w.w...",
]
K_FARBEN = {"w": FELL, "r": MUETZE, "o": BOMMEL, "a": KAN_AUGE, "n": NASE}
K_X = HM - 2                                    # linke Spalte, wenn es im Hut sitzt

# Zuschauer: Mitte x und Mütze (nur zwei Farben, jede kostet)
MUETZE_A, MUETZE_B = (0, 70, 200), (120, 0, 170)
ZUSCHAUER = [(5, MUETZE_A), (15, MUETZE_B), (26, MUETZE_A), (36, MUETZE_B), (47, MUETZE_A),
             (57, MUETZE_B)]


def weich(t):
    return t * t * (3 - 2 * t)


def in_zeit(f, von_bis):
    return von_bis[0] <= f < von_bis[1]


def _spitze(k, x, y):
    if k[3] is not None:
        return k[3], k[4]
    sx, sy = SCHULTER                           # Stab am Unterarm entlang
    d = max(1e-6, math.hypot(sx - x, sy - y))
    return (sx - x) / d * 3, (sy - y) / d * 3


def hand(f):
    """Ort der Zauberstab-Hand und Richtung der Stabspitze."""
    x, y, tx, ty = REST
    for a, b in zip(HAND_WEG, HAND_WEG[1:]):
        if a[0] <= f < b[0]:
            t = weich((f - a[0]) / (b[0] - a[0]))
            x, y = a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t
            ta, tb = _spitze(a, a[1], a[2]), _spitze(b, b[1], b[2])
            tx, ty = ta[0] + (tb[0] - ta[0]) * t, ta[1] + (tb[1] - ta[1]) * t
            break
    if any(in_zeit(f, w) for w in WUEHLEN):
        x += (f // 2) % 2
    if in_zeit(f, SCHUETTELN):
        x += (f // 2) % 2 * 2 - 1
    return round(x), round(y), round(tx), round(ty)


def buehne(bild, f):
    bild.rechteck(0, 0, 64, 1, BALKEN)
    bild.rechteck(0, 1, 64, 1, GIRLANDE)
    bild.rechteck(0, 1, 2, BODEN - 1, BALKEN)                       # Pfosten
    bild.rechteck(62, 1, 2, BODEN - 1, BALKEN)
    for i, x in enumerate(LAMPEN_X):
        bild.setze(x, 1, LAMPEN[i % len(LAMPEN)])
    for x, y in STERNE:
        bild.setze(x, y, STERN)
    for x, y, phase in STERNE_FUNKELN:
        if (f + phase) % 51 < 6:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                bild.setze(x + dx, y + dy, dimmen(STERN, 0.5))
    bild.rechteck(0, BODEN, 64, 1, BRETT)


def stab(bild, f):
    hx, hy, tx, ty = hand(f)
    n = max(abs(tx), abs(ty), 1)
    for i in range(1, n + 1):
        bild.setze(hx + tx * i / n, hy + ty * i / n, SPITZE if i == n else STAB)


def arm(bild, f):
    """Rechter Arm mit Zauberstab (der Stab liegt beim Hineingreifen am Unterarm)."""
    hx, hy, _, _ = hand(f)
    bild.linie(SCHULTER[0], SCHULTER[1], hx, hy, UMHANG)
    stab(bild, f)
    bild.setze(hx, hy, HAUT)


def zylinder(bild):
    bild.rechteck(HUT_X, KREMPE_Y, 6, 1, KREMPE)
    bild.rechteck(HUT_X + 1, KREMPE_Y + 1, 4, 1, HUTBAND)
    bild.rechteck(HUT_X + 1, KREMPE_Y + 2, 4, 2, HUT)
    bild.rechteck(ZX + 7, HUT_HAND[1], HUT_HAND[0] - ZX - 7, 1, UMHANG)  # linker Arm, waagerecht
    bild.setze(*HUT_HAND, HAUT)


def ueber_krempe(bild, x, y, farbe):
    """Was im Zylinder steckt, ist nur oberhalb der Krempe zu sehen."""
    if y < KREMPE_Y:
        bild.setze(x, y, farbe)


def funken(bild, cx, cy, alter, gross=False):
    """Sternchen um die Stabspitze: erst ein heller Punkt, dann ein Kranz, der verblasst."""
    if alter < 0 or alter > 6:
        return
    if alter < 2:
        bild.setze(cx, cy, WEISS)
        for dx, dy in ((1, 0), (-1, 0), (0, -1)):
            bild.setze(cx + dx, cy + dy, GOLD)
        return
    r = 2 + (alter - 2) // 2 + (1 if gross else 0)
    farbe = GOLD if alter < 5 else dimmen(GOLD, 0.5)
    for dx, dy in ((r, 0), (-r, 0), (0, -r), (r - 1, -r + 1), (-r + 1, -r + 1)):
        bild.setze(cx + dx, cy + dy, WEISS if alter < 4 and dy == -r else farbe)


def tuecher(bild, f):
    """Tücherkette: unter der Hand das rote Tuch, daran das goldene, schräg zurück zum Hut."""
    if not in_zeit(f, TUECHER):
        return
    hx, hy, _, _ = hand(f)
    for k, farbe in enumerate((TUCH_1, TUCH_2)):
        y0 = hy + 1 + 3 * k
        x0 = hx - 1 + k
        for dy, zeile in enumerate(("xxx", "xxx", ".x.")):
            for dx, c in enumerate(zeile):
                if c == "x":
                    ueber_krempe(bild, x0 + dx, y0 + dy, farbe)


def puff(bild, f):
    """Die Tücherkette verpufft: ein Kranz aus Sternchen, der sich dreht und verblasst."""
    u = f - PUFF
    if 0 <= u < 10:
        cx, cy = HM - 1, 4
        r = 1 + u // 2
        farbe = WEISS if u < 3 else (GOLD if u < 7 else dimmen(GOLD, 0.5))
        for w in range(8):
            a = w * math.pi / 4 + u * 0.2
            bild.setze(cx + round(r * math.cos(a)), cy + round(r * math.sin(a) * 0.8),
                       farbe if w % 2 == 0 or u >= 5 else TUCH_1)


def kaninchen(bild, f):
    if in_zeit(f, KANINCHEN_HOCH):
        hx, hy, _, _ = hand(f)
        x0, y0 = hx - 2, hy
    elif in_zeit(f, KANINCHEN_SITZT):
        x0, y0 = K_X, 2
    elif in_zeit(f, KANINCHEN_AB):
        u = (f - KANINCHEN_AB[0]) / (KANINCHEN_AB[1] - KANINCHEN_AB[0])
        x0, y0 = K_X, round(2 + 7 * weich(u))
    else:
        return
    zeilen = list(KANINCHEN)
    if in_zeit(f, NASE_WACKELT) and (f // 2) % 2:
        zeilen[4] = "wnnnw.o"                                         # Nase wackelt
    if in_zeit(f, ZAPPELN) and (f // 3) % 2:
        zeilen[7] = "w...w.."                                         # Beine zappeln
    if 196 <= f < 202:
        zeilen[0] = ".w..w.."                                         # ein Ohr zuckt
    if f in (190, 191, 206, 207):
        zeilen[3] = "wwwww.r"                                         # blinzeln
    for dy, zeile in enumerate(zeilen):
        for dx, c in enumerate(zeile):
            if c != ".":
                ueber_krempe(bild, x0 + dx, y0 + dy, K_FARBEN[c])


def zuschauer(bild, f):
    """Hinterköpfe, drei gleiche Spalten; beim Klatschen gehen die Hände über dem Kopf auf und zu."""
    klatscht = any(in_zeit(f, k) for k in KLATSCHEN)
    for i, (x, farbe) in enumerate(ZUSCHAUER):
        bild.rechteck(x - 1, BODEN + 1, 3, 3, farbe)
        if klatscht:
            if ((f + i) // 2) % 2:
                bild.setze(x - 1, BODEN, HAUT)
                bild.setze(x + 1, BODEN, HAUT)
            else:
                bild.setze(x, BODEN, HAUT)


def bilder():
    liste = []
    for f in range(RUNDE):
        bild = Bild(VORHANG)
        buehne(bild, f)
        bild.figur(ZX, 1, VERBEUGT if in_zeit(f, VERBEUGEN) else ZAUBERER, Z_FARBEN)
        tuecher(bild, f)
        kaninchen(bild, f)
        arm(bild, f)
        zylinder(bild)
        for t in TIPPS:
            funken(bild, HM, KREMPE_Y - 1, f - t, gross=t == TIPPS[-1])
        puff(bild, f)
        bild.rechteck(0, BODEN + 1, 64, 3, DUNKEL)
        zuschauer(bild, f)
        liste.append(bild)
    return liste
