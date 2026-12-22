"""Das Kind wirft dem Känguru frech einen Schneeball an die Nase, da kommt aus dem Beutel einer zurück, dann noch einer und dann eine ganze Salve. Heraus schaut das kichernde Kängurukind mit seiner roten Mütze."""
from szene import ball, eff, gestalt, szene
from _buehne import draussen, weich

NAME = "kaengurubeutel"
TITEL = "Der Kängurubeutel"
MODELL = "Opus 5.6"

HIMMEL, SCHNEE, SCHATTEN = (70, 140, 225), (238, 243, 255), (165, 185, 235)
K = {"b": (190, 105, 50), "d": (140, 72, 34), "c": (250, 215, 165), "k": (20, 14, 30), "n": (70, 30, 40), "w": (255, 255, 255), "p": (225, 160, 110)}
KAENGURU = ["...b.b..........", "...bbb..........", ".bbbbb..........", "bbkbbb..........", "nbbbb...........", "..bbbb..........", ".bccbbb.........", "bbcccbbbb.......", "..cccbbbbb......", ".dddddbbbb......", ".pppppbbbbb.....", ".pppppbbbbb...b.", "...bbbbbbbb.bbbb", ".bbbbbb.bbbbbb.."]
JUNGES = [".rrr.", "rrrrr", "wwwww", "bkbkb", ".bnb."]
J = {"r": (235, 30, 50), "w": (255, 255, 255), "b": (215, 130, 70), "k": (20, 14, 30), "n": (70, 30, 40)}
KX, KY, KIND = 42, 0, 10                               # Känguru, Kind
WURF, TRIFFT, LACHT, EINS, ZWEI = 24, 38, 44, 72, 96
SALVE = [116, 122, 128, 134, 140]
VOLL, RAUS, KICHERT, HERAUS, ENDE = 156, 160, 176, 196, 246


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL, schnee=SCHNEE, schatten=SCHATTEN)


def kaenguru(bild, f):
    lacht = KICHERT <= f and (f // 5) % 2
    zuckt = 1 if TRIFFT <= f < TRIFFT + 8 else 0
    x, y = KX + zuckt, KY
    bild.figur(x, y, KAENGURU, K)
    if f % 56 in (10, 11, 12) or lacht:
        bild.rechteck(x + 1, y + 3, 3, 1, K["d"])
    if TRIFFT <= f < TRIFFT + 26:                       # Schnee auf der Nase
        bild.rechteck(x - 1, y + 3, 2, 3, SCHNEE)
    wackelt = any(t - 8 <= f < t for t in (EINS, ZWEI, *SALVE))
    if wackelt and (f // 2) % 2:                        # im Beutel rührt sich etwas
        bild.rechteck(x, y + 10, 1, 3, K["p"])
    if f >= RAUS:                                       # das Junge
        h = round(5 * weich(f, RAUS, RAUS + 10))
        hop = 1 if KICHERT <= f and (f // 4) % 2 else 0
        jy = y + 10 - h - hop
        if h + hop:
            bild.figur(x, jy, JUNGES[:h + hop], J)
        if KICHERT <= f and (f // 8) % 2:
            bild.rechteck(x + 1, jy + 3, 1, 1, J["n"])
    elif any(t - 5 <= f < t + 2 for t in (EINS, ZWEI, *SALVE)):   # nur eine Mützenspitze und eine Pfote
        bild.rechteck(x + 1, y + 8, 3, 1, J["r"])
        bild.rechteck(x, y + 7, 2, 1, J["b"])


def kind(bild, f):
    haufen = min(6, sum(2 if f >= t + 13 else 0 for t in SALVE[:3]) + (1 if f >= VOLL else 0))
    h = "steht"
    if WURF - 8 <= f < WURF:
        h = "ausholen"
    elif WURF <= f < WURF + 8:
        h = "wurf"
    elif LACHT <= f < EINS + 12 or f >= HERAUS + 8:
        h = "jubelt"
    elif EINS + 13 <= f < EINS + 22 or ZWEI + 13 <= f:
        h = "getroffen"
    if f >= HERAUS + 8:
        haufen = 4
    z, c = gestalt("knirps_rot", h)
    hop = 1 if h == "jubelt" and (f // 5) % 2 and not haufen else 0
    bild.figur(KIND - 5, 13 - len(z) + 1 - hop, z, c)
    if haufen:                                          # der Schneehaufen wächst
        for k in range(haufen):
            halb = 9 - k
            bild.rechteck(KIND - halb, 13 - k, 2 * halb, 1, SCHNEE if k else SCHATTEN)
        if VOLL <= f < HERAUS + 8:                      # bis über die Augen
            for k in range(6, 9):
                halb = 9 - k
                bild.rechteck(KIND - halb - 1, 13 - k, 2 * halb + 2, 1, SCHNEE)


def extra(bild, f, leer):
    kaenguru(bild, f)
    kind(bild, f)
    ball(bild, f, WURF, TRIFFT - WURF, KIND + 5, 6, KX, 4, 6)
    ball(bild, f, EINS, 13, KX, 8, KIND + 1, 6, 7)
    ball(bild, f, ZWEI, 13, KX, 8, KIND, 7, 9)
    for n, t in enumerate(SALVE):
        ball(bild, f, t, 13, KX, 8, KIND - 2 + (n * 3) % 5, 5 + n % 3, 6 + 2 * (n % 2))


bilder = szene("kammer", [], [eff("frage", TRIFFT + 16, 14, 38, 0), eff("ausruf", EINS + 14, 14, 20, 1), eff("herz", HERAUS + 12, 26, 28, 5)], ende=ENDE, hinten=hinten, extra=extra)
