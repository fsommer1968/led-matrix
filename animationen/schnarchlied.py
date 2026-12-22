"""Das Kind in der Krippe kann nicht einschlafen, der Engel spielt ihm auf der Harfe vor, vergeblich, der Esel singt aus voller Kehle, und alle fahren zusammen. Da schläft der dicke Ochse ein und schnarcht so ruhig und gleichmäßig, dass einem nach dem anderen die Augen zufallen, und zuletzt schläft auch das Kind."""
from szene import szene
from _beiwerk import note, zzz
from _buehne import weich
from _form import mal
from _raffen import gerafft
from _stell import zu
from _zutaten import notenflug, zett

NAME = "schnarchlied"
TITEL = "Der Ochse schnarcht das Schlaflied"
MODELL = "Opus 5.6"

WAND, BALKEN, STROH, STROH_D = (44, 34, 92), (150, 86, 50), (240, 196, 80), (170, 120, 44)
ENGEL = ["..yyy..", ".yhhhy.", ".hkhkh.", ".hhhhh.", "f.www.f", "ffwwwff", "ffwwwff", "..www..", ".wwwww."]
EF = {"y": (255, 215, 70), "h": (250, 208, 172), "k": (24, 16, 44), "w": (255, 255, 255), "f": (150, 200, 255)}
ESEL = ["........g.g..", "........g.g..", "........ggg..", ".......ggkgg.", "......ggggggw", ".ggggggggg.ww", "ggggggggg....", "ggggggggg....", "g.gg...gg....", "..gg...gg...."]
ESINGT = ["...........g.g", "..........gg..", ".......ggggww.", "......ggkgg...", "......gggrrw..", ".gggggggg.ww..", "ggggggggg.....", "ggggggggg.....", "g.gg...gg.....", "..gg...gg....."]
GF = {"g": (150, 158, 196), "k": (20, 14, 40), "w": (236, 236, 250), "r": (220, 50, 80)}
OCHSE = ["h....h.........", "hh..hh.........", ".bbbbb...bbbb..", ".bkbkbbbbbbbbb.", ".bbbbbbbbbbbbbb", "nnnnnnbbbbbbbbb", "npnnpnbbbbbbbbb", ".nnnn.bbb..bbb."]
OF = {"h": (255, 240, 200), "b": (214, 104, 60), "k": (24, 14, 34), "n": (250, 196, 160), "p": (150, 70, 70)}
KX, AX, IX, OX = 34, 7, 20, 53                          # Kind, Engel, Esel, Ochse
HARFE0, HARFE1, SINGT0, SINGT1, OCHSE_ZU, ESEL_ZU, ENGEL_ZU, KIND_ZU, ENDE = 20, 60, 74, 106, 122, 158, 174, 196, 254


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, STROH)
        b.rechteck(0, 15, 64, 1, STROH_D)
        for x in (0, 63):
            b.rechteck(x, 0, 1, 14, BALKEN)


def krippe(b, f, wach, schreit):
    x = KX
    if wach:                                            # das Kind sitzt auf und schaut
        w = (f // 3) % 2 if schreit else 0
        b.rechteck(x - 2 + w, 4, 5, 1, (190, 110, 50))
        b.rechteck(x - 2 + w, 5, 5, 3, EF["h"])
        if zu(f, 40, 9) or schreit:
            b.setze(x - 1 + w, 5, (150, 90, 90))
            b.setze(x + 1 + w, 5, (150, 90, 90))
        else:
            b.setze(x - 1, 6, EF["k"])
            b.setze(x + 1, 6, EF["k"])
        if schreit:
            b.rechteck(x - 1 + w, 6, 3, 2, (210, 50, 70))
            u = f % 8
            b.setze(x - 3 - u // 3, 5 + u // 2, (140, 210, 255))
            b.setze(x + 3 + u // 3, 5 + u // 2, (140, 210, 255))
        b.rechteck(x - 2, 8, 5, 2, (255, 255, 255))
    else:                                               # es liegt und schläft
        b.rechteck(x - 4, 7, 4, 3, EF["h"])
        b.rechteck(x - 4, 7, 1, 2, (190, 110, 50))
        b.setze(x - 2, 8, (150, 90, 90))
        b.rechteck(x, 8 - ((f // 16) % 2), 5, 2 + (f // 16) % 2, (255, 255, 255))
    b.rechteck(x - 6, 9, 13, 1, STROH)
    b.rechteck(x - 5, 10, 11, 2, (206, 126, 66))
    b.rechteck(x - 5, 11, 11, 1, (150, 86, 50))
    for s in (-1, 1):
        b.rechteck(x + s * 4, 12, 1, 1, (206, 126, 66))
        b.rechteck(x + s * 5, 13, 1, 1, (206, 126, 66))


def extra(bild, f, leer):
    singt = SINGT0 <= f < SINGT1 and (f // 8) % 4 != 3
    bebt = (f // 2) % 2 if singt else 0
    # der Engel mit der Harfe
    schlaeft = f >= ENGEL_ZU
    y = 10 + (f // 14) % 2 if not schlaeft else 10 + round(3 * weich(f, ENGEL_ZU, ENGEL_ZU + 14))
    z = list(ENGEL)
    if schlaeft or zu(f, 44, 18) or singt:
        z[2] = ".hhhhh."
    if singt:
        z[3] = ".hhrhh."
    ax = AX - bebt
    mal(bild, ax, y, z, {**EF, "r": (210, 50, 70)})
    spielt = HARFE0 <= f < HARFE1
    hx = ax + 5
    if not schlaeft or f < ENGEL_ZU + 14:
        c = (255, 205, 60)
        bild.rechteck(hx, y - 6, 1, 6, c)
        bild.linie(hx, y - 6, hx + 3, y - 4, c)
        bild.linie(hx, y - 1, hx + 3, y - 3, c)
        for k in range(1, 3):
            bild.rechteck(hx + k, y - 5 + (k > 1), 1, 4 - k, (255, 245, 210) if not spielt or (f // 3 + k) % 2 else (255, 160, 220))
    # der Esel
    z = list(ESINGT if singt else ESEL)
    ez = f >= ESEL_ZU
    if ez or zu(f, 50, 30) or singt:
        z = [r.replace("k", "g") for r in z]
    mal(bild, IX + 1 + (0.5 if singt else 0), 13, z, GF)
    # Krippe und Kind
    wach = f < KIND_ZU
    schreit = f < HARFE0 - 4 or SINGT0 + 6 <= f < SINGT1 + 8
    krippe(bild, f, wach, schreit)
    # der Ochse
    oz = f >= OCHSE_ZU
    z = list(OCHSE)
    if oz or zu(f, 56, 40) or singt:
        z[3] = ".bbbbbbbbbbbbb."
    atmet = oz and (f // 18) % 2
    if atmet:
        z[1] = "hh..hh...bbbb.."
        z[2] = ".bbbbb..bbbbbb."
    if OCHSE_ZU - 12 <= f < OCHSE_ZU:                   # er gähnt
        z[6] = "nnrrnnbbbbbbbbb"
        z[5] = "nnrrnnbbbbbbbbb"
    mal(bild, OX + bebt, 13, z, {**OF, "r": (190, 50, 70)})
    # Klang
    if spielt:
        for k in range(3):
            u = ((f - HARFE0 + 13 * k) % 39) / 39
            if f - HARFE0 + 13 * k >= 39 or k == 0:
                notenflug(bild, u, 12, 1, 30, (255, 225, 110), 0)
    if singt:
        for k in range(3):                              # so laut, dass es zackt
            r = 1 + (f // 2 + k) % 3
            bild.rechteck(29 + 2 * k, 2 + (k + f // 3) % 3, 1, 2 + r % 2, (255, 90, 90))
        for x in (46, 58):
            note(bild, f, x, 1 + (x + f) % 2, (255, 120, 90), 6)
    if oz:                                              # der ruhige Schnarcher
        u = (f - OCHSE_ZU) % 36
        if u < 18:
            for k in range(3):
                bild.rechteck(44 - u // 4 - 2 * k, 11 - k % 2, 1, 1, (205, 215, 255))
        zett(bild, f - OCHSE_ZU, 48, 2, takt=36)
    if ez:
        zzz(bild, f, 27, 2)
    if f >= ENGEL_ZU + 14:
        zzz(bild, f + 20, 11, 4)
    if not wach:
        zzz(bild, f + 8, 38, 3, (255, 240, 170))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 188)
