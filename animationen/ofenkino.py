"""Kater, Maus und Hase sitzen nebeneinander vor dem leuchtenden Backofen wie im Kino, drinnen gehen Stern und Herz auf, und der Lebkuchenmann tanzt. Dann macht es pling, die Klappe geht auf, und er verbeugt sich vor seinem Publikum."""
from szene import eff, szene
from _buehne import huepft, weich
from _figurinen import bogen
from _form import mal
from _gestalten import maus
from _raffen import gerafft
from _stell import stell, zimmer

NAME = "ofenkino"
TITEL = "Das Ofenkino"
MODELL = "Opus 5.6"

WAND = (26, 34, 92)
OFEN, OFEN_D = (104, 122, 176), (62, 74, 120)
GLUT, STAB = (92, 16, 34), (255, 130, 40)
TEIG, GUSS, ROT = (222, 146, 72), (255, 250, 240), (255, 60, 90)
STERN = ["....t....", "...ttt...", "ttttwtttt", ".ttwwwtt.", "..twwwt..", "..ttttt..", ".ttt.ttt.", ".t.....t."]
HERZ = [".tt...tt.", "tttt.tttt", "trrtttrrt", "trrrrrrrt", ".trrrrrt.", "..trrrt..", "...trt...", "....t...."]
MANN = ["..ttt..", ".tktkt.", ".ttrtt.", "wtttttw", "..trt..", "..trt..", ".tt.tt.", ".ww.ww."]
MANN_L = ["..ttt.w", ".tktktt", ".ttrtt.", "wtttt..", "..trt..", "..trt..", ".tt.tt.", ".ww.tt."]
MANN_B = [".......", ".......", "..ttt..", ".ttttt.", "wtkrktw", "..ttt..", ".tt.tt.", ".ww.ww."]
F = {"t": TEIG, "w": GUSS, "r": ROT, "k": (60, 20, 20)}
GEHT_AUF, TANZT, PLING, RAUS, ENDE = 16, 78, 146, 158, 246


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, boden=(130, 74, 40), dunkel=(84, 44, 24))
    for b in (bild, leer):
        b.rechteck(30, 0, 34, 14, OFEN)
        b.rechteck(33, 3, 29, 9, GLUT)
    offen = f >= PLING + 6
    bild.rechteck(33, 2, 29, 1, STAB)
    if offen:                                           # die Klappe liegt vorn auf dem Boden
        bild.rechteck(30, 13, 34, 2, OFEN_D)


def gross(bild, x, unten, zeilen, p):
    """Plätzchen geht auf: von einer flachen Scheibe bis zur vollen Höhe."""
    n = len(zeilen)
    h = max(1, round(n * p))
    z = [zeilen[min(n - 1, int((k + 0.5) * n / h))] for k in range(h)]
    if p < 0.3:
        z = ["." * 1 + "t" * (len(zeilen[0]) - 2) + "."] * h
    mal(bild, x, unten, z, F)


def extra(bild, f, leer):
    for n, (x, z) in enumerate(((37.5, STERN), (57.5, HERZ))):
        p = 0.12 + 0.88 * weich(f, GEHT_AUF + 16 * n, GEHT_AUF + 26 + 16 * n)
        hoch = huepft(f + 6 * n, 1, 8) if TANZT + 10 < f < PLING else 0
        gross(bild, x, 11 - hoch, z, p)
    # der Lebkuchenmann
    if f < RAUS:
        p = 0.12 + 0.88 * weich(f, GEHT_AUF + 34, GEHT_AUF + 58)
        if f < TANZT:
            gross(bild, 47.5, 11, MANN, p)
        elif f < PLING:
            schritt = (f - TANZT) // 9
            mal(bild, 47.5 + (1 if schritt % 4 in (1, 2) else -1), 11 - (1 if (f - TANZT) % 9 < 4 else 0), MANN_L, F, schritt % 2 == 1)
        else:
            mal(bild, 47.5, 11, MANN, F)
    else:
        p = min(1, (f - RAUS) / 14)
        x, y = bogen(p, 47.5, 11, 26.5, 13, 2)
        u = f - RAUS - 18
        verbeugt = p >= 1 and u >= 0 and (u % 30) < 16 and u < 60
        mal(bild, x, y, MANN_B if verbeugt else MANN_L if p < 1 or u >= 60 else MANN, F, u >= 60 and (f // 8) % 2 == 1)
    # das Publikum
    froh = f >= RAUS + 18
    schreck = PLING <= f < PLING + 8
    for n, x in enumerate((4, 11, 18)):
        y = 13 - (huepft(f + 5 * n, 2, 7) if froh else 1 if schreck else 0)
        if TANZT < f < PLING and (f // 9) % 2:          # wippen im Takt mit
            x += 1
        if n == 0:
            stell(bild, "kater", x, y, "sitzt", 0)
        elif n == 1:
            maus(bild, x, y, f)
        else:
            stell(bild, "hase", x, y, "steht", 0)


bilder = gerafft(szene("kammer", [], [eff("note", TANZT + 8, 24, 24, 2), eff("note", TANZT + 38, 24, 22, 1), eff("ausruf", PLING, 12, 26, 1), eff("herz", RAUS + 30, 24, 8, 2), eff("herz", RAUS + 44, 24, 17, 1)], ende=ENDE, hinten=hinten, extra=extra), 214)
