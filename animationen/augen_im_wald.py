"""Im stockdunklen Wald leuchten zwei Augen auf, dann vier, dann sechs, und der Hase zittert. Da geht der Mond auf, und es sind nur die Eule, der Fuchs und das Eichhörnchen, die ihn fröhlich begrüßen."""
import math

from szene import eff, szene
from _pfad import pfad
from basis import mischen

NAME = "augen_im_wald"
TITEL = "Augen im Wald"
MODELL = "Opus 5.6"

SCHWARZ, HIMMEL, TANNE, HOLZ, SCHNEE, SCHATTEN, MOND = (3, 4, 16), (20, 36, 100), (0, 78, 50), (92, 48, 18), (228, 236, 255), (125, 142, 200), (255, 230, 130)
F = {"w": (250, 250, 255), "r": (255, 130, 160), "k": (10, 8, 16), "o": (240, 84, 0), "e": (166, 138, 120), "d": (112, 84, 84), "l": (222, 206, 180), "y": (255, 215, 0),
     "s": (255, 130, 0), "h": (190, 40, 24), "t": (150, 26, 20), "m": (170, 20, 30)}
HASE = [".ww...ww.", ".wr...rw.", ".wr...rw.", ".wwwwwww.", "wwwwwwwww", "wwwwwwwww", "wwwwrwwww", ".wwwwwww.", "..wwwww..", ".wwwwwww.", "wwwwwwwww", "www...www"]
EULE = ["e.......e", "eeeeeeeee", "eyyyeyyye", "eykyeykye", "eyyysyyye", "eeeeseeee", "deellleed", "ddllllldd", "ddellledd", "..s...s.."]
FUCHS = ["o.........o", "oo.......oo", "ooooooooooo", "ooooooooooo", "wwoooooooww", "wwwwokowwww", ".wwwwwwwww.", "..ooooooo..", ".ooowwwooo.", "ooowwwwwooo", "ooo.....ooo"]
HOERNCHEN = [".tt..h...h.", "tttt.hhhhh.", "tttthhhhhhh", "tttthhhhhhh", ".ttthhhkhhh", "..tt.hwwwh.", "..tthwwwwwh", "...thwwwwwh", "....ss...ss"]
# linke Kante, oberste Zeile
EX, EY, FX, FY, HX, HY, OX, OY = 3, 1, 41, 3, 15, 5, 28, 2
AUG_E, AUG_F, AUG_H, MONDAUF, HELL, ENDE = 20, 52, 82, 120, 146, 240


def hinten(bild, f, leer):
    leer.rechteck(0, 0, 64, 16, SCHWARZ)
    bild.rechteck(0, 0, 64, 14, HIMMEL)
    for x, breit in ((22, 7), (39, 5), (55, 7)):        # Tannen in der Ferne
        for k in range(breit):
            bild.rechteck(x - k, 13 - breit + k, 2 * k + 1, 1, TANNE)
    bild.rechteck(0, 0, 2, 14, HOLZ)                    # Stamm und Ast der Eule
    bild.rechteck(0, 11, 14, 1, HOLZ)


def paar(bild, x1, x2, y, hoch=2, breit=2, farbe=None):
    for x in (x1, x2):
        bild.rechteck(x, y, breit, hoch, farbe or F["k"])


def extra(bild, f, leer):
    mond_y = pfad(f, [(MONDAUF, 18, 0), (HELL + 10, 5, 0)])[0]
    licht = min(4, max(0, (f - MONDAUF - 6) // 6)) / 4
    if f >= ENDE - 16:                                  # am Ende wird es wieder Nacht
        licht = max(0, (ENDE - 6 - f) // 3) / 4
    froh = f >= HELL + 14
    hopp = lambda k: round(1.5 * abs(math.sin((f + k) * 0.28))) if froh and f < 226 else 0
    bild.kreis(58, round(mond_y), 3.4, MOND)
    bild.rechteck(0, 14, 64, 1, SCHNEE)
    bild.rechteck(0, 15, 64, 1, SCHATTEN)
    if licht > 0:
        y = EY + 1 - min(1, hopp(0))
        bild.figur(EX, y - 1, EULE, F)
        if froh:                                        # ein Flügel winkt
            bild.linie(EX + 9, y + 5, EX + 10, y + (3 if (f // 5) % 2 else 6), F["d"])
        y = FY - hopp(4)
        bild.figur(FX, y, FUCHS, F)
        paar(bild, FX + 2, FX + 7, y + 3, 1 if froh else 2)
        if froh:
            bild.rechteck(FX + 4, y + 6, 3, 1, F["m"])
        y = HY - hopp(8)
        bild.figur(HX, y, HOERNCHEN, F)
        paar(bild, HX + 5, HX + 8, y + 2, 2, 1)
        if froh:
            bild.rechteck(HX + 6, y + 5, 3, 1, F["m"])
    if licht < 1:                                       # die Dunkelheit
        bild.px = [[mischen(SCHWARZ, c, licht) for c in z] for z in bild.px]
        bild.rechteck(0, 14, 64, 1, mischen((40, 46, 80), SCHNEE, licht))
    # der Hase: im Dunkeln nur schwach zu sehen, er zittert
    zittert = AUG_F <= f < HELL
    x = OX + ((f // 2) % 2 if zittert else 0)
    y = OY - (hopp(12) if froh else 0)
    h = 0.45 + 0.55 * licht
    farben = {c: mischen(SCHWARZ, w, h) for c, w in F.items()} if h < 1 else F
    bild.figur(x, y, HASE, farben)
    if f < AUG_E + 8:
        blick = 0
    elif f < AUG_F + 6:
        blick = -1
    elif f < AUG_H + 6:
        blick = 1
    else:
        blick = 0 if froh else (-1, 1)[(f // 9) % 2]
    if froh:
        paar(bild, x + 1, x + 6, y + 5, 1)
        bild.rechteck(x + 3, y + 7, 3, 1, F["m"])
    else:
        gross = f >= AUG_E + 6
        if gross:
            paar(bild, x + (2 if blick > 0 else 1), x + (5 if blick < 0 else 6), y + 4, 2, 2)
        else:
            paar(bild, x + 2, x + 6, y + 4, 2, 1)
    # leuchtende Augen im Dunkeln
    if licht < 0.5 and f < 200:
        def offen(t, k):
            return f >= t and not (f - t > 10 and (f + k) % 37 < 3)
        if offen(AUG_E, 0):
            for ax in (EX + 1, EX + 5):
                bild.rechteck(ax, EY + 2, 3, 3, F["y"])
                bild.setze(ax + 1, EY + 3, F["k"])
        if offen(AUG_F, 13):
            paar(bild, FX + 2, FX + 7, FY + 3, 2, 2, (120, 255, 60))
        if offen(AUG_H, 25):
            paar(bild, HX + 5, HX + 8, HY + 2, 2, 2, (255, 120, 0))


bilder = szene("kammer", [], [eff("herz", 176, 40, 38, 4), eff("herz", 184, 34, 26, 4)], ende=ENDE, hinten=hinten, extra=extra)
