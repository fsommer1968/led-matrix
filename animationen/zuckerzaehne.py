"""Die großen Walrosse haben prächtige lange Zähne, nur das kleine in der Mitte hat keine und schaut traurig. Da steckt ihm der Pinguin zwei Zuckerstangen unter den Schnurrbart, stolz reckt es sich, doch sie schmecken so gut, dass sie kürzer und kürzer werden."""
from szene import eff, szene
from _buehne import draussen, weich
from _form import mal
from _stell import zu

NAME = "zuckerzaehne"
TITEL = "Zähne aus Zucker"
MODELL = "Opus 5.6"

HIMMEL = (36, 74, 170)
GROSS = ["....bbbbbbb....", "..bbbbbbbbbbb..", ".bbbkbbbbbkbbb.", ".bbbbbbnbbbbbb.", ".bmmmmmnmmmmmb.", ".mmmmmmmmmmmmm.", ".bmmzmmmmmzmmb.", "bbbbzbbbbbzbbbb", "bbbbzbbbbbzbbbb", "bbbbzbbbbbzbbbb", "bbbbzbbbbbzbbbb", "bbbbbbbbbbbbbbb", "ddd.........ddd"]
KLEIN = ["..bbbbbbb..", ".bwwbbbwwb.", ".bwkbbbkwb.", ".bbbbnbbbb.", ".mmmmnmmmm.", ".mmmmmmmmm.", "bbmmmmmmmbb", "bbbbbbbbbbb", "bbbbbbbbbbb", "bbbbbbbbbbb", "dd.......dd"]
SOCKEL = 2                                              # so hoch ist die Scholle, auf der es sitzt
WF = {"b": (178, 112, 118), "m": (248, 205, 190), "n": (40, 16, 40), "k": (15, 10, 30), "z": (255, 255, 255), "w": (255, 255, 255), "d": (120, 66, 84)}
PINGUIN = ["..sssss..", ".sssssss.", ".swwswws.", ".swkskws.", ".swooows.", "sswwwwwss", "s.wwwww.s", "s.wwwww.s", "..wwwww..", ".oo...oo."]
PF = {"s": (18, 22, 62), "w": (255, 255, 255), "k": (10, 10, 25), "o": (255, 160, 20)}
LOCH = 21                                               # Eisloch zwischen dem großen und dem kleinen
KX = 33
SEUFZT, TAUCHT, GIBT, STECKT, STOLZ, SCHLECKT, WEG, ENDE = 14, 44, 66, 78, 88, 124, 200, 250


def hinten(bild, f, leer):
    draussen(bild, leer, himmel=HIMMEL)


def stange(bild, x, y, lang, haken=False):
    """Zuckerstange, oben bei y; haken = mit Bogen."""
    for k in range(lang):
        bild.rechteck(x, y + k, 2, 1, (235, 25, 50) if k // 2 % 2 else (255, 255, 255))
    if haken:
        bild.rechteck(x - 2, y - 1, 3, 1, (235, 25, 50))
        bild.setze(x - 2, y, (255, 255, 255))


def gross(bild, x, f, n):
    z = list(GROSS)
    schaut = STOLZ <= f < SCHLECKT
    lacht = f >= WEG + 4
    if zu(f, 56, 10 + 20 * n) or lacht and (f // 10) % 2:
        z[2] = z[2].replace("k", "d")
    y = 13 - (1 if (schaut or lacht) and (f // 9 + n) % 2 else 0)
    mal(bild, x, y, z, WF)


def klein(bild, f):
    y, z = 13 - SOCKEL, list(KLEIN)
    bild.rechteck(KX - 6, 13, 13, 1, (150, 205, 250))
    bild.rechteck(KX - 5, 12, 11, 1, (235, 245, 255))
    if STOLZ <= f < SCHLECKT:                           # es reckt sich
        y -= 1 if (f // 10) % 2 else 0
    traurig = f < GIBT
    if traurig and f % 40 > 26 or f >= WEG and (f // 12) % 2 or SCHLECKT <= f < WEG and (f // 7) % 2:
        z[1], z[2] = z[1].replace("w", "b"), z[2].replace("w", "d").replace("k", "d")
    mal(bild, KX, y, z, WF)
    if traurig:                                         # Mundwinkel nach unten, eine Träne
        for dx, dy in ((-2, -4), (-1, -5), (0, -5), (1, -5), (2, -4)):
            bild.setze(KX + dx, y + dy, (150, 40, 70))
        if f >= SEUFZT:
            u = (f - SEUFZT) % 24
            bild.rechteck(KX + 4, 5 + u // 4, 1, 2, (150, 225, 255))
    else:
        for dx, dy in ((-2, -5), (-1, -4), (0, -4), (1, -4), (2, -5)):
            bild.setze(KX + dx, y + dy, (170, 30, 60))
    if STECKT <= f < WEG:                               # die süßen Zähne
        lang = 8 - round(7 * weich(f, SCHLECKT, WEG)) if f >= SCHLECKT else 8
        for dx in (-4, 3):
            stange(bild, KX + dx, y - 5, lang)
        if f >= SCHLECKT and (f // 7) % 2:              # die Zunge kommt heraus
            bild.rechteck(KX - 1, y - 3, 3, 1, (255, 80, 110))
    if f >= WEG and (f // 12) % 2:
        bild.rechteck(KX - 1, y - 3, 3, 1, (255, 80, 110))


def pinguin(bild, f):
    if f < TAUCHT - 10:
        return
    bild.rechteck(LOCH - 4, 14, 9, 1, (10, 40, 110))    # das Eisloch
    if f < TAUCHT:
        return
    p = weich(f, TAUCHT, TAUCHT + 12)
    y = 23 - 10 * p
    z = list(PINGUIN)
    if zu(f, 48, 30) or f >= WEG + 4 and (f // 10) % 2:
        z[3] = z[3].replace("k", "w")
    reihen = [r for n, r in enumerate(z) if round(y) - 9 + n <= 13]
    for n, r in enumerate(reihen):
        bild.figur(LOCH - 4, round(y) - 9 + n, [r], PF)
    if TAUCHT + 4 <= f < STECKT:                        # er bringt zwei Zuckerstangen
        q = weich(f, GIBT, STECKT)
        for n in range(2):
            x0, y0 = LOCH - 6 + 11 * n, y - 8
            zx, zy = KX - 4 + 7 * n, 6
            stange(bild, round(x0 + (zx - x0) * q), round(y0 + (zy - y0) * q), 8, q < 0.7)


def extra(bild, f, leer):
    gross(bild, 7.5, f, 0)
    gross(bild, 55, f, 1)
    klein(bild, f)
    pinguin(bild, f)


bilder = szene("kammer", [], [eff("ausruf", TAUCHT + 12, 12, 33, -1), eff("herz", STOLZ + 4, 28, 42, 3), eff("herz", WEG + 10, 28, 42, 3)], ende=ENDE, hinten=hinten, extra=extra)
