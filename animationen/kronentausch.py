"""Die drei Könige verneigen sich so tief vor der Krippe, dass ihnen die Kronen vom Kopf fliegen. Sie landen auf Esel, Ochse und Schaf, und als die Könige aufblicken, verneigen sie sich gleich noch einmal."""
from szene import eff, szene, sternchen
from _buehne import draussen
from _stell import zu

NAME = "kronentausch"
TITEL = "Der Kronentausch"
MODELL = "Opus 5.6"

HIMMEL = (20, 26, 104)
KRONE = ["g.g.g", "ggggg", "grgrg"]
KC = {"g": (255, 205, 40), "r": (240, 30, 80)}
KOENIGE = [(41, {"r": (220, 30, 50), "d": (255, 200, 60), "h": (245, 200, 165), "b": (255, 255, 255)}),
           (49, {"r": (30, 110, 235), "d": (255, 255, 255), "h": (130, 78, 44), "b": (30, 22, 24)}),
           (57, {"r": (40, 170, 80), "d": (255, 200, 60), "h": (205, 145, 100), "b": (150, 90, 40)})]
# Blick nach links zur Krippe
STEHT = [".hhhh..", ".khhh..", ".hhhh..", ".bbbb..", ".drrrr.", ".drrrr.", ".drrrr.", ".drrrr.", ".drrrr.", ".drrrr."]
TIEF = [".......", ".......", ".......", ".......", "...rrr.", "hhhrrr.", "khhrrr.", "hhhrrr.", "bbbrrr.", "..drrr."]
ESEL = ["..f.f.....", "..f.f.....", "..f.f.....", ".ffff.....", ".kfff.....", "nnffffffff", "nnffffffff", "...fffffff", "...ff...ff", "...ff...ff"]
OCHSE = ["w...w.....", "ww.ww.....", ".bbb......", ".kbk......", "nnnnbbbbbb", "nnnnbbbbbb", "...bbbbbbb", "...bbbbbbb", "...bb...bb", "...bb...bb"]
SCHAF = [".wwww..", "wwwwwkk", "wwwwwka", "wwwwwkk", ".k..k.."]
EC = {"f": (150, 155, 178), "k": (15, 15, 25), "n": (235, 235, 240), "d": (80, 80, 100)}
OC = {"b": (165, 88, 40), "w": (255, 250, 220), "k": (15, 15, 25), "n": (240, 190, 160), "d": (90, 46, 20)}
SC = {"w": (250, 250, 250), "k": (70, 64, 84), "a": (255, 255, 255)}
# wohin die Kronen fliegen (Mitte, unterste Zeile der Krone)
ZIEL = [(25, 8), (13, 5), (3, 4)]
NEIGT, FLIEGT, SITZT, AUF, STAUNT, NOCHMAL, DANKT, ENDE = 32, 40, 58, 74, 76, 100, 118, 178


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def krone(bild, x, y):
    """x = Mitte, y = unterste Zeile."""
    bild.figur(round(x) - 2, round(y) - 2, KRONE, KC)


def nickt(f, versatz=0):
    """Die Tiere nicken huldvoll zurück."""
    return 1 if f >= DANKT and ((f + versatz) // 9) % 2 else 0


def tiere(bild, f):
    n = nickt(f)
    bild.figur(11, 4 + n, OCHSE[:10 - n], OC)
    m = nickt(f, 5)
    bild.figur(0, 4 + m, ESEL[:10 - m], EC)
    s = nickt(f, 9)
    bild.figur(23, 9 - s, SCHAF, SC)


def krippe(bild, f):
    sternchen(bild, 34, 2)
    bild.rechteck(31, 9, 7, 1, (255, 215, 80))
    bild.rechteck(33, 8, 3, 1, (255, 255, 255))
    bild.rechteck(31, 7, 2, 2, (250, 205, 170))
    bild.rechteck(31, 10, 7, 2, (185, 105, 45))
    bild.rechteck(32, 12, 1, 2, (185, 105, 45))
    bild.rechteck(36, 12, 1, 2, (185, 105, 45))
    if f >= DANKT and (f // 6) % 2:                     # das Kind winkt
        bild.setze(35, 7, (250, 205, 170))


def koenige(bild, f):
    for n, (x, c) in enumerate(KOENIGE):
        t = NEIGT + 3 * n
        tief = t <= f < AUF or NOCHMAL + 3 * n <= f < DANKT + 10
        c = {**c, "k": (10, 10, 20)}
        bild.figur(x, 4, TIEF if tief else STEHT, c)
        if not tief and zu(f, 60, 12 + 5 * n):
            bild.setze(x + 1, 5, c["h"])
        if f < FLIEGT + 3 * n:
            if f >= t:                                  # sie rutscht schon
                krone(bild, x + 1, 8 - 3 + (f - t) // 3)
            else:
                krone(bild, x + 3, 3)
        elif f < SITZT + 3 * n:
            p = (f - FLIEGT - 3 * n) / (SITZT - FLIEGT)
            zx, zy = ZIEL[n]
            krone(bild, x + 1 + (zx - x - 1) * p, 6 + (zy - 6) * p - 14 * p * (1 - p))


def extra(bild, f, leer):
    tiere(bild, f)
    krippe(bild, f)
    koenige(bild, f)
    for n, (zx, zy) in enumerate(ZIEL):
        if f >= SITZT + 3 * n:
            v = (-nickt(f, 9), nickt(f), nickt(f, 5))[n]
            krone(bild, zx, zy + v)


bilder = szene("kammer", [], [eff("ausruf", STAUNT, 16, 47, -1), eff("ausruf", STAUNT + 3, 16, 55, -1), eff("herz", DANKT + 12, 30, 40, 2)], ende=ENDE, hinten=hinten, extra=extra)
