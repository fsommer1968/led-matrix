"""Die Maus sitzt am Heiligen Abend ganz allein, da verliert der kleine Engel im Vorbeifliegen eine goldene Feder, sie malt damit einen Käse, und er wird echt, dann einen Christbaum, und er leuchtet. Zuletzt malt sie eine zweite Maus, und die gibt ihr die Pfote."""
import math

from szene import szene
from _buehne import huepft, weich
from _gestalten import MAUS, maus
from _raffen import gerafft
from _stell import stell, zimmer

NAME = "engelsfeder"
TITEL = "Die Engelsfeder"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (24, 30, 96), (160, 92, 54), (92, 50, 30)
GOLD, GOLD_H = (255, 210, 70), (255, 248, 200)
KAESE = ["......gg", "....gggg", "..gggogg", "gggggggg", "gogggogg", "gggggggg"]
BAUM = [".....y.....", "....yyy....", ".....g.....", "....ggg....", "...gggrg...", "....ggg....", "...gbggg...", "..ggggggg..", "...gggyg...", "..grggggg..", ".ggggggbgg.", ".....d....."]
FARBEN = {"g": None, "o": (225, 150, 20), "y": (255, 225, 80), "r": (255, 60, 70), "b": (90, 180, 255), "d": (150, 90, 50)}
KX, BX, MX = 22, 40, 56                                 # Käse, Baum, zweite Maus (Mitten)
ENGEL, NIMMT, ENDE = 22, 62, 254
# (Beginn, Ende, Mitte, Breite): so lange malt sie an jedem Bild
MALT = ((72, 92), (106, 136), (150, 172))
LEBT = 180


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=BODEN, dunkel=BODEN_D)


def rand(zeilen):
    """Umriss eines Musters als Liste von Punkten, der Reihe nach um die Mitte herum."""
    p = []
    h, b = len(zeilen), max(map(len, zeilen))
    voll = lambda x, y: 0 <= y < h and 0 <= x < len(zeilen[y]) and zeilen[y][x] != "."
    for y in range(h):
        for x in range(b):
            if voll(x, y) and not all(voll(x + dx, y + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                p.append((x, y))
    return sorted(p, key=lambda q: math.atan2(q[1] - h / 2 + 0.5, q[0] - b / 2 + 0.5))


def gemalt(bild, f, zeilen, farben, cx, t0, t1):
    """Erst wächst der goldene Umriss, dann wird das Bild echt. Liefert den Ort der Federspitze."""
    x0, y0 = round(cx - len(zeilen[0]) / 2), 14 - len(zeilen)
    p = rand(zeilen)
    n = round(len(p) * min(1, max(0, (f - t0) / (t1 - t0))))
    if f < t1 + 4:
        for x, y in p[:n]:
            bild.setze(x0 + x, y0 + y, GOLD)
    else:
        bild.figur(x0, y0, zeilen, farben)
        if f < t1 + 12:                                 # es glitzert
            for k in range(6):
                w = k * math.pi / 3 + f * 0.2
                bild.setze(cx + (5 + (f - t1) * 0.4) * math.cos(w), y0 + len(zeilen) / 2 + 5 * math.sin(w), GOLD_H)
    x, y = p[min(len(p) - 1, max(0, n - 1))]
    return x0 + x, y0 + y


def feder(bild, x, y, schraeg=1):
    """Goldene Feder: Spitze unten bei (x, y)."""
    x, y = round(x), round(y)
    for k in range(5):
        bild.setze(x + schraeg * (k // 2), y - k, GOLD if k else (255, 255, 255))
        if k > 1:
            bild.setze(x + schraeg * (k // 2 + 1), y - k, GOLD_H)


def extra(bild, f, leer):
    spitze = None
    # die Bilder
    if f >= MALT[1][0]:
        spitze = gemalt(bild, f, BAUM, {**FARBEN, "g": (0, 150, 62)}, BX, *MALT[1])
        if f > MALT[1][1] + 4:                          # die Lichter blinken
            for k, (dx, dy) in enumerate(((1, 4), (-1, 6), (1, 8), (-2, 9), (2, 10))):
                if (f // 8 + k) % 3 == 0:
                    bild.setze(BX - 1 + dx, 2 + dy, (255, 255, 230))
    if f >= MALT[0][0]:
        s = gemalt(bild, f, KAESE, {**FARBEN, "g": (255, 215, 60)}, KX, *MALT[0])
        spitze = spitze or s
    if MALT[2][0] <= f < LEBT:
        z = [r[::-1] for r in MAUS]
        spitze = gemalt(bild, f, z, {"a": GOLD, "b": GOLD, "k": GOLD}, MX, MALT[2][0], MALT[2][1] + 40)
        n = weich(f, *MALT[2])
        for y, r in enumerate(z):                       # Umriss füllt sich
            for x, c in enumerate(r):
                if c != "." and x + y * 6 < 30 * n:
                    bild.setze(MX - 3 + x, 9 + y, GOLD)
    if f >= LEBT:                                       # die zweite Maus lebt und kommt näher
        x = MX - 3 * weich(f, LEBT + 14, LEBT + 26)
        froh = f > LEBT + 30
        if f < LEBT + 12:
            for k in range(8):
                w = k * math.pi / 4
                bild.setze(MX + (2 + (f - LEBT) * 0.6) * math.cos(w), 10 + (2 + (f - LEBT) * 0.5) * math.sin(w), GOLD_H)
        maus(bild, x, 13 - (huepft(f, 2, 8) if froh else 0), f, links=True, schal=(255, 80, 110), versatz=12)
    # der Engel fliegt vorbei
    if f < ENGEL + 30:
        x = 72 - 2.2 * (f - 4)
        stell(bild, "engel", x, 7 + math.sin(f * 0.4), haltung="steht" if (f // 4) % 2 else "singt", links=True)
    # die Feder fällt und schaukelt
    if ENGEL <= f < NIMMT:
        p = (f - ENGEL) / (NIMMT - ENGEL)
        feder(bild, 32 - 15 * p + 3 * math.sin(p * 9), 7 + 5 * p, 1 if math.sin(p * 9) > 0 else -1)
    # die Maus
    z0 = 10
    ort = ((NIMMT - 10, z0), (NIMMT, 13), (MALT[0][0], 13), (MALT[0][1] + 6, 13), (MALT[1][0], 30), (MALT[1][1] + 6, 30), (MALT[2][0], 49), (400, 49))
    x = ort[0][1]
    laeuft = False
    for (t0, a), (t1, b) in zip(ort, ort[1:]):
        if t0 <= f < t1:
            x, laeuft = a + (b - a) * (f - t0) / (t1 - t0), a != b
    if f >= MALT[2][0]:
        x = 49 - 1 * weich(f, LEBT, LEBT + 10)
    froh = f > LEBT + 30
    hopp = huepft(f + 4, 2, 8) if froh else (f // 3) % 2 if laeuft else 0
    maus(bild, x, 13 - hopp, f, zu_=8 < f < ENGEL - 2 and (f // 6) % 3 == 0)
    if 6 < f < ENGEL + 4:                               # eine Träne
        bild.setze(x + 2, 11 + (f % 9) // 4, (150, 220, 255))
    if f >= NIMMT and f < LEBT:                         # sie hält die Feder
        malt = any(a <= f < b for a, b in MALT)
        if malt and spitze:
            feder(bild, spitze[0], spitze[1] - 1)
        else:
            feder(bild, x + 4, 11 - hopp)
    if f >= LEBT + 34:                                  # ein Herz zwischen den beiden
        u = min(2, (f - LEBT - 34) // 6)
        for dx, dy in ((0, 0), (2, 0), (0, 1), (1, 1), (2, 1), (1, 2)):
            bild.setze(50 + dx, 4 - u + dy, (255, 40, 90))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 236)
