"""Der Stern über dem Stall leuchtet so hell, dass niemand schlafen kann, Ochse, Esel und Schaf setzen nacheinander Sonnenbrillen auf, nur das Kind in der Krippe blinzelt noch. Da zieht sich der Stern selbst eine Schlafmütze über, und endlich schlafen alle."""

from basis import mischen
from szene import szene
from _beiwerk import zzz
from _buehne import weich
from _form import mal
from _raffen import gerafft

NAME = "sonnenbrillen"
TITEL = "Der viel zu helle Stern"
MODELL = "Opus 5.6"

HELL, NACHT = (92, 112, 214), (18, 22, 76)
STRAHL, BODEN, BODEN_D = (255, 236, 130), (214, 164, 84), (146, 100, 58)
OCHSE = [".w.......w..", ".ww.....ww..", "..wbbbbbw...", "ffbbbbbbbb..", ".fbbbbkbbbb.", "bbbbbbbbbbbb", "bbbbbbnnnnnn", "bbbbbbnnnnxn", "bbbbbbbnnnnn", "bbbbbbbbbb..", "bbbbbbbb....", "bbbbbbbb...."]
ESEL = ["..dd.dd.....", "..gd.gd.....", "..gd.gd.....", "..gggggg....", ".gggggkggg..", "gggggggggggg", "ggggggmmmmmm", "ggggggmmmmxm", "gggggggmmmmm", "ggggggggg...", "gggggggg....", "gggggggg...."]
SCHAF = ["..wwwww....", ".wwwwwwww..", "wwwwwwffff.", "wwwwwwfkfff", "wwwwwwfffff", "wwwwwwffff.", ".wwwwwww...", ".wwwwwww...", "..d...d...."]
OF = {"b": (196, 118, 64), "f": (150, 84, 48), "n": (250, 208, 172), "k": (20, 12, 30), "x": (150, 80, 80), "w": (250, 245, 225)}
EF = {"g": (168, 172, 208), "d": (118, 118, 164), "m": (236, 234, 248), "k": (20, 12, 30), "x": (110, 100, 130)}
SF = {"w": (250, 250, 255), "f": (112, 92, 130), "k": (255, 255, 255), "d": (112, 92, 130)}
STERN = ["....y....", "...yyy...", "yyyyyyyyy", ".yykykyy.", "..yykyy..", "..yy.yy..", ".yy...yy."]
MUETZE = ["ww...", ".rrr.", "wwwww"]
HOLZ, HOLZ_D, HEU, DECKE, HAUT = (190, 116, 56), (130, 76, 36), (255, 222, 100), (80, 165, 250), (252, 214, 180)
SX, SY = 38, 6                                          # Stern: Mitte, unterste Zeile
KX = 38                                                 # Krippe
OX, EX, HX = 6, 21, 57                                  # Ochse, Esel, Schaf
BRILLE = (32, 56, 80)
MUEDE, SCHAUT, MUETZE_T, DUNKEL, ENDE = 100, 108, 122, 140, 192


def hinten(bild, f, leer):
    p = weich(f, MUETZE_T + 12, DUNKEL + 6)
    for b, q in ((bild, p), (leer, 0)):
        b.rechteck(0, 0, 64, 14, mischen(HELL, NACHT, round(q * 6) / 6))
        b.rechteck(0, 14, 64, 1, BODEN)
        b.rechteck(0, 15, 64, 1, BODEN_D)


def brille(bild, x, y, breit=5, links=False):
    """Sonnenbrille von der Seite: dickes Glas mit Glanz, Bügel nach hinten."""
    x, y = round(x), round(y)
    s = -1 if links else 1
    for k in range(breit):
        bild.setze(x + s * k, y, (14, 10, 30))
        if k > 1:
            bild.setze(x + s * k, y + 1, (14, 10, 30))
            bild.setze(x + s * k, y + 2, (14, 10, 30))
    bild.setze(x + s * 3, y + 1, (120, 220, 255))


def tier(bild, x, zeilen, farben, augenzeile, f, t, links=False, breit=5):
    """Ein Tier, das ins Licht blinzelt, dann die Brille aufsetzt; t = Bild, in dem sie sitzt."""
    z = list(zeilen)
    zu_ = f < t and (f // 5) % 3 or f >= DUNKEL
    haut = {"O": "b", "E": "g", "S": "f"}["O" if zeilen is OCHSE else "E" if zeilen is ESEL else "S"]
    if zu_:
        z[augenzeile] = z[augenzeile].replace("k", haut)
    nickt = 1 if t <= f < t + 12 and (f // 3) % 2 else 0
    if f >= DUNKEL + 8:                                 # im Schlaf hebt und senkt sich der Kopf
        nickt = -((f // 16) % 2)
    mal(bild, x, 13 - nickt, z, farben, links)
    if zu_ and f < t:                                   # zugekniffen
        bild.setze(x + (-1 if links else 1) * (0 if haut != "f" else 1), 13 - len(z) + 1 + augenzeile - nickt, (60, 36, 60))
    ziel = 13 - len(z) + augenzeile - nickt
    s = -1 if links else 1
    bx = x + s * (-2 if haut != "f" else -1)
    if t - 14 <= f:                                     # die Brille fliegt heran
        p = weich(f, t - 14, t)
        brille(bild, bx, ziel - 9 * (1 - p), breit, links)


def extra(bild, f, leer):
    dunkel = f >= MUETZE_T + 14
    if not dunkel:                                      # grelle Strahlen, abwechselnd kurz und lang
        lang = (f // 8) % 2
        bild.rechteck(SX - 12 - 8 * lang, 2, 6 + 8 * lang, 1, STRAHL)
        bild.rechteck(SX + 7, 2, 6 + 8 * lang, 1, STRAHL)
        for s in (-1, 1):
            for k in range(3 + 2 * lang):
                bild.setze(SX + s * (6 + k), 5 + k // 2, STRAHL)
    # der Stern
    z = list(STERN)
    if f < SCHAUT:
        z[4] = "..yyoyy.." if (f // 8) % 2 else "..yoooy.."
    elif f < MUETZE_T:                                  # oh, das war ich?
        z[4] = "..yyoyy.."
        z[3] = ".ykykyyy." if (f // 6) % 2 else ".yyykyky."
    elif f >= DUNKEL:
        z[3] = ".ykkykky."
    farbe = (255, 225, 60) if not dunkel else (226, 176, 70)
    mal(bild, SX + 0.5, SY, z, {"y": farbe, "k": (90, 50, 30), "o": (220, 90, 50)})
    if f >= MUETZE_T:                                   # die Schlafmütze kommt von oben
        p = weich(f, MUETZE_T, MUETZE_T + 12)
        mal(bild, SX, 2 - 6 * (1 - p), MUETZE, {"r": (230, 50, 80), "w": (255, 255, 255)})
    # die Tiere
    tier(bild, OX, OCHSE, OF, 4, f, BRILLE[0])
    tier(bild, EX, ESEL, EF, 4, f, BRILLE[1])
    tier(bild, HX, SCHAF, SF, 3, f, BRILLE[2], links=True, breit=4)
    # Krippe und Kind
    bild.rechteck(KX - 6, 11, 13, 1, HEU)
    bild.rechteck(KX - 7, 12, 15, 1, HOLZ)
    bild.rechteck(KX - 5, 13, 11, 1, HOLZ_D)
    wach = f < DUNKEL
    zappelt = (f // 4) % 2 if MUEDE <= f < MUETZE_T else 0
    bild.rechteck(KX - 5, 9 - zappelt, 5, 3 + zappelt, HAUT)
    bild.rechteck(KX - 4, 8 - zappelt, 3, 1, HAUT)
    bild.rechteck(KX, 10, 6, 1, DECKE)
    bild.rechteck(KX, 11, 6, 1, DECKE)
    k = (50, 30, 60)
    if wach:                                            # kneift die Augen zusammen
        for dx in (-4, -2):
            bild.setze(KX + dx, 9 - zappelt, k)
            if (f // 7) % 2:
                bild.setze(KX + dx, 10 - zappelt, k)
        if MUEDE <= f:
            bild.setze(KX - 3, 11 - zappelt, (220, 60, 70))
    else:
        bild.rechteck(KX - 5, 10, 2, 1, k)
        bild.rechteck(KX - 2, 10, 2, 1, k)
    if f >= DUNKEL + 10:
        zzz(bild, f, 28, 4)
        zzz(bild, f + 20, 49, 4)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 158)
