"""Der kleine Engel bläst in die große Posaune, doch es kommt kein Ton. Er pustet mit dicken Backen, und heraus purzeln erst eine Socke, dann ein Keks und zuletzt eine verschlafene Maus, und jetzt klingt sie wunderbar."""
from szene import eff, szene
from _buehne import scheibe, weich
from _stell import stell

NAME = "posaunenmaus"
TITEL = "Die Maus in der Posaune"
MODELL = "Opus 5.6"

HIMMEL, WOLKE, WOLKE_D = (22, 36, 120), (232, 238, 255), (150, 168, 222)
GOLD, GOLD_H, GOLD_D = (255, 190, 40), (255, 235, 140), (200, 125, 20)
E = {"g": (255, 215, 70), "h": (250, 208, 175), "k": (20, 20, 40), "w": (255, 255, 255), "b": (165, 215, 255), "r": (255, 120, 120)}
ENGEL = [
    "..gggggg...",
    ".gggggggg..",
    ".gghhhhhh..",
    ".gghhkhhkh.",
    ".gghhhhhhh.",
    "..ghhhhhh..",
    "b..hhhhh...",
    "bb.wwwww...",
    "bbbwwwwww..",
    ".bbwwwwww..",
    "..wwwwwww..",
    "..wwwwwwww.",
]
EX, EY = 3, 2
RY = 7                                                  # Achse der Posaune
PUSTE = [(16, 40), (62, 84), (106, 132)]                # Backen auf (Anfang, Knall)
DINGE = ["socke", "keks", "maus"]
ORTE = [51, 60, 52]
WACH, KLINGT, ENDE = 150, 162, 216
FARBEN = [(255, 90, 110), (255, 220, 70), (110, 235, 140), (120, 200, 255), (255, 140, 230)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, HIMMEL)
        b.rechteck(0, 14, 64, 1, WOLKE)
        b.rechteck(0, 15, 64, 1, WOLKE_D)
        for x, w in ((0, 14), (24, 9), (44, 8)):
            b.rechteck(x, 13, w, 1, WOLKE)


def backen(f):
    """0 bis 1: wie dick die Backen sind."""
    for a, b in PUSTE:
        if a <= f < b:
            return (f - a) / (b - a)
    if f >= KLINGT:
        return 0.55 + (0.2 if (f // 6) % 2 else 0)
    return 0


def posaune(bild, f):
    klingt = f >= KLINGT and (f // 6) % 2
    bild.rechteck(14, RY, 26, 2, GOLD)
    bild.rechteck(14, RY, 26, 1, GOLD_H)
    bild.rechteck(13, RY - 1, 1, 4, GOLD_H)             # Mundstück
    # der Zug: ein zweiter Bügel darunter
    bild.rechteck(18, RY + 4, 14, 1, GOLD_D)
    bild.rechteck(18, RY + 2, 1, 2, GOLD_D)
    bild.rechteck(32, RY + 2, 1, 3, GOLD_D)
    for k, h in enumerate((1, 1, 2, 2, 3, 4, 5)):       # der Trichter
        h += 1 if klingt and k > 4 else 0
        bild.rechteck(38 + k, RY - h, 1, 2 * h + 2, GOLD if k < 6 else GOLD_H)
        bild.setze(38 + k, RY + h + 1, GOLD_D)
    for n, (a, b) in enumerate(PUSTE):                  # etwas wandert dick durch das Rohr
        if a + 6 <= f < b:
            p = (f - a - 6) / (b - a - 6)
            x = round(16 + 22 * p)
            bild.rechteck(x, RY - 1, 5, 4, GOLD)
            bild.rechteck(x + 1, RY - 2, 3, 6, GOLD)
            bild.rechteck(x + 1, RY - 2, 3, 1, GOLD_H)


def ding(bild, art, x, y, f):
    x, y = round(x), round(y)
    if art == "socke":
        bild.figur(x - 2, y - 5, ["www..", "rrr..", "www..", "rrrr.", "wwwww", ".rrrr"], {"w": (255, 255, 255), "r": (230, 40, 60)})
    elif art == "keks":                                 # ein Stern mit Zuckerguss
        bild.figur(x - 2, y - 4, ["..k..", "kkwkk", ".kwk.", ".kkk.", "kk.kk"], {"k": (240, 170, 80), "w": (255, 255, 255)})
    else:
        wach = f >= WACH
        huepft = 1 if f >= KLINGT and (f // 6) % 2 else 0
        stell(bild, "maeuschen", x, y - huepft, "steht", 0, True)
        if not wach:                                    # noch ganz verschlafen
            bild.setze(x - 2, y - 3, (150, 150, 165))
        # Schlafmütze
        bild.rechteck(x - 2, y - 6 - huepft, 4, 1, (255, 255, 255))
        bild.rechteck(x - 1, y - 7 - huepft, 3, 1, (70, 130, 255))
        bild.rechteck(x + 1, y - 8 - huepft, 2, 1, (70, 130, 255))
        bild.setze(x + 3, y - 7 - huepft, (255, 255, 255))


def dinge(bild, f):
    for n, (a, t) in enumerate(PUSTE):
        if f < t:
            continue
        p = min(1, (f - t) / 14)
        x = 46 + (ORTE[n] - 46) * p
        y = 9 + 4 * p - 16 * p * (1 - p)
        if n < 2 and f >= PUSTE[2][1]:                  # rückt für die Maus zur Seite
            x = ORTE[n] + (8 if n == 0 else 0) * weich(f, PUSTE[2][1], PUSTE[2][1] + 8)
            if n == 0:
                y = 13
        if n == 0 and f >= PUSTE[2][1] + 8:
            continue                                    # die Socke liegt nun unter dem Keks
        ding(bild, DINGE[n], x, y, f)


def engel(bild, f):
    b = backen(f)
    dy = 1 if f >= KLINGT and (f // 6) % 2 else 0
    if (f // 5) % 2:
        fl = ["b", "bb", "bbb", ".bb"]
    bild.figur(EX, EY, ENGEL, E)
    bild.rechteck(EX + 2, EY - 2 - (f // 10) % 2, 6, 1, (255, 240, 150))   # Heiligenschein
    if b > 0:
        rot = (255, round(190 - 90 * b), round(160 - 60 * b))
        r = 1.2 + 1.5 * b
        scheibe(bild, EX + 7, EY + 5, r, rot)
        if b > 0.35:                                    # die Augen kneift er zu
            bild.rechteck(EX + 4, EY + 3, 5, 1, E["h"])
            bild.rechteck(EX + 4, EY + 3, 2, 1, (150, 90, 60))
            bild.rechteck(EX + 7, EY + 3, 2, 1, (150, 90, 60))
    bild.rechteck(EX + 7, EY + 8, 5, 1, E["w"])         # Arm zur Posaune
    bild.rechteck(EX + 12, EY + 7, 2, 2, E["h"])


def extra(bild, f, leer):
    posaune(bild, f)
    dinge(bild, f)
    engel(bild, f)
    if f >= KLINGT:                                     # endlich: bunte Töne
        for n in range(4):
            u = (f - KLINGT - 9 * n) % 36
            if f - KLINGT >= 9 * n and u < 26:
                x, y = 46 + u * 0.7, 5 - u * 0.1 - (2 if n % 2 else 0)
                c = FARBEN[(n + (f - KLINGT - 9 * n) // 36) % 5]
                bild.rechteck(round(x), round(y) - 2, 1, 4, c)
                bild.rechteck(round(x) - 1, round(y) + 1, 2, 1, c)
                bild.rechteck(round(x) + 1, round(y) - 2, 1, 1, c)


bilder = szene("kammer", [], [eff("frage", 2, 12, 20, 1), eff("frage", PUSTE[0][1] + 6, 15, 24, 1), eff("frage", PUSTE[1][1] + 6, 15, 24, 1), eff("ausruf", PUSTE[2][1] + 4, 14, 24, 1)], ende=ENDE, hinten=hinten, extra=extra)
