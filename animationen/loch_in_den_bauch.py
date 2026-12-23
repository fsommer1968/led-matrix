"""Die Maus fragt und fragt, und jedes Fragezeichen fliegt dem dicken Bären an den Bauch und bohrt sich ein Stück weiter hinein, bis sie ihm ein Loch in den Bauch gefragt hat. Er schaut verdutzt an sich herunter, und der Keks, den er isst, fällt unten wieder heraus, da klettert die Maus in das Loch und rollt sich ein, und es passt genau."""
from szene import szene
from _beiwerk import frage
from _buehne import draussen, weich
from _figurinen import bogen
from _form import mal, oval
from _gestalten import maus
from _raffen import gerafft
from _stell import platzer, zu
from _wunderkiste import keks
from _zutaten import zett

NAME = "loch_in_den_bauch"
TITEL = "Sie fragt ihm ein Loch in den Bauch"
MODELL = "Opus 5.6"

HIMMEL = (44, 62, 160)
BAER = ["..bbb.......bbb..", "..bobbbbbbbbbob..", "..bbbbbbbbbbbbb..", "..bbbkbbbbbkbbb..", "..bbbbbnnnbbbbb..", "...bbbbnknbbbb...", "..bbbbbbbbbbbbb..",
        ".bbbbooooooobbbb.", "bbbbooooooooobbbb", "bbbbooooooooobbbb", "bbbbooooooooobbbb", ".bbbooooooooobbb.", ".bbbbooooooobbbb.", "..bbbbb...bbbbb.."]
BF = {"b": (190, 114, 54), "o": (235, 180, 115), "n": (245, 208, 155), "k": (24, 14, 34), "w": (255, 255, 255)}
BX, BY = 36, 10
FRAGEN = (18, 32, 46, 60, 72, 82)
SCHAUT, KEKS, SCHLUCKT, FAELLT, GEHT, HOPS, DRIN, ENDE = 96, 112, 126, 136, 162, 178, 190, 254
MX = 9


def hinten(bild, f, leer):
    draussen(bild, leer, HIMMEL)
    for x, y in ((5, 2), (58, 3)):
        bild.setze(x, y, (150, 164, 236))


def extra(bild, f, leer):
    n = sum(f >= t + 10 for t in FRAGEN)                # so viele haben getroffen
    # der dicke Bär
    z = list(BAER)
    getroffen = any(0 <= f - t - 10 < 4 for t in FRAGEN)
    schlaeft = f >= DRIN + 16
    if getroffen or SCHAUT <= f < KEKS:
        z[3], z[4] = "..bbwkwbbbwkwbb..", "..bbbbbnnnbbbbb.."
    if SCHAUT + 2 <= f < KEKS or FAELLT <= f < GEHT or DRIN <= f < DRIN + 14:
        z[3], z[4] = "..bbbwbbbbbwbbb..", "..bbbkbnnnbkbbb.."  # er schaut nach unten
    elif zu(f, 50, 12) or schlaeft and (f // 16) % 3:
        z[3] = "..bbbnbbbbbnbbb.."
    if SCHAUT <= f < SCHAUT + 14 or SCHLUCKT - 6 <= f < SCHLUCKT:
        z[5], z[6] = "...bbbbkkkbbbb...", "..bbbbbbkbbbbbb.."
    elif SCHLUCKT <= f < SCHLUCKT + 8 and (f // 3) % 2:
        z[5] = "...bbbkkkkkbbb..."
    dx = 1 if getroffen else 0
    mal(bild, BX + dx + 0.5, 13, z, BF)
    # das Loch wird mit jeder Frage größer, und man sieht hindurch
    if n:
        rx, ry = ((1, 0.8), (1.6, 1), (2.2, 1.3), (3, 1.7), (3.6, 2.1), (4.4, 2.4))[n - 1]
        oval(bild, BX + dx, BY, rx + 0.6, ry + 0.5, (128, 66, 40))
        oval(bild, BX + dx, BY, rx, ry, HIMMEL)
        if n > 3 and f < DRIN:                          # hinter ihm steht eine kleine Tanne
            for qy, r in enumerate(("..g..", ".ggg.", ".ggg.", "ggggg")):
                for qx, c in enumerate(r):
                    px, py = BX - 2 + qx, 9 + qy
                    if c == "g" and ((px - BX) / (rx + 0.2)) ** 2 + ((py - BY) / (ry + 0.2)) ** 2 <= 1:
                        bild.setze(px, py, (50, 160, 120))
    # die Fragezeichen fliegen
    for t in FRAGEN:
        u = f - t
        if -8 <= u < 0:
            frage(bild, MX + 4, 3, (255, 230, 90))
        elif 0 <= u < 10:
            x, y = MX + 4 + (BX - 7 - MX - 4) * (u / 9), 3 + 4 * (u / 9)
            frage(bild, round(x), round(y), (255, 230, 90))
        platzer(bild, f, t + 10, BX - 4, BY, (235, 180, 115), r=5, dauer=7)
    # der Keks: in den Mund und durch das Loch wieder heraus
    if KEKS <= f < SCHLUCKT:
        x, y = bogen((f - KEKS) / (SCHLUCKT - KEKS), 58, 10, BX + 1, 6, 2)
        keks(bild, x, y)
    elif FAELLT <= f < GEHT + 8:
        u = f - FAELLT
        if u < 8:
            keks(bild, BX, 10)
        elif u < 16:
            x, y = bogen((u - 8) / 8, BX, 10, 24, 11, 2)
            keks(bild, x, y)
        else:
            keks(bild, 24 - 6 * weich(u, 16, 26), 11, 1 - weich(f, FAELLT + 24, GEHT + 6) * 0.99)
    # die Maus
    if f < HOPS:
        x = MX + 12 * weich(f, GEHT + 6, HOPS - 4)
        y = 13 - (1 if any(0 <= f - t < 4 for t in FRAGEN) else 0)
        maus(bild, x, y, f)
    elif f < DRIN:
        x, y = bogen((f - HOPS) / (DRIN - HOPS), 21, 13, BX, 12, 3)
        maus(bild, x, y, f)
    else:
        liegt = f >= DRIN + 10
        z = ["......", ".aa...", ".bbbb.", ".bbkba", "abbbb."] if liegt else [".aa...", ".bbbb.", ".bbkba", ".bbbb.", "abbb.."]
        if liegt:
            z[3] = ".bbbba"
        mal(bild, BX, 12, z, {"a": (255, 120, 160), "b": (190, 194, 218), "k": (10, 10, 20)})
        if f > DRIN + 16:
            zett(bild, f, 50, 5, (200, 212, 255))


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 208)
