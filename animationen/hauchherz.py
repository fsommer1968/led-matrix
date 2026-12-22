"""Das Kind haucht in der warmen Stube an die kalte Fensterscheibe und malt ein halbes Herz in den Hauch. Der Schneemann draußen im Garten malt mit seinem Zweigarm die andere Hälfte dazu."""
import math

from szene import eff, szene
from _buehne import scheibe, weich

NAME = "hauchherz"
TITEL = "Das Hauchherz"
MODELL = "Opus 5.6"

WAND, RAHMEN, NACHT, SCHNEE, SCHATTEN = (92, 30, 24), (190, 110, 30), (10, 22, 84), (225, 232, 250), (120, 136, 192)
HAUCH, HERZ = (120, 150, 205), (255, 20, 60)
KF = {"h": (130, 66, 20), "s": (240, 194, 160), "k": (16, 10, 20), "n": (255, 130, 110), "p": (0, 170, 90), "q": (0, 120, 60), "m": (190, 30, 40)}
# das Kind steht links in der Stube, Blick nach rechts zum Fenster
KIND = {"da": ["..hhhhh..", ".hhhhhhh.", ".hhhsssss", ".hhsskss.", ".hhssssss", "..hsssms.", "...ssss..", ".pppppp..", "pppppppp.", "pppppppp.", "pppppppp.", "qqqqqqqq."],
        "haucht": ["..hhhhh..", ".hhhhhhh.", ".hhhsssss", ".hhskkss.", ".hhssssss", "..hsnssmm", "...sssmm.", ".pppppp..", "pppppppp.", "pppppppp.", "pppppppp.", "qqqqqqqq."],
        "froh": ["..hhhhh..", ".hhhhhhh.", ".hhhsssss", ".hhskkss.", ".hhssssss", "..hsnsmm.", "...ssss..", ".pppppp..", "pppppppp.", "pppppppp.", "pppppppp.", "qqqqqqqq."]}
SF = {"w": (252, 253, 255), "k": (10, 10, 22), "o": (255, 105, 0), "z": (90, 60, 160), "g": (255, 200, 0), "r": (255, 60, 80)}
MANN = {"da": ["..zzzzz..", "..ggggg..", "zzzzzzzzz", ".wwwwwww.", "wwkwwkwww", "wwkwwkwww", "ooowwwwww", "wwwwwwwww", ".wwkkkww."],
        "froh": ["..zzzzz..", "..ggggg..", "zzzzzzzzz", ".wwwwwww.", "wwwwwwwww", "wkkwkkwww", "ooowwwwww", "wkwwwkwww", ".wkkkwww."]}
AST = (180, 100, 34)
CX, CY = 31, 6                                          # Mitte des Herzens auf der Scheibe
# die beiden Hälften als Fingerspur, oben in der Kerbe beginnend
LINKS = ((0, -2), (-1, -3), (-2, -4), (-3, -4), (-4, -3), (-4, -2), (-4, -1), (-3, 0), (-3, 1), (-2, 2), (-1, 3), (0, 4))
RECHTS = tuple((-x, y) for x, y in LINKS)
HAUCHT, HAUCHT2, MALT, HALB, KOMMT, DA, MALT2, GANZ, LEUCHTET, ENDE = 14, 36, 58, 94, 104, 130, 138, 174, 182, 236


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, WAND)
        b.rechteck(20, 0, 44, 16, RAHMEN)
        b.rechteck(22, 0, 42, 14, NACHT)
        b.rechteck(22, 12, 42, 1, SCHNEE)
        b.rechteck(22, 13, 42, 1, SCHATTEN)
    # leise fällt draußen Schnee
    for k in range(2):
        y = (f * 0.16 + k * 6.4) % 13
        if y < 12:
            bild.setze(43 + k * 17 + round(math.sin(f * 0.08 + k)), y, SCHNEE)


def spur(bild, punkte, p):
    """Die Fingerspur bis zum Anteil p; gibt den Ort der Fingerspitze zurück."""
    n = max(1, round(len(punkte) * p))
    for x, y in punkte[:n]:
        bild.setze(CX + x, CY + y, HERZ)
    x, y = punkte[n - 1]
    return CX + x, CY + y


def schneemann(bild, f):
    if f < KOMMT:
        x = 50
    else:
        x = 50 - 8 * weich(f, KOMMT, DA)                # neugierig rutscht er näher
    x = round(x)
    froh = f >= GANZ
    hopp = 1 if froh and (f // 6) % 2 else 0
    huepft = 1 if KOMMT <= f < DA and (f // 4) % 2 else 0
    y = 1 - hopp - huepft
    bild.rechteck(x - 1, 10 - huepft, 11, 3 + huepft, SF["w"])
    bild.rechteck(x, 9 - huepft - 0, 9, 2, SF["r"])
    bild.setze(x + 3, 12, SF["k"])
    bild.figur(x, y, MANN["froh" if froh else "da"], SF)
    return x


def extra(bild, f, leer):
    # der Hauch auf der Scheibe
    r = 0
    if f >= HAUCHT + 6:
        r = 3.2 * weich(f, HAUCHT + 6, HAUCHT2 - 2) + 2.4 * weich(f, HAUCHT2 + 6, MALT)
        if r > 0.6:
            scheibe(bild, CX, CY, r, HAUCH)
    x = schneemann(bild, f)
    # beide malen
    kind_hand = None
    if f >= MALT:
        ort = spur(bild, LINKS, min(1, (f - MALT) / (HALB - MALT)))
        if f < HALB:
            kind_hand = ort
    if f >= MALT2:
        ort = spur(bild, RECHTS, min(1, (f - MALT2) / (GANZ - MALT2)))
        if f < GANZ:                                    # der Zweigarm reicht bis an die Scheibe
            bild.linie(x, 10, ort[0] + 1, ort[1], AST)
            bild.setze(ort[0] + 1, ort[1] - 1, AST)
    if f >= LEUCHTET and (f // 9) % 2:                  # das Herz pocht
        for zeile, h in ((-3, (2, 3)), (-2, None), (-1, None), (0, None), (1, None), (2, None)):
            for dx in range(-4, 5):
                innen = {-3: (-3, -2, 2, 3), -2: (-3, -2, -1, 1, 2, 3), -1: range(-3, 4), 0: range(-2, 3), 1: range(-2, 3), 2: range(-1, 2)}[zeile]
                if dx in innen:
                    bild.setze(CX + dx, CY + zeile, (255, 110, 140))
        bild.setze(CX, CY + 3, (255, 110, 140))
    # das Kind
    haucht = HAUCHT <= f < HAUCHT + 16 or HAUCHT2 <= f < HAUCHT2 + 18
    froh = f >= GANZ
    vor = 2 if haucht else 0
    hopp = 1 if froh and (f // 6) % 2 else 0
    art = "haucht" if haucht else "froh" if froh else "da"
    kx = 7 + vor
    bild.figur(kx, 4 - hopp, KIND[art], KF)
    bild.rechteck(kx, 15, 8, 1, KF["q"])
    if kind_hand:
        for d in (0, 1):
            bild.linie(kx + 6, 12 + d, kind_hand[0] - 2, kind_hand[1] + 1 + d, KF["p"])
        bild.setze(kind_hand[0] - 1, kind_hand[1] + 1, KF["s"])
        bild.setze(kind_hand[0] - 1, kind_hand[1], KF["s"])
    elif froh:
        for d in (0, 1):
            bild.linie(kx + 6, 12 - hopp + d, kx + 9, 9 - hopp + d, KF["p"])
        bild.rechteck(kx + 10, 7 - hopp, 1, 2, KF["s"])
    if haucht:                                          # der warme Atem
        u = f - (HAUCHT if f < HAUCHT2 else HAUCHT2)
        for k in range(5):
            v = (u + k * 2) % 9
            if u > 2:
                bild.setze(kx + 10 + 1.6 * v, 9 - 0.3 * v + (k % 3 - 1), (200, 215, 240))


bilder = szene("kammer", [], [eff("ausruf", HALB + 6, 12, 58, 0), eff("herz", LEUCHTET + 8, 26, 4, 4)], ende=ENDE, hinten=hinten, extra=extra)
