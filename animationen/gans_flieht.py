"""Der Koch hebt den Deckel vom Bräter, und die Gans ahnt, was das bedeutet. Sie flieht, er hinterher, und am Ende bringt sie ihm eine Pizza für den Bräter."""
from basis import WEISS
from szene import eff, szene, zwischen

NAME = "gans_flieht"
TITEL = "Die Weihnachtsgans flieht"
MODELL = "Opus 5.5"

DECKEL = 44
GANS = ["......ww..", "......wxwo", "......ww..", ".....ww...", "w...www...", "wwwwwwww..", ".wgggwww..", "..wwwww...", "...o.o...."]
FLATTER = ["......ww..", "......wxwo", "..w...ww..", ".wwwww....", "ww..www...", "wwwwwwww..", ".wwwwwww..", "..wwwww...", "..o...o..."]
KOCH = [".wwww..", "wwwwww.", ".wwww..", "..hhh..", "..hhx..", ".bbbb..", ".wwwww.", "hwwwwwh", ".wwwww.", ".kk.kk.", ".kk.kk."]
KOCH_LAUF = KOCH[:9] + ["kk...kk", ".kk.kk."]
FG = {"w": (245, 245, 250), "x": (0, 0, 0), "o": (255, 120, 0), "g": (170, 170, 190)}
FK = {"w": (240, 240, 250), "h": (214, 173, 143), "x": (0, 0, 0), "b": (90, 50, 20), "k": (40, 40, 60)}
GANS_WEG = [(0, -10), (40, 26), (54, 26), (76, -12), (100, 74), (140, -12), (165, 74), (190, 50), (198, 50), (206, 42), (250, 42)]
KOCH_WEG = [(0, 40), (60, 40), (88, -12), (108, 76), (152, -12), (196, -12), (218, 30), (250, 30)]


def weg(f, punkte):
    for (t0, x0), (t1, x1) in zip(punkte, punkte[1:]):
        if t0 <= f <= t1:
            return x0 + (x1 - x0) * (f - t0) / (t1 - t0), x1 - x0
    return punkte[-1][1], 0


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(47, 10, 16, 1, (150, 96, 50))
        b.rechteck(48, 11, 1, 2, (110, 70, 34))
        b.rechteck(61, 11, 1, 2, (110, 70, 34))
        b.rechteck(50, 7, 11, 3, (70, 70, 86))
        b.setze(49, 8, (70, 70, 86))
        b.setze(61, 8, (70, 70, 86))


def extra(bild, f, leer):
    deckel_da = not (DECKEL <= f)
    if deckel_da:
        bild.rechteck(51, 6, 9, 1, (110, 110, 130))
        bild.setze(55, 5, (110, 110, 130))
    if 196 <= f:                                        # die Pizza liegt im Bräter
        bild.rechteck(52, 6, 7, 1, (255, 170, 40))
        bild.setze(54, 6, (220, 30, 30))
        bild.setze(57, 6, (220, 30, 30))
    # die Gans
    gx, gv = weg(f, GANS_WEG)
    rennt = 54 <= f < 190 and gv != 0
    z = FLATTER if rennt and f // 3 % 2 else GANS
    if not rennt and gv != 0 and f // 4 % 2:
        z = z[:-1] + ["..o...o..."]
    links = gv < 0 or (54 <= f < 190)
    bild.figur(round(gx) - 5, 5 - (f // 3 % 2 if rennt else 0), z, FG, spiegeln=links)
    if 165 <= f < 194:                                  # Pizza im Schnabel
        bx = round(gx) - 7 if links else round(gx) + 4
        bild.rechteck(bx, 6, 4, 2, (255, 170, 40))
        bild.setze(bx + 1, 6, (220, 30, 30))
    # der Koch
    kx, kv = weg(f, KOCH_WEG)
    rennt = kv != 0 and f < 196
    z = KOCH_LAUF if (kv != 0 and f // 3 % 2) else KOCH
    links = kv < 0 or (f < 60)
    kx0 = round(kx) - 3
    hopp = f // 3 % 2 if rennt else 0
    bild.figur(kx0, 3 - hopp, z, FK, spiegeln=links)
    if not deckel_da:                                   # er hält den Deckel hoch
        dx = kx0 - 2 if links else kx0 + 2
        hoch = 0 if f < DECKEL + 6 else 1
        bild.rechteck(dx, 1 - hoch - hopp, 7, 1, (110, 110, 130))
        bild.setze(dx + 3, 0 - hoch - hopp, (110, 110, 130))


bilder = szene("kammer", [], [eff("ausruf", 46, 18, 27, 0), eff("ausruf", 60, 14, 40, 0), eff("frage", 218, 26, 30, 0), eff("herz", 200, 26, 44, 1), eff("stern", 196, 14, 55, 3)], ende=250, hinten=hinten, extra=extra)
