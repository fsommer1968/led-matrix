"""Der rote Briefkasten ist so voll, dass kein Wunschzettel mehr hineinpasst, da bekommen die Briefe kleine Flügel und schwirren im Schwarm durch die Nacht davon. Beim Weihnachtsmann lassen sie sich auf Mütze und Armen nieder wie Vögel."""
import math

from szene import eff, szene
from _buehne import weich
from _figurinen import bogen, kind, zittern
from _form import mal
from _raffen import gerafft
from _schwenk import Blick
from _stell import zu

NAME = "briefvoegel"
TITEL = "Die Briefvögel"
MODELL = "Opus 5.6"

NACHT, SCHNEE, SCHATTEN, BERG, STERN = (16, 24, 92), (225, 232, 250), (120, 136, 192), (40, 54, 140), (170, 180, 235)
AUF = ["bb...bb", ".bb.bb.", ".gwwwg.", ".wgrgw.", ".wwwww."]
AB = ["bgwwwgb", "bwgrgwb", ".wwwww."]
RUHT = ["gwwwg", "wgrgw", "wwwww"]
BF = {"b": (120, 200, 255), "w": (255, 255, 255), "g": (130, 150, 215), "r": (240, 40, 60)}
KASTEN = ["..rrrrrr..", ".rrrrrrrr.", "rrrrrrrrrr", "rkkkkkkkkr", "rrrrrrrrrr", "rrrgggrrrr", "rrrrgrrrrr", "rrrrrrrrrr", "dddddddddd", "....ss....", "....ss....", "....ss...."]
KF = {"r": (235, 40, 50), "d": (160, 20, 40), "k": (60, 8, 24), "g": (255, 215, 70), "s": (150, 160, 200)}
MANN = ["............rrr............", "...........rrrrr...........", "...........wwwww...........", "...........hkhkh...........", "...........hhhhh...........", "grrrrrrrrrrwwwwwrrrrrrrrrrg",
        "grrrrrrrrrrrwwwrrrrrrrrrrrg", "...........rrrrr...........", "...........kkyyk...........", "...........rr.rr..........."]
MF = {"r": (235, 35, 50), "w": (255, 255, 255), "h": (246, 204, 170), "k": (28, 20, 46), "y": (255, 215, 60), "g": (60, 180, 90)}
KX, WX = 14, 124                                        # Briefkasten und Weihnachtsmann auf der breiten Bühne
STECKT, GEHTNICHT, ZITTERT, FLIEGT, SCHWENK, DORT, ENDE = 26, 34, 54, 74, 96, 146, 252
PLATZ = ((13, 8), (7, 8), (0, 3), (-6, 8), (-12, 8))    # Landeplätze: erst rechts, dann die Mütze, dann links


def hinten(bild, f, leer):
    dx = kamera(f)
    for b in (bild, leer):
        b.rechteck(0, 0, 64, 14, NACHT)
        b.rechteck(0, 14, 64, 1, SCHNEE)
        b.rechteck(0, 15, 64, 1, SCHATTEN)
    v = Blick(bild, dx * 0.5)
    for x, h in ((42, 6), (56, 8), (70, 5)):            # ferne Berge ziehen langsamer vorbei
        for k in range(h):
            v.rechteck(x - k, 14 - h + k, 2 * k + 1, 1, BERG)
    for x, y in ((4, 2), (30, 3), (50, 1), (84, 4), (66, 2)):
        v.setze(x, y, STERN)


def kamera(f):
    return 92 * weich(f, SCHWENK, DORT)


def brief(b, x, y, f, k=0, ruht=False):
    if ruht:
        mal(b, x, y, RUHT, BF)
    else:
        z = AUF if ((f + 2 * k) // 3) % 2 else AB
        mal(b, x, y, z, BF)


def kasten(b, f):
    wackelt = zittern(f) if GEHTNICHT <= f < GEHTNICHT + 8 or ZITTERT <= f < FLIEGT + 24 else 0
    x = KX + wackelt
    mal(b, x, 13, KASTEN, KF)
    rest = 3 if f < FLIEGT else max(0, 3 - (f - FLIEGT) // 7)
    for dx, y in ((-3, 2), (3, 2), (0, 0))[:rest]:       # Briefe quellen oben heraus
        b.rechteck(x + dx - 3, y - 1, 6, 4, BF["g"])
        b.rechteck(x + dx - 2, y, 5, 3, BF["w"])
        b.setze(x + dx, y + 1, BF["r"])


def extra(bild, f, leer):
    b = Blick(bild, kamera(f))
    kasten(b, f)
    # das Kind möchte noch einen einwerfen, es geht nicht
    p = weich(f, 2, 22)
    kx = 42 - 15 * p - 2 * weich(f, SCHWENK - 6, SCHWENK + 8)
    froh = f > FLIEGT + 6
    kind(b, kx, 13 - (round(2 * abs(math.sin(f * 0.3))) if froh else 0), f, links=True, geht=0 < p < 1, froh=froh)
    if f < FLIEGT:                                      # sein Brief: stößt am vollen Kasten an
        stoss = 3 * max(0, math.sin((f - STECKT) * 0.42)) if STECKT <= f < STECKT + 23 else 0
        mal(b, kx - 5.5 - stoss, 9, RUHT, BF)
    # der Weihnachtsmann breitet die Arme aus
    z = list(MANN)
    froh = f > DORT + 50
    if froh and (f // 10) % 2 or zu(f, 57, 12):
        z[3] = "...........hhhhh..........."
    mal(b, WX, 13, z, MF)
    # der Schwarm
    for n in range(5):
        start = FLIEGT + 7 * n
        land = DORT + 2 + 11 * n
        if f < start:
            continue
        zx, zy = WX + PLATZ[n][0], PLATZ[n][1]
        if f < start + 16:                              # hinaus aus dem Kasten
            x, y = bogen((f - start) / 16, KX, 4, KX + 26 - 2 * n, 4 + 5 * (n % 2), 2)
            brief(b, x, y, f, n)
        elif f < land:
            q = (f - start - 16) / (land - start - 16)
            x0, y0 = KX + 26 - 2 * n, 4 + 5 * (n % 2)
            q = q * q * (3 - 2 * q) if q < 1 else 1
            x = x0 + (zx - x0) * q
            y = y0 + (zy - y0) * q ** 3 + 1.6 * math.sin(f * 0.17 + 1.9 * n) * (1 - q ** 4)
            if n < 2:                                   # über die Mütze hinweg, nicht vor dem Gesicht vorbei
                h = min(1, max(0, (x - WX + 30) / 18))
                y += (3 - y) * h
                ab = min(1, max(0, (x - WX - 4) / max(1, zx - WX - 4)))
                y += (zy - 3) * ab
            brief(b, x, max(3 if n < 3 else 4, y), f, n)
        else:
            sitzt = f > land + 6
            fl = (f + 13 * n) % 46 < 6 and sitzt        # schlägt ab und zu mit den Flügeln
            brief(b, zx, zy, f, n, ruht=sitzt and not fl)


bilder = gerafft(szene("kammer", [], [eff("frage", GEHTNICHT, 18, 34, 0), eff("ausruf", FLIEGT, 14, 38, 0), eff("herz", DORT + 56, 24, 48, 3), eff("herz", DORT + 72, 24, 14, 4)], ende=ENDE, hinten=hinten, extra=extra), 230)
