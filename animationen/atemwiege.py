"""Das Kind in der Krippe weint, da pustet erst der Ochse von links und dann der Esel von rechts. Die Krippe schaukelt sanft wie eine Wiege hin und her, das Kind schläft ein, und die beiden nicken gleich mit ein."""
import math

from szene import eff, szene
from _buehne import weich
from _figurinen import schlaf
from _form import mal

NAME = "atemwiege"
TITEL = "Die Atemwiege"
MODELL = "Opus 5.6"

WAND, BODEN, BODEN_D = (34, 30, 98), (200, 150, 80), (140, 95, 60)
STERN = (255, 220, 80)
# Köpfe von der Seite, beide schauen nach rechts
OCHSE = [".w.......w..", ".ww.....ww..", "..wbbbbbw...", "ffbbbbbbbb..", ".fbbbbkbbbb.", "bbbbbbbbbbbb", "bbbbbbnnnnnn", "bbbbbbnnnnxn", "bbbbbbbnnnnn", "bbbbbbbbbb..", "bbbbbbbb....", "bbbbbbbb...."]
ESEL = ["..dd.dd.....", "..gd.gd.....", "..gd.gd.....", "..gggggg....", ".gggggkggg..", "gggggggggggg", "ggggggmmmmmm", "ggggggmmmmxm", "gggggggmmmmm", "ggggggggg...", "gggggggg....", "gggggggg...."]
OF = {"b": (176, 104, 58), "f": (140, 78, 44), "n": (245, 200, 165), "k": (20, 12, 30), "x": (150, 80, 80), "w": (250, 245, 225)}
EF = {"g": (150, 154, 190), "d": (108, 108, 150), "m": (232, 230, 245), "k": (20, 12, 30), "x": (110, 100, 130)}
HOLZ, HOLZ_D, HEU, DECKE, HAUT = (186, 116, 56), (130, 76, 36), (255, 220, 95), (80, 160, 245), (250, 210, 175)
KX = 32
PUSTET, TAKT, RUHIG, SCHLAEFT, NICKT, ENDE = 34, 24, 82, 112, 136, 194


def hinten(bild, f, leer):
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, WAND)
        b.rechteck(0, 14, 64, 1, BODEN)
        b.rechteck(0, 15, 64, 1, BODEN_D)
        b.rechteck(KX, 0, 1, 3, STERN)                  # der Stern
        b.rechteck(KX - 1, 1, 3, 1, STERN)


def neigung(f):
    """-1 bis 1: so weit ist die Krippe gekippt; der Ochse beginnt."""
    if f < PUSTET:
        return 0
    stark = min(1, (f - PUSTET) / 20) * (1 - 0.6 * weich(f, SCHLAEFT, NICKT + 20))
    return stark * math.sin((f - PUSTET) * math.pi / TAKT)


def krippe(bild, f):
    n = neigung(f)
    schreit = f < RUHIG
    dx = round(1.4 * n)
    # Trog mit runden Kufen, Spalte für Spalte gekippt
    for c in range(-7, 8):
        hoch = round(n * c * 0.26)
        x = KX + dx + c
        rand = abs(c)
        bild.rechteck(x, 8 + hoch, 1, 2, HEU if rand < 7 else HOLZ)
        bild.rechteck(x, 9 + hoch, 1, 3 if rand < 6 else 2, HOLZ if abs(c) != 4 else HOLZ_D)
        if rand < 6:                                    # Kufe
            bild.setze(x, 13 - (1 if rand > 3 else 0) + round(hoch * 0.5) * (1 if rand > 3 else 0), HOLZ_D)
        if rand in (3, 4):
            bild.setze(x, 12, HOLZ_D)
    # das Kind: Kopf links, Decke rechts
    h = lambda c: round(n * c * 0.26)
    zappelt = (f // 3) % 2 if schreit and (f // 14) % 3 else 0
    kx, ky = KX + dx - 4, 5 + h(-3) - zappelt
    bild.rechteck(kx, ky, 4, 4, HAUT)
    bild.rechteck(kx + 1, ky - 1, 2, 1, (150, 90, 50))
    for c in range(1, 7):
        bild.rechteck(KX + dx + c, 7 + h(c), 1, 2, DECKE)
    if schreit:                                         # weint: Augen zu, Mund auf
        bild.setze(kx, ky + 1, (60, 110, 230))
        bild.setze(kx + 3, ky + 1, (60, 110, 230))
        bild.rechteck(kx + 1, ky + 2, 2, 2 if zappelt else 1, (200, 40, 60))
        for s, k in ((-1, 0), (4, 7)):                  # Tränen
            u = (f + k) % 14
            bild.setze(kx + s, ky + 1 + u // 4, (130, 200, 255))
    else:
        zu = f >= SCHLAEFT or f % 40 < 4
        for a in (0, 3):
            bild.setze(kx + a, ky + 1 + (1 if zu else 0), (150, 90, 90) if zu else (30, 20, 50))
        bild.rechteck(kx + 1, ky + 3, 2, 1, (225, 90, 90))


def extra(bild, f, leer):
    krippe(bild, f)
    for wer, (zeilen, farben, x) in enumerate(((OCHSE, OF, 9), (ESEL, EF, 55))):
        z = list(zeilen)
        phase = ((f - PUSTET) / TAKT) % 2 if f >= PUSTET else -1
        pustet = f >= PUSTET and f < NICKT and (phase < 1) == (wer == 0)
        y = 13
        if f >= NICKT + 6 * wer:                        # nicken mit ein
            y += round(2 * weich(f, NICKT + 6 * wer, NICKT + 14 + 6 * wer))
        elif f < PUSTET - 8 and f > 14 and (f // 18 + wer) % 2:
            y += 1                                      # schauen ratlos
        if f >= NICKT + 8 + 6 * wer or (f + 23 * wer) % 60 < 3:
            z[4] = z[4].replace("k", "f" if wer == 0 else "d")
        s = 1 if wer == 0 else -1
        dx = s if pustet and phase % 1 < 0.5 else 0
        mal(bild, x + dx, y, z, farben, wer == 1)
        if pustet and phase % 1 < 0.7:                  # der Atem
            u = phase % 1
            for k, yy in enumerate((6, 8, 7)):
                w = 15.5 + 3 * k * 0.8 + 6 * u
                if w < 24:
                    qx = w if wer == 0 else 63 - w
                    bild.rechteck(round(qx), yy, 2, 1, (190, 225, 255))


def boden(bild, f):
    """Der Boden liegt vor den nickenden Tieren."""
    bild.rechteck(0, 14, 64, 1, BODEN)
    bild.rechteck(0, 15, 64, 1, BODEN_D)
    if f > NICKT + 20:
        schlaf(bild, f, 21, 4)


bilder = szene("kammer", [], [eff("herz", SCHLAEFT + 10, 28, 40, 4)], ende=ENDE, hinten=hinten, extra=lambda b, f, l: (extra(b, f, l), boden(b, f)))
