"""Die Maus futtert einen Keks aus der Reihe auf dem Brett, da schaut die Katze über den Rand. Schnell stellt sich die Maus in die Lücke und hält still wie ein Lebkuchen, die Katze schnuppert, schüttelt den Kopf und geht, und die Maus knabbert vergnügt weiter."""
from szene import eff, szene
from _pfad import pfad

NAME = "keksversteck"
TITEL = "Die Maus in der Keksreihe"
MODELL = "Opus 5.6"

WAND, BRETT, BRETT_D = (0, 38, 62), (185, 110, 40), (95, 48, 10)
KF = {"k": (225, 125, 25), "g": (255, 255, 255), "r": (255, 20, 60), "s": (255, 210, 0), "b": (60, 170, 255), "e": (90, 35, 0)}
# die Kekse stehen auf dem Brett, je 9 breit und 8 hoch
STERN = ["....k....", "...kgk...", "kkkkkkkkk", ".kgkrkgk.", "..kkkkk..", "..kgkgk..", ".kkk.kkk.", ".kk...kk."]
HERZ = ["..kk.kk..", ".krrkrrk.", "krrrrrrrk", "krrgggrrk", ".krrrrrk.", "..krrrk..", "...krk...", "....k...."]
MANN = ["...kkk...", "..kekek..", "..kkgkk..", ".kkkkkkk.", "kk.krk.kk", "...krk...", "..kkkkk..", "..kk.kk.."]
MOND = ["...kkkk..", "..ksskk..", ".kskk....", ".kskk....", ".kskk....", ".ksskk...", "..ksskkk.", "...kkkk.."]
# die Maus von vorn, 9 breit und 8 hoch
MF = {"b": (185, 185, 200), "a": (255, 120, 160), "k": (10, 10, 20), "n": (255, 60, 110), "w": (255, 255, 255), "h": (235, 235, 240), "z": (70, 70, 95)}
FREI = [".aa...aa.", ".aabbbaa.", "..bkbkb..", "..bbnbb..", ".bbhhhbb.", "..bhhhb..", "..bhhhb..", "..aa.aa.."]
STARR = [".aa...aa.", ".aabbbaa.", "..wkbkw..", "..bbnbb..", "bbbhhhbbb", "..bhhhb..", "..bhhhb..", ".aa...aa."]
ZU = "..zzbzz.."
# der Katzenkopf von vorn, 13 breit; die Augen kommen dazu
KATZE = ["o...........o", "oo.........oo", "ooooosososooo", "ooooosososooo", "owwwooooowwwo", "owwwoonoowwwo", "ooooownwooooo", ".ooooooooooo."]
CF = {"o": (255, 105, 0), "s": (150, 45, 0), "w": (255, 255, 255), "n": (255, 80, 130)}
PLATZ = (1, 14, 27, 40, 53)                         # linke Kanten der fünf Plätze
MITTE = 27
AUFGEFUTTERT, STARRT, ATMET, WEITER = 46, 52, 184, 200
# Weg des Katzenkopfs: linke Kante, oberste Zeile
KW = [(0, 49, 17), (44, 49, 17), (56, 49, 8), (72, 49, 8), (84, 37, 8), (98, 37, 8), (112, 25, 8), (150, 25, 8), (160, 12, 9), (172, 6, 17), (240, 6, 17)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 16, WAND)
        for x, k in zip(PLATZ, (STERN, HERZ, None, MOND, STERN)):
            if k:
                b.figur(x, 0, k, KF)


def brett(bild):
    bild.rechteck(0, 8, 64, 1, BRETT)
    bild.rechteck(0, 9, 64, 1, BRETT_D)


def extra(bild, f, leer):
    # die Maus in der Lücke
    x = MITTE
    if f < STARRT:
        zeilen = list(FREI)
        biss = 0 if f < 12 else 1 if f < 24 else 2 if f < 36 else 3
        if f >= AUFGEFUTTERT:
            zeilen[2] = "..wkbkw.."
        elif (f // 4) % 2:
            zeilen[3] = "..bbbbb.."
        bild.figur(x, 0, zeilen, MF)
        for k, z in enumerate(MANN):                # der Lebkuchen in ihren Pfoten wird Biss für Biss kleiner
            if k >= (0, 3, 5, 8)[biss]:
                bild.figur(x + 1, k - (0, 0, 1, 0)[biss], [z[1:8] if k != 4 else ".k.r.k."], KF)
        if 12 <= f < AUFGEFUTTERT and f % 12 < 6:
            for k in range(3):
                bild.setze(x + 1 + k * 3, 6 + (f % 12) // 3, KF["k"])
    elif f < ATMET:
        zeilen = list(STARR)
        if 118 <= f < 134 and (f // 3) % 2:         # sie zittert
            x += 1
        bild.figur(x, 0, zeilen, MF)
        if 112 <= f < 160 and (f // 5) % 3:         # eine Schweißperle
            bild.setze(x + 8, 1 + (f // 5) % 3, (90, 190, 255))
    elif f < WEITER:                                # uff
        zeilen = list(FREI)
        zeilen[2] = ZU
        bild.figur(x, 0, zeilen, MF)
    else:                                           # und jetzt das Herz
        zeilen = list(FREI)
        if (f // 4) % 2:
            zeilen[3] = "..bbbbb.."
        n = max(0, min(4, (f - WEITER - 4) // 8))
        x = max(PLATZ[1] + 9 - n, MITTE - (f - WEITER))
        if n:
            bild.rechteck(PLATZ[1] + 9 - n, 0, n, 8, WAND)
        bild.figur(x, 0, zeilen, MF)
        if n and f % 12 < 6:
            for k in range(2):
                bild.setze(x - 1 + k * 2, 6 + (f % 12) // 3, KF["k"])
    brett(bild)
    # die Katze schaut über den Rand des Bretts
    kx, ky = pfad(f, KW)
    kx, ky = round(kx), round(ky)
    if ky < 16:
        if 136 <= f < 150:                          # sie schüttelt den Kopf
            kx += (0, 1, 1, 0, -1, -1)[(f // 2) % 6]
        bild.figur(kx, ky, KATZE, CF)
        zu = 136 <= f < 150
        for ax in (kx + 1, kx + 9):                 # die Augen schauen nach oben
            bild.rechteck(ax, ky + 4, 3, 2, CF["o"] if zu else CF["w"])
            if zu:
                bild.rechteck(ax, ky + 5, 3, 1, (90, 25, 0))
            else:
                bild.rechteck(ax + 1, ky + 4, 1, 1, (0, 0, 0))
                bild.rechteck(ax + 1, ky + 5, 1, 1, (0, 130, 40))
        # sie schnuppert: die Nase zuckt
        if (60 <= f < 72 or 86 <= f < 98 or 114 <= f < 134) and (f // 4) % 2:
            bild.rechteck(kx + 5, ky + 5, 3, 1, CF["n"])


bilder = szene("kammer", [],
    [eff("ausruf", AUFGEFUTTERT, 12, 25, 0)],
    ende=236, hinten=hinten, extra=extra)
