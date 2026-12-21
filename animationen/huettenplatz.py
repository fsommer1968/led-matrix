"""Beim ersten Knall verkriecht sich der Hund in seine Hütte, und nur noch seine Augen leuchten heraus. Dann schlüpft auch die erschrockene Katze zu ihm hinein, und zusammen trauen sich beide, die Köpfe herauszustrecken und dem Feuerwerk zuzuschauen."""
import math

from szene import eff, gestalt, szene
from _pfad import pfad
from basis import mischen

NAME = "huettenplatz"
TITEL = "Platz in der Hütte"
MODELL = "Opus 5.6"

HIMMEL, KANTE, SCHNEE, WAND, BRETT, INNEN, KNOCHEN = (4, 6, 30), (240, 245, 255), (185, 200, 235), (165, 20, 20), (110, 10, 14), (10, 6, 16), (255, 235, 190)
HF = dict(gestalt("hund")[1], b=(120, 60, 15))
KF = gestalt("katze")[1]
HUND = [gestalt("hund", "geht", k)[0] for k in range(2)]
HUND_STEHT, _ = gestalt("hund", "steht")
KATZE = [gestalt("katze", "geht", k)[0] for k in range(2)]
SPRUNG, _ = gestalt("katze", "springt")
# die beiden von vorn in der Tür
HUNDEKOPF = [".aaaaa.", "baaaaab", "bakakab", "baanaab", ".aaaaa.", ".aaaaa.", "aa.a.aa"]
KATZENKOPF = ["c.....c", "cc...cc", "ccccccc", "cgcccgc", "cccpccc", ".ccccc.", "cc.c.cc"]
VORN = {"a": HF["a"], "b": HF["b"], "k": (0, 0, 0), "n": (60, 40, 40), "c": KF["c"], "g": (0, 170, 60), "p": (255, 60, 140)}
T0, T1 = 42, 57                                     # die Tür: erste und letzte Spalte
STEIGT = 12
# Raketen: Start, x, y, Farbe
RAKETEN = ((16, 6, 4, (255, 0, 160)), (64, 9, 4, (0, 200, 255)), (102, 28, 3, (255, 200, 0)), (138, 12, 4, (0, 230, 80)),
           (176, 26, 4, (190, 90, 255)), (192, 9, 4, (255, 60, 20)), (208, 27, 4, (0, 200, 255)))
KNALL = [t + STEIGT for t, *_ in RAKETEN]
REIN, DRIN, KATZE_KOMMT, SATZ, KATZE_DRIN, RAUS, DA = 38, 52, 82, KNALL[2] + 4, KNALL[2] + 16, 162, 172


def huette(b, tuer=True):
    for k, halb in enumerate((4, 6, 8, 10, 12)):    # Giebel mit Schnee auf dem Dach
        b.rechteck(50 - halb, k, 2 * halb, 1, WAND)
        b.rechteck(50 - halb - 1, k, 3, 1, KANTE)
        b.rechteck(50 + halb - 2, k, 3, 1, KANTE)
    b.rechteck(45, 0, 10, 1, KANTE)
    b.rechteck(39, 5, 22, 8, WAND)
    b.rechteck(39, 9, 22, 1, BRETT)
    b.rechteck(47, 2, 1, 1, KNOCHEN)                # ein Knochen als Schild
    b.rechteck(47, 4, 1, 1, KNOCHEN)
    b.rechteck(52, 2, 1, 1, KNOCHEN)
    b.rechteck(52, 4, 1, 1, KNOCHEN)
    b.rechteck(47, 3, 6, 1, KNOCHEN)
    b.rechteck(T0, 6, T1 - T0 + 1, 7, INNEN)


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, HIMMEL)
        b.rechteck(0, 13, 64, 1, KANTE)
        b.rechteck(0, 14, 64, 2, SCHNEE)
        huette(b)


def rakete(bild, f, t, x, y):
    u = f - t
    if 0 <= u < STEIGT:
        ry = 11 - (11 - y) * u / STEIGT
        bild.setze(x, ry, (255, 255, 255))
        bild.setze(x, ry + 1, (255, 150, 0))


def bluete(bild, f, t, x, y, farbe):
    """Ein Kranz aus acht Strahlen, der aufgeht und verglüht."""
    u = f - t
    if 0 <= u < 26:
        c = mischen((0, 0, 0), farbe, 1 if u < 15 else 0.5 if u < 21 else 0.25)
        rad = min(4, 1 + u * 0.6)
        for k in range(8):
            w = k * math.pi / 4
            bild.setze(x + rad * math.cos(w), y + rad * math.sin(w), c)
            if u > 4:
                bild.setze(x + (rad - 2) * math.cos(w), y + (rad - 2) * math.sin(w), c)
        if u < 10:
            bild.setze(x, y, (255, 255, 255))


def augen(bild, x, y, farbe, zu):
    """Zwei leuchtende Augen im Dunkeln."""
    for dx in (0, 3):
        if zu:
            bild.rechteck(x + dx, y + 1, 2, 1, mischen((0, 0, 0), farbe, 0.45))
        else:
            bild.rechteck(x + dx, y, 2, 2, farbe)


def hinein(bild, x, y, zeilen, farben, dunkel):
    """Figur in der Tür: je weiter drinnen, desto dunkler; außerhalb der Tür nichts mehr."""
    for dy, z in enumerate(zeilen):
        for dx, c in enumerate(z):
            if c != "." and T0 <= x + dx <= T1:
                bild.setze(x + dx, y + dy, mischen(farben[c], INNEN, dunkel))


def extra(bild, f, leer):
    for t, x, y, farbe in RAKETEN:
        rakete(bild, f, t, x, y)
        bluete(bild, f, t + STEIGT, x, y, farbe)
    knallt = any(k - 1 <= f < k + 12 for k in KNALL)
    # der Hund
    if f < REIN:
        hopst = 1 if KNALL[0] <= f < KNALL[0] + 3 else 0
        bild.figur(14, 7 - hopst, HUND_STEHT if (f // 4) % 2 else HUND[1][:5] + [HUND_STEHT[5]], HF)
    elif f < DRIN:
        x = round(14 + 30 * (f - REIN) / (DRIN - REIN))
        bild.figur(x, 7 - (f // 2) % 2, HUND[(f // 2) % 2], HF)
    elif f < DRIN + 8:
        hinein(bild, 44, 7, HUND_STEHT, HF, min(1, (f - DRIN + 2) / 8))
    # im Dunkeln leuchten nur die Augen; der Hund rückt für die Katze nach rechts
    zu = knallt or DRIN + 34 <= f < DRIN + 37
    zittert = (f // 2) % 2 if knallt else 0
    if DRIN + 6 <= f < RAUS:
        augen(bild, (47 if f < SATZ else min(51, 47 + (f - SATZ) // 2)) + zittert, 8, (255, 250, 220), zu)
    if KATZE_DRIN + 8 <= f < RAUS:
        augen(bild, 44 - zittert, 8, (90, 255, 110), zu)
    # die Katze
    if KATZE_KOMMT <= f < SATZ:
        x = round(pfad(f, [(KATZE_KOMMT, -13, 0), (KNALL[2], 9, 0), (SATZ, 9, 0)])[0])
        bild.figur(x, 5 - (2 if KNALL[2] <= f else 0), KATZE[(f // 4) % 2 if f < KNALL[2] else 1], KF)
    elif SATZ <= f < KATZE_DRIN:
        p = (f - SATZ) / (KATZE_DRIN - SATZ)
        bild.figur(round(9 + 35 * p), 8, SPRUNG, KF)
    elif KATZE_DRIN <= f < KATZE_DRIN + 8:
        hinein(bild, 44, 8, SPRUNG, KF, min(1, (f - KATZE_DRIN + 2) / 8))
    # zusammen trauen sie sich heraus
    if f >= RAUS:
        dunkel = max(0, 0.75 - 0.75 * (f - RAUS) / (DA - RAUS))
        kopf = list(HUNDEKOPF)
        if f >= KNALL[4] and (f // 6) % 2:          # er hechelt vergnügt
            kopf[4] = ".aapaa."
        hinein(bild, 43, 6, KATZENKOPF, VORN, dunkel)
        hinein(bild, 50, 6, kopf, VORN, dunkel)


bilder = szene("kammer", [],
    [eff("ausruf", KNALL[0], 10, 20, 1), eff("ausruf", KNALL[2], 6, 14, 0), eff("herz", KNALL[4] + 14, 34, 34, 8)],
    ende=240, hinten=hinten, extra=extra)
