"""Der Nussknacker knackt eine Nuss nach der anderen, da wirft ihm die Maus eine rosa Kugel in den Mund, und er kaut verdutzt. Heraus kommt eine Kaugummiblase, größer und größer, bis sie ihm mitten im Gesicht zerplatzt."""
import math

from szene import eff, gestalt, szene
from _buehne import scheibe, weich

NAME = "kaugummi_nuss"
TITEL = "Der Kaugummiknacker"
MODELL = "Opus 5.6"

WAND, TISCH, KANTE = (30, 16, 52), (150, 80, 24), (84, 40, 10)
KISTE, SCHLEIFE = (0, 120, 70), (255, 200, 0)
NUSS, KERN, GUMMI, GLANZ = (190, 110, 40), (255, 225, 160), (255, 70, 170), (255, 200, 230)
F = {"h": (40, 60, 210), "g": (255, 200, 0), "s": (240, 194, 160), "w": (250, 250, 255), "k": (12, 10, 20), "r": (220, 20, 40), "n": (255, 140, 110), "m": (110, 10, 25)}
# das Gesicht des Nussknackers von vorn, 15 breit; der Kiefer kommt einzeln dazu
KOPF = [".hhhhhhhhhhhhh.", ".hhhhhhghhhhhh.", ".hhhhhgggghhhh.", ".ggggggggggggg.", "wsssssssssssssw", "wsssssssssssssw", "wsssssssssssssw", "wssssssnsssssww", "wswwwwwnwwwwwsw", "wwwwwwwwwwwwwww"]
KIEFER = ["wswwwwwwwwwwwsw", ".wwwwwwwwwwwww.", "..wwwwwwwwwww.."]
MAUS, MF = [gestalt("maeuschen", "geht", k)[0] for k in range(2)], {**gestalt("maeuschen")[1], "d": (255, 170, 150)}
CX, KX = 42, 35                                         # Mitte und linke Kante des Nussknackers
W1, W2, W3, FLUG, KAUT, BLASE, PLATZT, ENDE = 14, 48, 84, 12, 98, 126, 186, 240


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, TISCH)
        b.rechteck(0, 15, 64, 1, KANTE)


def offen(f):
    """So weit steht der Mund offen (0 bis 3 Zeilen)."""
    for t in (W1, W2, W3):
        if t - 4 <= f < t + FLUG:
            return min(3, f - t + 5)
    if KAUT <= f < BLASE - 4:
        return (0, 1, 2, 1)[((f - KAUT) // 3) % 4]
    if f >= PLATZT + 20:
        return 1 if (f // 5) % 2 else 2
    return 0


def nussknacker(bild, f):
    m = offen(f)
    bebt = 1 if any(t + FLUG <= f < t + FLUG + 4 and f % 2 for t in (W1, W2)) else 0
    x = KX + bebt
    bild.rechteck(x + 1, 12, 13, 2, F["r"])             # die rote Jacke
    bild.rechteck(x + 7, 12, 1, 2, F["g"])
    bild.rechteck(x + 3, 10, 9, m, F["m"])
    bild.figur(x, 10 + m, KIEFER[: 4 - m], F)
    if m:
        bild.rechteck(x + 1, 10, 1, m, F["w"])
        bild.rechteck(x + 13, 10, 1, m, F["w"])
    bild.figur(x, 0, KOPF, F)
    # Augen: er schielt beim Kauen, staunt über die Blase und kneift beim Platzen zu
    zu = PLATZT <= f < PLATZT + 12 or any(t + FLUG <= f < t + FLUG + 6 for t in (W1, W2)) or f % 71 < 3
    lacht = f >= PLATZT + 20
    gross = BLASE + 14 <= f < PLATZT
    schaut = -1 if f < W3 + FLUG else (-1, 0, 1, 0)[((f - KAUT) // 6) % 4] if f < BLASE else 0
    for ax in (x + 3, x + 9):
        if lacht:
            for dx, dy in ((0, 6), (1, 5), (2, 6)):
                bild.setze(ax + dx, dy, F["k"])
        elif zu:
            bild.rechteck(ax, 6, 3, 1, F["k"])
        else:
            bild.rechteck(ax, 4 if gross else 5, 3, 3 if gross else 2, F["w"])
            bild.rechteck(ax + 1 + schaut, 5, 1, 2, F["k"])


def nuss(bild, x, y, rosa):
    if rosa:
        bild.rechteck(round(x) - 1, round(y) - 1, 3, 3, GUMMI)
        bild.setze(round(x) - 1, round(y) - 1, GLANZ)
    else:
        bild.rechteck(round(x) - 1, round(y) - 1, 3, 3, NUSS)
        bild.setze(round(x), round(y) - 1, KERN)


def maus(bild, f):
    y, k = 9, 0
    for t in (W1, W2, W3):
        if t - 3 <= f < t + 5:                          # mit Schwung
            y -= round(2 * math.sin((f - t + 3) * math.pi / 8))
    if f >= PLATZT + 6:                                 # sie kringelt sich vor Lachen
        y -= round(2.4 * abs(math.sin((f - PLATZT) * 0.3)))
        k = (f // 3) % 2
    elif BLASE + 26 <= f < PLATZT:
        bild.figur(12, y - 5, gestalt("maeuschen", "schreck")[0], MF)
        return
    bild.figur(12, y - 5, MAUS[k], MF)
    for n, t in enumerate((W1, W2, W3)):                # die nächste Kugel hält sie schon bereit
        vorher = (0, W1 + 22, W2 + 22)[n]
        if vorher <= f < t:
            nuss(bild, 21, 6, n == 2)


def extra(bild, f, leer):
    bild.rechteck(9, 10, 15, 4, KISTE)
    bild.rechteck(15, 10, 2, 4, SCHLEIFE)
    maus(bild, f)
    nussknacker(bild, f)
    for n, t in enumerate((W1, W2, W3)):
        u = f - t
        if 0 <= u < FLUG:
            p = u / FLUG
            nuss(bild, 21 + (CX - 21) * p, 6 + 5 * p - 18 * p * (1 - p), n == 2)
        if n < 2 and FLUG <= u < FLUG + 14:             # knack! die Schalen fliegen
            v = u - FLUG
            for i in range(6):
                s = -1 if i % 2 else 1
                sx, sy = CX + s * (3 + v * (0.7 + 0.2 * i)), 9 - (1.2 - 0.2 * i) * v + 0.11 * v * v
                if sy < 14:
                    bild.rechteck(round(sx), round(sy), 2 if i < 2 else 1, 1, NUSS if i % 3 else KERN)
    if BLASE <= f < PLATZT:                             # drei Mal pusten, jedes Mal größer
        r = pusten(f)
        cy = min(10, 13.2 - r)
        scheibe(bild, CX, cy, r, GUMMI)
        if r > 2:
            bild.rechteck(round(CX - r * 0.5), round(cy - r * 0.6), 2, 1, GLANZ)
            bild.setze(round(CX - r * 0.6), round(cy - r * 0.6) + 1, GLANZ)
    elif f >= PLATZT:
        u = f - PLATZT
        if u < 9:                                       # peng
            for i in range(14):
                w = i * math.pi / 7
                bild.rechteck(round(CX + (6 + 1.6 * u) * math.cos(w)), round(8 + (5 + u) * math.sin(w)), 2, 1, GUMMI if i % 2 else GLANZ)
        for x, y, b in ((38, 7, 3), (39, 8, 4), (37, 4, 2), (45, 7, 3), (41, 7, 3), (46, 9, 2), (47, 3, 2), (40, 2, 2), (36, 9, 3)):
            bild.rechteck(x, y, b, 1, GUMMI)            # alles klebt
        for x, t in ((38, 4), (46, 10)):                # und zieht Fäden
            n = min(4, max(0, (u - t) // 6))
            bild.rechteck(x, 9, 1, n, GUMMI)


def pusten(f):
    a, b, c = BLASE + 14, BLASE + 32, PLATZT - 4
    return 0.8 + 1.8 * weich(f, BLASE, a) + 1.9 * weich(f, a + 4, b) + 2.2 * weich(f, b + 5, c)


bilder = szene("kammer", [], [eff("frage", KAUT + 6, 18, 56, 2)], ende=ENDE, hinten=hinten, extra=extra)
