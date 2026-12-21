"""Das Eichhörnchen bekommt seine Nuss nicht auf, es beißt und klopft vergeblich. Da wirft es sie dem großen Nussknacker in den Mund, knack, der Kern fällt ihm genau vor die Pfoten, und der Nussknacker zwinkert ihm zu."""
import math

from szene import eff, szene
from _pfad import pfad

NAME = "nusshelfer"
TITEL = "Der Nusshelfer"
MODELL = "Opus 5.6"

WAND, BODEN, DIELE = (16, 34, 66), (120, 60, 14), (70, 32, 6)
# das Eichhörnchen, 14 breit, Blick nach rechts
SITZT = ["..ooo.........", ".ooooo....o.o.", ".ooooo....ooo.", ".oooo...oooko.", "..ooo...ooooon", "..oooo..oowww.", "...oooooooow..", "...ooooooowa..", "....ooooooww..", "....ooo.ooo..."]
FELL = {"o": (235, 80, 0), "k": (0, 0, 0), "w": (255, 235, 205), "n": (0, 0, 0), "a": (235, 80, 0)}
NUSS, NUSS_D, KERN = (205, 130, 40), (120, 60, 10), (255, 235, 170)
# der Nussknacker von vorn, 13 breit
KNACKER = ["...bbbbbbb...", "...bbbbbbb...", "...ggggggg...", "..whhhhhhhw..", "..whekhkehw..", "..whhhrhhhw..", "..wwwwwwwww..", "..wmmmmmmmw..",
           "...wwwwwww...", "...rrrgrrr...", "..rrrrgrrrr..", ".hrrrrgrrrrh.", "...bbb.bbb..."]
NF = {"b": (30, 60, 200), "g": (255, 200, 0), "w": (245, 245, 255), "h": (225, 175, 145), "e": (255, 255, 255), "k": (10, 10, 30), "r": (225, 20, 30), "m": (120, 20, 30)}
NX = 44                                             # linke Kante des Nussknackers
WEG = [(0, -16, 0), (26, 6, 0), (240, 6, 0)]
BEISST, KLOPFT, SCHAUT, WIRFT, IM_MUND, KNACK, DA, FRISST = 34, 62, 92, 112, 130, 138, 160, 172


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 13, WAND)
        b.rechteck(0, 13, 64, 1, BODEN)
        b.rechteck(0, 14, 64, 2, DIELE)
        b.figur(NX, 0, KNACKER, NF)


def nuss(bild, x, y):
    """Haselnuss 4×4 mit dunkler Kappe, linke obere Ecke bei (x, y)."""
    bild.rechteck(x, y + 1, 4, 2, NUSS)
    bild.rechteck(x + 1, y, 2, 1, NUSS_D)
    bild.rechteck(x, y + 1, 4, 1, NUSS_D)
    bild.rechteck(x, y + 2, 4, 1, NUSS)
    bild.rechteck(x + 1, y + 3, 2, 1, NUSS)


def kern(bild, x, y, breit=4):
    """Der helle Nusskern, 4×3, mit runden Ecken."""
    bild.rechteck(x, y + 1, breit, 1, KERN)
    bild.rechteck(x + (1 if breit > 2 else 0), y, min(2, breit), 3, KERN)


def knacker(bild, f):
    offen = 0
    if SCHAUT + 6 <= f < IM_MUND + 4:
        offen = min(2, (f - SCHAUT - 6) // 2)
    elif KNACK + 14 <= f < KNACK + 22:
        offen = 1
    kopf = 0
    bild.rechteck(NX, 0, 13, 13, WAND)
    zeilen = list(KNACKER)
    zwinkert = FRISST + 6 <= f < FRISST + 18 or FRISST + 34 <= f < FRISST + 46
    if zwinkert:                                    # ein Auge zu
        zeilen[4] = "..whkkhkehw.."
    if KNACK - 2 <= f < KNACK + 8:                  # er beißt mit aller Kraft: beide Augen zu
        zeilen[4] = "..whkkhkkhw.."
    if SCHAUT + 2 <= f < WIRFT + 6:                 # er schaut zum Eichhörnchen
        zeilen[4] = "..whkehkehw.."
    for k, z in enumerate(zeilen):
        dy = 0
        if offen and k >= 7 and k <= 8:
            dy = offen
        if k < 7 or k > 8:
            bild.figur(NX, k + kopf, [z], NF)
    if offen:                                       # der Kiefer klappt nach unten
        bild.rechteck(NX + 2, 7, 9, offen, NF["w"])
        bild.rechteck(NX + 3, 7, 7, offen, (15, 5, 15))
    bild.figur(NX, 7 + offen, zeilen[7:9], NF)


def extra(bild, f, leer):
    knacker(bild, f)
    x = round(pfad(f, WEG)[0])
    laeuft = pfad(f, WEG)[0] != pfad(f + 1, WEG)[0]
    hopst = 0
    if laeuft:
        hopst = round(1.6 * abs(math.sin(f * 0.36)))
    zeilen = list(SITZT)
    ruckt = 0
    if BEISST <= f < KLOPFT - 6:                    # es beißt, dass es zittert
        ruckt = (f // 2) % 2
        zeilen[3] = ".oooo...oookk."
    if WIRFT - 6 <= f < WIRFT:                      # holt aus
        ruckt = -1
    if f >= FRISST + 40:                            # satt: es hüpft vor Freude
        hopst = round(2 * abs(math.sin((f - FRISST - 40) * 0.26)))
    bild.figur(x + ruckt, 3 - hopst, zeilen, FELL)
    # die Nuss
    if f < BEISST:
        nuss(bild, x + 11, 8 - hopst)
    elif f < KLOPFT - 6:
        nuss(bild, x + 13, 7)
        if (f // 3) % 3 == 0:
            for dx, dy in ((18, 5), (19, 7), (18, 10)):
                bild.setze(x + dx, dy, (255, 255, 255))
    elif f < SCHAUT:                                # es klopft sie dreimal auf den Boden
        u = (f - KLOPFT) % 10 if f >= KLOPFT else 0
        ny = 9 if 4 <= u < 6 else 5 if u < 4 else 7
        nuss(bild, x + 13, ny)
        if 4 <= u < 7 and f >= KLOPFT:
            for dx, dy in ((12, 11), (18, 11), (19, 9)):
                bild.setze(x + dx, dy, (255, 210, 0))
    elif f < WIRFT:
        nuss(bild, x + 13 + (-1 if f >= WIRFT - 6 else 0), 7 + (1 if f >= WIRFT - 6 else 0))
    elif f < IM_MUND:                               # im hohen Bogen in den Mund
        p = (f - WIRFT) / (IM_MUND - WIRFT)
        nuss(bild, round(x + 13 + (NX + 5 - x - 13) * p), round(7 - 1 * p - 24 * p * (1 - p)))
    elif f < IM_MUND + 5:
        nuss(bild, NX + 5, 6)
    if KNACK <= f < KNACK + 5:                      # knack
        for k in range(10):
            w = k * math.pi / 5
            r = 4 + (f - KNACK)
            bild.setze(NX + 6 + r * 1.3 * math.cos(w), 7 + r * 0.8 * math.sin(w), (255, 255, 255) if k % 2 else (255, 210, 0))
    if KNACK + 2 <= f < KNACK + 20:                 # die Schalen fliegen nach rechts und links
        p = (f - KNACK - 2) / 18
        for sx in (-1, 1):
            bild.rechteck(round(NX + 6 + sx * (4 + 7 * p)), round(7 + 5 * p * p - 6 * p * (1 - p)), 2, 1, NUSS)
    ziel = x + 14
    if KNACK + 14 <= f < DA + 4:                    # der Kern fliegt zurück
        p = min(1, (f - KNACK - 14) / (DA + 4 - KNACK - 14))
        kern(bild, round(NX + 5 + (ziel - NX - 5) * p), round(7 + 3 * p - 20 * p * (1 - p)))
    elif f >= DA + 4:
        if f < FRISST:
            kern(bild, ziel, 10)
        elif f < FRISST + 38:                       # Biss für Biss
            wippt = (f // 5) % 2
            kern(bild, x + 13, 7 - wippt, 4 - (f - FRISST) // 13)
            if wippt:
                bild.setze(x + 15, 12, KERN)
                bild.setze(x + 12, 12, KERN)


bilder = szene("kammer", [],
    [eff("frage", SCHAUT - 6, 16, 26, 1), eff("herz", FRISST + 18, 40, 30, 5)],
    ende=240, hinten=hinten, extra=extra)
