"""In der Baumschule sitzen drei kleine Tannen hinter ihren Pulten, und die große alte Tanne mit der Brille malt einen Stern an die Tafel, da geht auf der ersten Spitze ein Stern an und auf der zweiten auch. Nur die kleinste strengt sich an, bis sie wackelt, und es kommt keiner, da hüpft der gemalte Stern von der Tafel herunter und setzt sich ihr auf die Spitze."""
from szene import szene
from _beiwerk import herz, tropfen
from _buehne import huepft, weich
from _figurinen import bogen, stern
from _form import mal
from _manege import funkeln
from _raffen import gerafft
from _stell import zimmer, zu
from _truhe import LAMPEN

NAME = "baumschule"
TITEL = "Die Baumschule"
MODELL = "Opus 5.6"

WAND = (92, 62, 142)
TAFEL, HOLZ = (14, 66, 60), (246, 180, 92)
TF = {"g": (0, 140, 56), "h": (40, 180, 84), "k": (14, 20, 40), "s": (190, 116, 66), "m": (255, 120, 120), "w": (255, 255, 255), "n": (0, 140, 56)}
LEHRER = ["......g......", ".....ggg.....", "....ggggg....", "...wwwgwww...", "..gwkwwwkwg..", "...wwwgwww...", "...ggmmmgg...", "..hggggggggh.", ".hggggggggggh", "......s......"]
KIND = ["...g...", "..ggg..", ".hgggh.", ".kwgkw.", ".ggggg.", ".ggmgg.", "hgggggh"]
KLEIN = ["..g..", ".ggg.", "kwgkw", "ggggg", "ggmgg", "ggggg"]
MALT, S1, S2, S3, WEINT, SPRINGT, LANDET, ENDE = 8, 58, 90, 98, 138, 160, 186, 254
TX, TY = 10, 5                                          # der Stern auf der Tafel


def hinten(bild, f, leer):
    zimmer(bild, leer, WAND, (190, 130, 190), (120, 80, 150))
    for b in (bild, leer):
        b.rechteck(1, 0, 19, 12, HOLZ)
        b.rechteck(2, 1, 17, 10, TAFEL)
        b.rechteck(3, 12, 1, 2, HOLZ)
        b.rechteck(17, 12, 1, 2, HOLZ)
        for x in (43, 51, 60):
            b.rechteck(x - 3, 12, 7, 1, HOLZ)
            b.rechteck(x - 3, 13, 1, 1, HOLZ)
            b.rechteck(x + 3, 13, 1, 1, HOLZ)


def lampen(b, orte, f):
    for k, (x, y) in enumerate(orte):
        c = LAMPEN[k % 5]
        b.setze(x, y, c if (f // 10 + k) % 3 else tuple(v // 2 for v in c))


def pult(b, x):
    b.rechteck(x - 3, 12, 7, 1, HOLZ)


def extra(bild, f, leer):
    froh = f >= LANDET
    # was an der Tafel steht
    if MALT <= f < SPRINGT:
        n = min(5, (f - MALT) // 5)
        teile = ((0, -2, 1), (-2, -1, 5), (-1, 0, 3), (-2, 1, 2), (1, 1, 2))
        for dx, dy, w in teile[:n + 1] if n < 5 else teile + ((-2, 2, 1), (2, 2, 1)):
            bild.rechteck(TX + dx + (1 if SPRINGT - 14 <= f and (f // 2) % 2 else 0), TY + dy, w, 1, (255, 225, 90))
    elif f >= LANDET + 12:
        herz(bild, TX, 3, (255, 120, 160), gross=True)
    # die Lehrerin
    z = list(LEHRER)
    if zu(f, 48, 20) or froh and (f // 10) % 2:
        z[4] = "..gwgwwwgwg.."
    if WEINT <= f < SPRINGT:                            # sie macht sich Sorgen
        z[6] = "...gggmggg..."
    mal(bild, 29.5, 13, z, TF)
    if f < MALT + 30:                                   # sie malt mit der Kreide
        k = (f // 3) % 3
        bild.linie(23, 10, TX + 5 + k, TY + 1, (255, 205, 130))
        bild.setze(TX + 4 + k, TY + 1, (255, 255, 255))
    elif not froh and f < SPRINGT:
        bild.linie(35, 10, 38, 8 - (f // 8) % 2, (255, 205, 130))
    # die drei Schüler, die Augen zur Tafel
    for n, (x, muster, t) in enumerate(((60, KIND, S1), (51, KIND, S2), (43, KLEIN, None))):
        z = list(muster)
        presst = t and t - 22 <= f < t or not t and S3 <= f < WEINT
        zittert = (1 if (f // 2) % 2 else 0) if presst else 0
        if presst:
            z[3 if t else 2] = ".hhghh." if t else "hhghh"
        elif zu(f, 50, 8 + 9 * n) or froh and (f // 9 + n) % 2:
            z[3 if t else 2] = ".hhghh." if t else "hhghh"
        if not t and WEINT <= f < LANDET:
            z[4] = "gmgmg"
            if (f // 8) % 3 < 2 and f < SPRINGT:
                bild.setze(x - 3, 9 + (f // 8) % 3, (160, 225, 255))
        hoch = huepft(f + 5 * n, 1, 8) if froh and f < 246 else 0
        mal(bild, x + 0.5 + zittert, 12 - hoch, z, TF)
        if t and f >= t:
            stern(bild, x, 4 - hoch if t else 5)
            if f < t + 16:
                funkeln(bild, f, x, 4)
        elif presst:
            tropfen(bild, f, x + 3, 6, (190, 235, 255))
        if froh:
            lampen(bild, [(x - 1, 8 - hoch), (x + 2, 10 - hoch), (x - 2, 11 - hoch)] if t else [(x + 1, 10 - hoch), (x - 2, 10 - hoch)], f + 7 * n)
        pult(bild, x)
    if froh:
        lampen(bild, [(29, 5), (27, 6), (31, 11), (26, 11), (33, 12), (24, 12)], f)
    # der gemalte Stern springt zu ihr
    if SPRINGT <= f < LANDET:
        x, y = bogen(weich(f, SPRINGT, LANDET), TX, TY, 43, 5, 3)
        stern(bild, x, y)
    elif froh:
        hoch = huepft(f + 10, 1, 8) if f < 246 else 0
        stern(bild, 43, 5 - hoch)
        if f < LANDET + 24:
            funkeln(bild, f, 43, 5)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
