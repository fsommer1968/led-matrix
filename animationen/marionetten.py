"""Die Maus lässt einen kleinen Hampelmann an Fäden tanzen, da wandert der Blick nach oben, und auch die Maus hängt an Fäden, die hält der Kater, und auch der hängt an Fäden, und die hält der Mond. Da knallt es um Mitternacht, der Mond lässt los, und alle purzeln lachend übereinander."""
import math

from szene import szene
from _beiwerk import ausruf, herz
from _buehne import scheibe, weich
from _form import mal, strich
from _raffen import gerafft
from _requisiten import katerkopf
from _schwenk import Blick
from _stell import zu
from _strahlen import strahlen

NAME = "marionetten"
TITEL = "Wer hält hier die Fäden?"
MODELL = "Opus 5.6"

NACHT, BODEN, BODEN_D, FADEN, HOLZ = (26, 30, 104), (214, 142, 84), (140, 86, 54), (225, 230, 255), (240, 190, 110)
PUPPE = ["..yy..", ".rrrr.", ".hkhk.", ".hhhh.", "bbggbb", "h.gg.h", ".rrrr.", ".r..r."]
PF = {"y": (255, 220, 80), "r": (240, 50, 70), "h": (250, 210, 170), "k": (20, 14, 40), "b": (70, 150, 255), "g": (255, 220, 80)}
MAUS = [".aa...aa..", "aaaa.aaaa.", ".bbbbbbb..", ".bkbbbkb..", ".bbbabbb..", "..bbbbb...", ".sssssss..", ".bbbbbbb..", ".bbbbbbb..", "..bb.bb..."]
MF = {"a": (255, 130, 165), "b": (200, 203, 226), "k": (16, 12, 30), "s": (255, 80, 110)}
LEIB = [".ooooooo.", "ooooooooo", "ooowwwooo", "ooowwwooo", ".oo...oo."]
OF = {"o": (255, 140, 40), "w": (255, 245, 230)}
CX = 32
# Bühne: vier Bilder übereinander. Zeile 0-15 Mond, 16-31 Kater, 32-47 Maus, 48-63 Hampelmann
HOCH1, HOCH2, HOCH3, KNALL, FAELLT, UNTEN, LACHT, ENDE = 34, 78, 122, 160, 170, 194, 206, 254
GRUND = 62


def blick_y(f):
    if f < FAELLT:
        return 48 - 16 * (weich(f, HOCH1, HOCH1 + 14) + weich(f, HOCH2, HOCH2 + 14) + weich(f, HOCH3, HOCH3 + 14))
    return 48 * weich(f, FAELLT, UNTEN)


def hinten(bild, f, leer):
    leer.rechteck(0, 0, 64, 16, NACHT)
    leer.rechteck(0, 14, 64, 1, BODEN)
    leer.rechteck(0, 15, 64, 1, BODEN_D)
    bild.rechteck(0, 0, 64, 16, NACHT)
    b = Blick(bild, 0, blick_y(f))
    b.rechteck(0, GRUND, 64, 1, BODEN)
    b.rechteck(0, GRUND + 1, 64, 1, BODEN_D)
    for x, y in ((6, 4), (56, 9), (12, 20), (54, 24), (5, 36), (59, 40), (10, 51), (52, 53), (58, 2), (14, 12)):
        b.setze(x, y, (190, 200, 245))


def kreuz(b, x, y, w):
    """Spielkreuz aus zwei Hölzern, wackelt mit w."""
    strich(b, [(x - 6, y + w), (x + 6, y - w)], HOLZ)
    b.rechteck(round(x) - 1, round(y) - 1, 3, 1, HOLZ)


def extra(bild, f, leer):
    b = Blick(bild, 0, blick_y(f))
    if f >= FAELLT:
        sturz(b, f)
        return
    w = round(1.4 * math.sin(f * 0.35))                 # alle wackeln im gleichen Takt
    hopp = abs(w)
    # ganz unten der Hampelmann
    z = list(PUPPE)
    if (f // 5) % 2:
        z[4], z[5], z[7] = "hbggbh", ".bggb.", "r....r"
    py = GRUND - 1 - hopp
    kreuz(b, CX, 45, w)                                 # Kreuz in den Pfoten der Maus
    for s in (-1, 1):
        strich(b, [(CX + 5 * s, 46 - w * s), (CX + 3 * s - (s > 0), py - 4)], FADEN)
    strich(b, [(CX - 1, 46), (CX - 1, py - 7)], FADEN)
    mal(b, CX, py, z, PF)
    # darüber die Maus, sie hängt selbst an Fäden
    my = 45 - hopp
    z = list(MAUS)
    if zu(f, 40, 20):
        z[3] = ".bbbbbbb.."
    kreuz(b, CX, 30, -w)
    for s in (-1, 1):
        strich(b, [(CX + 5 * s, 31 + w * s), (CX + 6 * s, my - 3)], FADEN)
        b.rechteck(CX + 5 * s - (1 if s > 0 else 0), my - 3, 2, 2, MF["b"])
    strich(b, [(CX, 31), (CX, my - 8)], FADEN)
    mal(b, CX + 0.5, my, z, MF)
    kreuz(b, CX, 45, w)
    # darüber der Kater
    ky = 30 - hopp
    kreuz(b, CX, 14, w)
    for s in (-1, 1):
        strich(b, [(CX + 5 * s, 15 - w * s), (CX + 6 * s, ky - 3)], FADEN)
    strich(b, [(CX, 15), (CX, ky - 10)], FADEN)
    mal(b, CX + 0.5, ky, LEIB, OF)
    for s in (-1, 1):
        b.rechteck(CX + 5 * s - (1 if s > 0 else 0), ky - 3, 2, 3, OF["o"])
    katerkopf(b, CX + 0.5, ky - 4, 1, zu_=zu(f, 44, 6))
    kreuz(b, CX, 30, -w)
    # und ganz oben der Mond
    schreck = f >= KNALL
    scheibe(b, CX, 5, 5.4, (255, 236, 140))
    k = (120, 80, 60)
    for s in (-2, 2):
        if schreck:
            b.rechteck(CX + s - (1 if s < 0 else 0), 3, 2, 3, (255, 255, 255))
            b.rechteck(CX + s - (1 if s < 0 else 0), 4, 1, 1, k)
        elif not zu(f, 40, 30):
            b.rechteck(CX + s, 3, 1, 2, k)
    b.rechteck(CX - 1, 7, 3, 2 if schreck else 1, k)
    if not schreck:
        for s in (-1, 1):                               # seine Hände halten das Kreuz
            b.rechteck(CX + 5 * s - (1 if s > 0 else 0), 11, 2, 3, (255, 236, 140))
        kreuz(b, CX, 14, w)
    else:
        for s in (-1, 1):
            b.rechteck(CX + 8 * s - (1 if s > 0 else 0), 3, 2, 3, (255, 236, 140))
        ausruf(b, CX + 13, 1)
    for t, x, y, c in ((KNALL - 4, 12, 7, 0), (KNALL + 2, 53, 6, 1)):
        strahlen(b, f, t, x, y, (((255, 230, 90), (255, 80, 110)), ((160, 240, 255), (90, 160, 255)))[c], 6, NACHT, 30)


def sturz(b, f):
    """Alles fällt: erst durch die Luft, dann sitzen sie als Haufen auf dem Boden."""
    p = min(1, (f - FAELLT) / (UNTEN - FAELLT))
    q = p * p
    lacht = f >= LACHT
    h = [round(abs(math.sin((f + 5 * n) * math.pi / 9))) if lacht else 0 for n in range(3)]
    strahlen(b, f, UNTEN + 14, 10, 53, ((255, 230, 90), (255, 80, 110)), 5, NACHT, 30)
    strahlen(b, f, UNTEN + 26, 58, 51, ((160, 240, 255), (90, 160, 255)), 4, NACHT, 30)
    # der Kater landet zuunterst, auf ihm die Maus, daneben der Hampelmann
    ky = 30 + (GRUND - 1 - 30) * q
    liegt = p == 1
    if not liegt:
        mal(b, CX + 0.5, ky, LEIB, OF)
        katerkopf(b, CX + 0.5, ky - 4, 1)
        my = 45 + (GRUND - 1 - 45) * q - 16 * p
        mal(b, CX - 14 * p, my, MAUS, MF)
        mal(b, CX + 16 * p, GRUND - 1, PUPPE, PF)
        for n in range(3):
            kreuz(b, CX - 10 + 10 * n, 14 + 40 * q + 5 * n, 2 - n)
        return
    k = ["....oooooooooo..", "..oooooooooooooo", ".ooooooooooooooo", ".oooo.oo...oo.oo"]
    mal(b, 28, GRUND - 1, k, OF)
    for n in range(4):
        b.setze(19 - (n > 1), GRUND - 3 - n + h[0], OF["o"])
    katerkopf(b, 38.5, GRUND - 1 - h[0], -1, zu_=lacht and (f // 8) % 2, zunge=lacht)
    z = list(MAUS[:9])
    if lacht and (f // 7) % 2:
        z[3] = ".bbbbbbb.."
    mal(b, 26, GRUND - 5 - h[1], z[:7], MF)
    z = list(PUPPE)
    if lacht and (f // 9) % 2:
        z[2] = ".hhhh."
        z[4], z[5] = "hbggbh", ".bggb."
    mal(b, 49, GRUND - 1 - h[2], z, PF)
    kreuz(b, 10, GRUND - 1, 0)
    kreuz(b, 57, GRUND - 1, 0)
    if lacht:
        herz(b, 38, 50 - (f // 10) % 2)


bilder = gerafft(szene("kammer", [], [], ende=ENDE, hinten=hinten, extra=extra), 232)
