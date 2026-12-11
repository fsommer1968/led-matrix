"""Das Mädchen steht im Hemd im dunklen Wald und friert. Da fallen die Sterne vom Himmel und werden zu lauter goldenen Talern."""
import baukasten as bk
from basis import GELB, WEISS
from szene import eff, szene, sternchen, zwischen

NAME = "sterntaler"
TITEL = "Sterntaler"
MODELL = "Opus 5.5"

STEHT = ["..yyy..", ".yyyyy.", ".yhhhy.", ".ykhky.", "..hhh..", "..www..", ".hwwwh.", ".wwwww.", "..h.h.."]
GEHT = STEHT[:8] + ["...h..."]
HOCH = ["..yyy..", ".yyyyy.", "hyhhhyh", "wykhkyw", ".whhhw.", "..www..", "..www..", ".wwwww.", "..h.h.."]
FARBEN = {"y": (255, 190, 0), "h": (214, 173, 143), "k": (20, 10, 10), "w": (225, 232, 255)}
TALER = [(24, 13), (40, 13), (20, 13), (44, 13), (28, 13), (36, 13), (16, 13), (48, 13), (22, 12), (42, 12), (26, 12), (38, 12), (24, 11), (40, 11)]


def hinten(bild, f, leer):
    for b in (bild, leer):
        bk._tanne(b, 4, 10)
        bk._tanne(b, 60, 9)


def extra(bild, f, leer):
    x = round(zwischen(f, 8, 46, 2, 32))
    kalt = 50 <= f < 80
    form = GEHT if f < 46 and f // 4 % 2 else HOCH if 92 <= f < 118 or f >= 214 else STEHT
    huepf = 1 if f >= 222 and f // 5 % 2 else 0
    for k, (tx, ty) in enumerate(TALER):
        t = 88 + 9 * k
        u = f - t
        if u < 0:
            continue
        if u < 12:                              # der Stern fällt
            p = u / 12
            sx, sy = tx - 8 * (1 - p), ty * p
            sternchen(bild, sx, sy, gross=True)
            for i in range(1, 4):
                bild.setze(sx - 1.4 * i, sy - 2 * i, (150 - 35 * i, 110 - 25 * i, 20))
        else:
            hoch = 2 if 12 <= u < 15 else 1 if u < 18 else 0
            bild.rechteck(tx - 1, ty - hoch, 3, 1, (255, 170, 0))
            if (f + k * 7) % 24 < 3 or u < 15:
                bild.setze(tx, ty - hoch, WEISS)
    bild.figur(x - 3 + (f // 2 % 2 if kalt else 0), 5 - huepf, form, FARBEN)
    if f >= 206:
        for k in range(5):
            if (f // 4 + k) % 3 == 0:
                bild.setze(18 + k * 7, 3 + (k * 5) % 6, GELB)
    if kalt:
        for k, (dx, y) in enumerate(((-6, 6), (6, 5), (-6, 10), (6, 11))):
            if (f // 4 + k) % 2:
                bild.setze(x + dx, y, (110, 180, 255))


bilder = szene("schneefeld", [], [eff("ausruf", 92, 16, 41, 2), eff("herz", 226, 26, 32, 2)], hinten=hinten, extra=extra)
